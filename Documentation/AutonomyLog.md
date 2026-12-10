## To run MAVProxy
``` source ~/mavproxy-venv/bin/active ```

## SIK Radio id:
- when plugged into PC 2: ```../../ttyUSB0```
- or use ```/dev/serial/by-id/...```

## PC 2 IP Adress: 
```192.168.1.240/24```

## Quickstart
```mavproxy.py --master=/dev/ttyUSB0```

## To check QGC Baud Rate: 
- Normally, MAVProxy autodetects baud rate
- Check QGC Baud Rate: Application Settings → Comm Links.
- To set baud rate: ```mavproxy.py --master=/dev/ttyUSB0 --baudrate=57600```

## Startup Options
- ```--quadcopter``` use quadcopter controls
- ```--out`` forawrd MAVLink packets to remote device (if multiple ground station computers)
- ```--show-errors``` show error packets
- ```--aircraft``` name of aircraft being flown (keep logfiles organized)
- ```--mission``` give mission a name for flight log

## Local Forwarding
- To connect with QGC: ```mavproxy.py --master=/dev/ttyACM0 --baudrate 115200 --out 127.0.0.1:14550```
- or use shortcut: ```mavproxy.py --out 127.0.0.1:14550```
- open the ground station software and select a UDP connection on port 14550.

## Sources
- Optitrack with MAVProxy: [Optitrack for Non-GPS Navigation](https://ardupilot.org/copter/docs/common-optitrack.html)
- MAVProxy: [Download and Installation](https://ardupilot.org/mavproxy/docs/getting_started/download_and_installation.html)
- Commands Through MAVProxy: [UAV Configuration](https://ardupilot.org/mavproxy/docs/uav_configuration/index.html)
- Graphing APM Logs: [MAVExplorer](https://ardupilot.org/mavproxy/docs/analysis/mavexp.html)