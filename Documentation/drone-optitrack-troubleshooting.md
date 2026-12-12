# Troubleshooting MAVProxy and Optitrack

## Starting OptiTrack

```
mavproxy.py --master=/dev/ttyUSB0 --baudrate 460800 --out 127.0.0.1:14550

module load optitrack
optitrack set server 192.168.1.10
optitrack set client 192.168.1.240
optitrack set obj_id 1
optitrack set multicast False
optitrack set print_lv 0
optitrack start

setorigin LAT LON ALT
```

## Problem: VisOdom not healthy

QGroundControl pre-flight fails because VisOdom not healthy.

- **Cause:** Communication link failure between Motive server and flight controller. This can occur at any of the following links:
    - Motive server <---> MAVproxy on GCS
    - GCS telem radio <---> drone telem radio
    - Drone telem radio <---> flight controller
- **Background:**
    The VisOdom check uses the following equation to see if the flight controller has received VisOdom data in the last 300 ms. If 300ms have passed between an update, the flag is raised.

    $healthy=(now\_ms−last\_update\_ms)<300 ms$

    There are two reasons this can happen:
    1. Data link broken between motive server and FC
    2. Telemetry radio buffer overflow. Updates come in faster than the radios can process them, so the comm link is oversaturated and packets drop.

    Resolving the issue requires validating the connection is live, and configuring radios to use high data rate to avoid buffer overflow.

- **Troubleshooting Steps:**
    - Verify Motive server is on and streaming.
    - Verify MAVProxy on GCS can access Motive server stream
        - Make sure on right WiFi network
        - Verify using configuration in above commands.
        - At this point, MAVProxy can be used over a **direct USB connection** to the flight controller to check if optitrack data is flowing (may need to change mavproxy.py command parameters). Check QGC Mavlink Packet Inspector for `ATT_POS_MOCAP` packets.
    - Use telemetry radio that can support high baudrate:
        - [RFD900x](https://files.rfdesign.com.au/Files/documents/RFD900x%20DataSheet.pdf)
    - Verify telemetry radios are connected (flashing green).
        - [SIK radios can be manually configured using Mission Planner](https://ardupilot.org/copter/docs/common-configuring-a-telemetry-radio-using-mission-planner.html)
        - Set baud rate to something high (`460800` has worked before, but go as high as the device allows.)
        - Set air speed to something high (ie. 125 kbps)
        - Disable ECC (error correcting code), which adds a lot of data to each packet.
    - Verify flight controller can access telemetry radio.
        - FC `serial1` parameter must be set to same baudrate as telemetry radios.

**Note:** A higher baudrate or air speed will not necessarily permanently resolve the issue. If the OptiTrack refresh rate is even slightly higher than the telem. radio transmission rate, then the buffers will eventually fill and packets will drop. The precise cutoff for baudrate / air speed needed to outpace the OptiTrack updates is not yet known.

## Problem: VisOdom healthy, but drone doesn't appear on map

- **Cause:** Drone does not have GPS global origin for reference point.
- **Background:**
    VisOdom source code fuses GPS global origin into calculations. No stored origin means no calculations.
- **Solution:**
    - Use google maps to find lat/lon that is approximately in the optitrack arena
    - In MAVProxy console: `setorigin LAT LON ALT`

## If it works:
- Drone should be armable (no VisOdom pre-flight failure)
- Check QGC Mavlink Inspector for `ATT_POS_MOCAP` packets
    - This will **NOT** appear if connecting in QGC over telemetry radio.
    - This will appear if connecting over direct USB.
        - This is due to how the flight controller chooses to publish different mavlink packets.

## Next Steps: Autonomous navigation using optitrack data

### Using GPS coordinates

- Use google maps to get lat/lon coords for your targets, or calculate meter offsets from reference point and derive target lat/lon coords.

$ΔLat≈Meters North / 111139$

$ΔLon≈Meters East / 111139×cos⁡(Origin Lat)$

You can use these coordinates to create a mission plan that can be run from QGC.

**Main Concern:** We may not be able to derive precise enough lat/lon to get over the targets.
      

### Using Local NED
- Use Motive to measure out X/Y/Z meter offsets from a known reference point.
- Use python script to set flight mode to `GUIDED` and send `mav.set_position_target_local_ned_send` packets with X/Y/Z positions relative to EKF origin.

## Next Steps: Basic Tests

- Run the drone in the optitrack arena, take off manually, switch to position hold (or similar), and see if drone can hold.
- If drone can hold, use guided mode to move the drone to a waypoint a few meters away (must be careful with reference GPS origin!)
- Write python MAVProxy script to send a position target using a local XYZ coord (keep it small at first, be ready for manual takeover).