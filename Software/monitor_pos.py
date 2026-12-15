import time
import math
from pymavlink import mavutil

# Connect to MAVProxy output
master = mavutil.mavlink_connection('udpin:127.0.0.1:14550')
master.wait_heartbeat()

master.mav.command_long_send(
    master.target_system,
    master.target_component,
    mavutil.mavlink.MAV_CMD_SET_MESSAGE_INTERVAL,
    0,
    mavutil.mavlink.MAVLINK_MSG_ID_LOCAL_POSITION_NED,
    200000,  # 200 ms = 5 Hz
    0, 0, 0, 0, 0
)

start = time.monotonic()

while True:

        msg = master.recv_match(
            type='LOCAL_POSITION_NED',
            blocking=True,
            timeout=1
        )

        if msg is None:
            continue

        print(f'TIME: {time.monotonic() - start}')
        print(f'X: {msg.x}   Y: {msg.y}   Z: {msg.z}')
        print(f'Vx: {msg.vx}   Vy: {msg.vy}   Vz: {msg.vz}\n\n')