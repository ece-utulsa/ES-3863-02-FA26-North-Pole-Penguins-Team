import time
from pymavlink import mavutil

# Connect to MAVProxy output
master = mavutil.mavlink_connection('udpin:127.0.0.1:14550')
master.wait_heartbeat()

cluster_posX = [(4.5,-0.06,2.77), (3.52,-0.06,2.78), (2.47,0,2.77), (1.5,-0.2,2.75)]
cluster_negX = [(-4.5,0.03,2.76),(-3.51,0.02,2.77),(-2.53,0.04,2.78),(-1.5,0.04,2.77)]
cluster_posY = [(0.02,6.52,2.93),(0.01,5.53,2.8),(0.03,4.54,2.88),(0.03,3.51,2.84),(0.04,2.52,2.82),(0.04,1.5,2.79)]
cluster_negY = [(-0.02,-5.48,2.68),(0,-4.52,2.69),(-0.01,-3.54,2.65),(0.02,-2.52,2.69),(0,-1.46,2.68)]

# Y for drone means Z for optitrack

START_XY = (-2,-2)
DROP_XYZ = (0,0,1.0)
CRUISE_ALT = 1.0
RELAY = 0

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
    x,y,z = DROP_XYZ
    fly_to_target(x,y,z)

# Descend to altitude for picking up payload
#def descend_to_pickup_alt():
#    ...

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
    time.sleep(5)
    master.set_mode('LAND')

# Main routine

takeoff()

time.sleep(5)

clusters = [cluster_negY]

for cluster in clusters:

    set_magnet(1)

    for target in cluster:
        x,y,z = target # make sure z is negative for up, positive for down

        fly_to_target(x,y,CRUISE_ALT)
        time.sleep(5)

        fly_to_target(x,y,z)
        time.sleep(5)

        fly_to_target(x,y,CRUISE_ALT)
        time.sleep(5)
    
    # fly_to_dropzone()
    time.sleep(5)

    # set_magnet(0)
    time.sleep(2)


return_and_land()