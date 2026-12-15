import time
from pymavlink import mavutil

# Connect to MAVProxy output
master = mavutil.mavlink_connection('udpin:127.0.0.1:14550')
master.wait_heartbeat()

cluster_posX = [(1.5,0,A), (2.5,0,A), (3.5,0,A), (4.5,0,A), (5.5,0,A)]
cluster_negX = [(-1.5,0,A), (-2.5,0,A), (-3.5,0,A), (-4.5,0,A), (-5.5,0,A)]
cluster_posZ = [(0,1.5,A), (0,2.5,A), (0,3.5,A), (0,4.5,A), (0,5.5,A)]
cluster_negZ = [(0,-1.5,A), (0,-2.5,A), (0,-3.5,A), (0,-4.5,A), (0,-5.5,A)]

START_XY = (-2,-2)
DROP_XYZ = (0,0,0)
PICKUP_ALT = 1
CRUISE_ALT = 0
RELAY = 1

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
    fly_to_target(x,y,0)
    time.sleep(5)
    master.set_mode('LAND')

# Main routine

takeoff()

time.sleep(5)

clusters = [cluster_negZ, cluster_posZ, cluster_negX, cluster_posX]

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
    
    fly_to_dropzone()
    time.sleep(5)

    set_magnet(0)
    time.sleep(1)


return_and_land()