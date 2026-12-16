import time
from pymavlink import mavutil

# Connect to MAVProxy output
master = mavutil.mavlink_connection('udpin:127.0.0.1:14550')
master.wait_heartbeat()

targets = [(1,1,-1), (-1,-1,-1)]
DROP_XYZ = (3,3,-2)
PICKUP_ALT = -2
MAGNET_PIN = 0
magnet_state = False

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
    fly_to_target(DROP_XYZ)

# Descend to altitude for picking up payload
#def descend_to_pickup_alt():
#    ...

# Turn electromagnet on and off
def magnet_on():
    master.set_relay(MAGNET_PIN, 1)

    # Turn electromagnet on and off
def magnet_off():
    master.set_relay(MAGNET_PIN, 0)

# Takeoff command wrapper
def takeoff(x):
    master.set_mode('GUIDED')
    master.mav.command_long_send(
        master.target_system, master.target_component,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
        0, 0, 0, 0, 0, 0, 0, x  # Takeoff to 1.0 meter
    )


# Return to GPS global origin
def land():
    master.set_mode('LAND')

# Main routine

# magnet_on()

# input('bruh')
# # time.sleep(5)

# magnet_off()

takeoff(1.0)

time.sleep(5)

fly_to_target(-2.0, -2.0, 1.0)
time.sleep(10)

# fly_to_target(2.0, -2.0, 1.0)
# time.sleep(5)

# fly_to_target(2.0, -3.0, 1.0)
# time.sleep(5)

land()


# for target in targets:

#     x,y,z = target # make sure z is negative for up, positive for down

#     fly_to_target(x,y,z)

#     #descend_to_pickup_alt(x,y,PICKUP_ALT)
#     fly_to_target(x,y,PICKUP_ALT)

#     toggle_magnet()

#     fly_to_dropzone()

#     toggle_magnet()


# return_and_land()