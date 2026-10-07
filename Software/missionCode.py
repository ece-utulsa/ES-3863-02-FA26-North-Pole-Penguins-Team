import time
from NatNetClient import NatNetClient
from pymavlink import mavutil
from util import quaternion_to_euler

positions = {}
rotations = {}

# This is a callback function that gets connected to the NatNet client. It is called once per rigid body per frame
def receive_rigid_body_frame(id, position, rotation_quaternion):
    # Position and rotation received
    positions[id] = position
    # The rotation is in quaternion. We need to convert it to euler angles
    # rotx, roty, rotz = quaternion_to_euler(rotation_quaternion)
    # Store the roll pitch and yaw angles
    # rotations[id] = (rotx, roty, rotz)
    rotations[id] = rotation_quaternion

def main():
    mavlink_connection_string='udpin:127.0.0.1:14550'
    clientAddress = "192.168.1.30"
    optitrackServerAddress = "192.168.1.10"
    robot_id = 24                   # Robot ID in OptiTrack Software
    homeLat = 36.1500053181808
    homeLong = -95.9441225230694
    homeAlt = 234.696

    # This will create a new NatNet client
    streaming_client = NatNetClient()
    streaming_client.set_client_address(clientAddress)
    streaming_client.set_server_address(optitrackServerAddress)
    streaming_client.set_use_multicast(False)
    # Configure the streaming client to call our rigid body handler on the emulator to send data out.
    streaming_client.rigid_body_listener = receive_rigid_body_frame


    # mavlink connection
    mavlink_connection = mavutil.mavlink_connection(mavlink_connection_string)

    mavlink_connection.wait_heartbeat()
    print("Heartbeat from system (system %u component %u)" % (mavlink_connection.target_system, mavlink_connection.target_component))


    mavlink_connection.mav.set_gps_global_origin_send(
        mavlink_connection.target_system, 
        int(homeLat * 1e7),   # Convert latitude to the required format
        int(homeLong * 1e7),  # Convert longitude to the required format
        int(homeAlt),         # Ensure altitude is an integer
        int(time.time() * 1e6)         # Ensure time_usec is an integer
    )

       # Start up the streaming client now that the callbacks are set up.
    # This will run perpetually, and operate on a separate thread.
    is_running = streaming_client.run()
    while is_running:
        if robot_id in positions:
            # last position
            print('Last position', positions[robot_id], ' rotation', rotations[robot_id])
            # print(positions[robot_id][0])

            mavlink_connection.mav.att_pos_mocap_send(
            int(time.time() * 1e6),  # timestamp in microseconds
            [- rotations[robot_id][0],rotations[robot_id][1],rotations[robot_id][3],rotations[robot_id][2]],
            #rotations[robot_id],  # quaternion list [w, x, y, z]
            - (positions[robot_id][0]),  # x position
            - (positions[robot_id][2]),  # y position
            (homeAlt - positions[robot_id][1] - 0.4268)   # z position
            )

        time.sleep(0.02) #Run at preferred frequency

if __name__ == "__main__":
    main()