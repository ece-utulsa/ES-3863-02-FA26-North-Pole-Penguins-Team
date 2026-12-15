## To run MAVProxy
``` source ~/mavproxy-venv/bin/activate ```

## SIK Radio id:
- when plugged into PC 2: ```../../ttyUSB0```
- or use ```/dev/serial/by-id/...```

## PC 2 IP Adress: 
```192.168.1.240/24```

## Quickstart
```mavproxy.py --master=/dev/ttyUSB0 --baudrate 460800 --out=udp:127.0.0.1:14550```
- If plugged in through USB-C: ```mavproxy.py --master=/dev/ttyACM1 --baudrate 57600 --out=udp:127.0.0.1:14550```


## To check QGC Baud Rate: 
- Normally, MAVProxy autodetects baud rate
- Check QGC Baud Rate: Application Settings → Comm Links.
- To set baud rate: ```mavproxy.py --master=/dev/ttyUSB0 --baudrate=57600```

## Startup Options
- ```--quadcopter``` use quadcopter controls
- ```--out``` forawrd MAVLink packets to remote device (if multiple ground station computers)
- ```--show-errors``` show error packets
- ```--aircraft``` name of aircraft being flown (keep logfiles organized)
- ```--mission``` give mission a name for flight log

## Local Forwarding
- To connect with QGC: ```mavproxy.py --master=/dev/ttyUSB0 --baudrate 460800 --out 127.0.0.1:14550```
- or use shortcut: ```mavproxy.py --out 127.0.0.1:14550```
- open the ground station software and select a UDP connection on port 14550.
- make sure Baud Rate is correct
- if not working, use ```ls /dev``` to check USB connection

## To watch optitrack location (not in MAVProxy):
- (make sure you have correct NATNET version)
```
cd /home/alice/natnet41/samples/PythonClient
ls -la
python3 PythonSample.py
```
- Server IP: 192.168.1.10
- Client IP: 192.168.1.240

## Start Optitrack in MAVProxy
```
module load optitrack
optitrack set server 192.168.1.10
optitrack set client 192.168.1.240
optitrack set obj_id 24
optitrack set multicast False
optitrack set print_lv 0
optitrack start
```
- If worked: 
```
AP: EKF3 IMU1 tilt alignment complete
AP: EKF3 IMU0 tilt alignment complete
AP: EKF3 IMU0 yaw aligned
AP: EKF3 IMU1 yaw aligned
```
- If not working: check wifi

## To set origin after starting Optitrack:
``` setorigin LAT LONG ALT ```
- pool is approximately ```setorigin 36.149989 -95.944164 0```

## Autonomous Flight without Python
- set speed: ```setspeed N```
- to arm (in GUIDED): ```arm throttle```
- takeoff and hover: ```takeoff ALTITUDE_IN_METERS```
- go to position (make sure Z in negative for up): ``` position X Y Z ```

## To change speed:
``` setspeed N```
- N is in meters/second
- should work in guided mode

## Full Instructions to run autonomous flight:
- Terminal One:
```
source ~/mavproxy-venv/bin/activate

mavproxy.py --master=/dev/ttyUSB0 --baudrate 460800 --out 127.0.0.1:14550

module load optitrack
optitrack set server 192.168.1.10
optitrack set client 192.168.1.240
optitrack set obj_id 24
optitrack set multicast False
optitrack set print_lv 0
optitrack start

setorigin 36.149989 -95.944164 0

setspeed N
```
- Arm using RC
- Terminal Two:
```
source ~/mavproxy-venv/bin/activate
cd path/to/mission/script
python3 mission.py
```

## Sources
- Optitrack with MAVProxy: [Optitrack for Non-GPS Navigation](https://ardupilot.org/copter/docs/common-optitrack.html)
- MAVProxy: [Download and Installation](https://ardupilot.org/mavproxy/docs/getting_started/download_and_installation.html)
- Commands Through MAVProxy: [UAV Configuration](https://ardupilot.org/mavproxy/docs/uav_configuration/index.html)
- Graphing APM Logs: [MAVExplorer](https://ardupilot.org/mavproxy/docs/analysis/mavexp.html)
- Flying through MAVProxy:[Long Commands](https://ardupilot.org/mavproxy/docs/modules/cmdlong.html)