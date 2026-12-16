import math
import time
from pymavlink import mavutil

# Connect to MAVProxy output
master = mavutil.mavlink_connection('udpin:127.0.0.1:14550')
master.wait_heartbeat()

cluster_posX = [(4.5,-0.06,2.77), (3.52,-0.06,2.78), (2.47,0,2.77), (1.5,-0.2,2.75)]
cluster_negX = [(-4.5,0.03,2.76),(-3.51,0.02,2.77),(-2.53,0.04,2.78),(-1.5,0.04,2.77)]
cluster_posY = [(0.02,6.52,2.93),(0.01,5.53,2.8),(0.03,4.54,2.88),(0.03,3.51,2.84),(0.04,2.52,2.82),(0.04,1.5,2.79)]
cluster_negY = [(-0.02,-5.48,2.68),(0,-4.52,2.69),(-0.01,-3.54,2.65),(0.02,-2.52,2.69),(0,-1.46,2.68)]

cluster_20 = [(0.0, -1.49, -4.0), (0.0, -1.51, -3.503), (0.0, -1.52, -3.503), (0.0, -1.53, -2.51), (0.0, -1.537, -2.0), 
              (0.0, -1.545, -1.504), (0.0, -1.556, -1.00), (0.0, -1.568, -0.5), (0.0, -1.579, 0.0), (0.0, -1.587, 0.501), 
              (0.0, -1.579, 1.00), (0.0, -1.609, 1.5), (0.0, -1.621, 1.999), (0.0, -1.632, 2.499), (0.0, -1.647, 2.999), 
              (0.0, -1.656, 3.501), (0.0, -1.669, 4.00), (0.0, -1.679, 4.5), (0.0, -1.691, 5.00), (0.0, -1.707, 5.50)]

cluster_10 = [(0.0, -1.49, -4.0), (0.0, -1.52, -3.503), (0.0, -1.537, -2.0), 
              (0.0, -1.545, -1.504), (0.0, -1.568, -0.5), (0.0, -1.587, 0.501), 
              (0.0, -1.579, 1.00), (0.0, -1.621, 1.999), (0.0, -1.647, 2.999), 
              (0.0, -1.656, 3.501), (0.0, -1.679, 4.5), (0.0, -1.707, 5.50)]

z_10= [2.54, 2.55, 2.578, 2.598, 2.61, 2.638, 2.656, 2.69, 2.7, 2.73]
z_20 = [2.54, 2.523, 2.55, 2.578, 2.578, 2.574, 2.598, 2.60, 2.61, 2.623, 2.638, 2.650, 2.656, 2.67, 2.69, 2.695, 2.7, 2.72, 2.73, 2.75]

# Y for drone means Z for optitrack

START_XY = (-2,-2)
DROP_XYZ = (0,0,1.25) # at origin, for x-config
CRUISE_ALT = 1.5
RELAY = 0

TARGET_XWY = (0, 6.25, 2.35) # at the end of the pool, for line config

# Set local NED target, fly to position
def fly_to_target(x,y,z):
    """
    x: meters North of origin
    y: meters East of origin
    z: meters Down (negative = altitude above ground)
    """
    # Bitmask: ignore velocity, acceleration, and yaw (only track position)
    type_mask = 0b0000111111111000
    

    master.mav.set_position_target_local_ned_send(
        0,                                   # time_boot_ms (not used)
        master.target_system,
        master.target_component,
        mavutil.mavlink.MAV_FRAME_LOCAL_NED, # Target relative to EKF origin
        type_mask,
        x, y, z,                             # Positions in meters
        0, 0, 0,                             # Velocities (ignored)
        0, 0, 0,                             # Acceleration (ignored)
        0, 0                                 # Yaw, Yaw rate (ignored)
    )

# Fly to target using DROP_XYZ
def fly_to_dropzone():
    x,y,z = TARGET_XWY
    fly_to_target(x,y,z)
    wait_until_reached(x,y,z)


def set_magnet(state):
    master.set_relay(RELAY, state)


# Takeoff command wrapper
def takeoff():
    master.set_mode('GUIDED')
    master.mav.command_long_send(
        master.target_system, master.target_component,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
        0, 0, 0, 0, 0, 0, 0, 1.0  # Takeoff to 1.0 meter
    )


# Return to GPS global origin
def return_and_land():
    x,y=START_XY
    fly_to_target(x,y,CRUISE_ALT)
    wait_until_reached(x,y,CRUISE_ALT)
    master.set_mode('LAND')

def wait_until_reached(
    target_x,
    target_y,
    target_z,
    horizontal_tolerance=0.08,
    vertical_tolerance=0.08,
    max_velocity=0.3,
    stable_readings=3,
    timeout=20
):
    start = time.monotonic()
    stable_count = 0
    while time.monotonic() - start < timeout:
        msg = master.recv_match(
            type='LOCAL_POSITION_NED',
            blocking=True,
            timeout=1
        )
        if msg is None:
            continue

        # Position error
        dx = target_x - msg.x
        dy = target_y - msg.y
        dz = target_z - msg.z
        horizontal_error = math.sqrt(dx**2 + dy**2)
        vertical_error = abs(dz)

        # Actual velocity
        speed = math.sqrt(
            msg.vx**2 +
            msg.vy**2 +
            msg.vz**2
        )
        print(
            f"H Error: {horizontal_error:.2f}m | "
            f"V Error: {vertical_error:.2f}m | "
            f"Speed: {speed:.2f}m/s"
        )
        # Check arrival and settling
        if (
            horizontal_error <= horizontal_tolerance
            and vertical_error <= vertical_tolerance
            and speed <= max_velocity
        ):
            stable_count += 1
        else:
            stable_count = 0
        if stable_count >= stable_readings:
            print("Waypoint reached and stabilized!")
            return True
    print("Waypoint timeout!")
    return False

# Main routine

takeoff()

time.sleep(5)

clusters = [cluster_10]

for cluster in clusters:

    set_magnet(1)

    for target in cluster:
        x,z,y = target # make sure z is negative for up, positive for down
        y=-y

        fly_to_target(x,y,CRUISE_ALT)
        wait_until_reached(x,y,CRUISE_ALT)

        fly_to_target(x,y,z-0.13)
        wait_until_reached(x,y,z-0.13)
        time.sleep(1)

        fly_to_target(x,y,CRUISE_ALT)
        wait_until_reached(x,y,CRUISE_ALT)
    
    fly_to_dropzone()

    set_magnet(0)
    time.sleep(2)


return_and_land()


# all_z = [2.54, 2.523, 2.55, 2.578, 2.578, 2.574, 2.598, 2.60, 2.61, 2.623, 2.638, 2.650, 2.656, 2.67, 2.69, 2.695, 2.7, 2.72, 2.73, 2.75]
# 2.35