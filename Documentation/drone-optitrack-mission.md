# Mission Concept

## Setup
- MAVProxy session with `--out udp:127.0.0.1:14550`
- GPS Origin from some point in pool.
    - The actual GPS doesn't really matter (?), as long as the drone starts at the same origin point each time, and all targets measured from the same origin.
- XYZ meter offsets measured from origin point
- Electromagnet connected via FMU GPIO
    - Set as gripper via [servo control](https://ardupilot.org/copter/docs/common-gripper-servo.html)?
    - Need to identify which mavlink command controls this.

## Pymavlink Script
- import pymavlink.mavutil
- Connect to MAVProxy session
- Arm, take off to a base altitude.
    - [MAV_CMD_NAV_TAKEOFF](https://mavlink.io/en/messages/common.html#MAV_CMD_NAV_TAKEOFF)
- Set to `GUIDED` mode
    - mavutil `master.set_mode('GUIDED')`
- For each target XYZ:
    - fly to location using [SET_POSITION_TARGET_LOCAL_NED](https://mavlink.io/en/messages/common.html#SET_POSITION_TARGET_LOCAL_NED)
    - Reduce altitude to grab range (can use another target local NED). Note that positive values are down, negative are up.
    - Activate magnet:
        - Set up as [gripper](https://mavlink.io/en/messages/common.html#MAV_CMD_DO_GRIPPER) or [servo](https://mavlink.io/en/messages/common.html#MAV_CMD_DO_SET_SERVO) or some other way?
    - Set local NED target to drop zone
    - Release magnet
- Return to global origin
- Land
- Disarm


### Pseudocode
```
import time
from pymavlink import mavutil

# Connect to MAVProxy output
master = mavutil.mavlink_connection('udpin:127.0.0.1:14550')
master.wait_heartbeat()

targets = [(x1,y1,z1), (x2,y2,z2), ... ]
DROP_XYZ = (x,y,z)

# Set local NED target, fly to position
def fly_to_target(x,y,z):
    ...

# Fly to target using DROP_XYZ
def fly_to_dropzone():
    ...

# Descend to altitude for picking up payload
def descend_to_pickup_alt():
    ...

# Turn electromagnet on and off
def toggle_magnet():
    ...

# Takeoff command wrapper
def takeoff():
    ...

# Land and disarm command wrapper
def land_and_disarm():
    ...

# Return to GPS global origin
def return_to_origin():
    ...

# Main routine

takeoff()

time.sleep(5)

for target in targets:

    x,y,z = target # make sure z is negative for up, positive for down

    fly_to_target(x,y,z)

    descend_to_pickup_alt()

    toggle_magnet()

    fly_to_dropzone()

    release_magnet()


return_to_origin()
land_and_disarm()

```
