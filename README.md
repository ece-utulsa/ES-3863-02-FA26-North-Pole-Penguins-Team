# North Pole Penguins: Autonomous Payload Quadcopter

ES-3863-02 Hardware Design for Robotic Systems, University of Tulsa, Fall 2026

Team lead: Nadia Pavlov · Team: Nick Boeck, Andrew Bryson, Ethan Clegg, with help from Sam · Colors: green and white · Symbol: penguin

## What this is

A 1.5 kg quadcopter that flies itself inside an OptiTrack motion-capture arena. It picks up magnetic payloads with an electromagnet and drops them on a moving scoring platform. On Dec 16, 2026, it scored 1900 points across 4 official runs, with 19 of 20 payloads in the center ring on the best run.

| Subsystem | What we used |
| --- | --- |
| Flight controller | Holybro Pixhawk 6C, ArduCopter 4.7.1, firmware target `Pixhawk6C` |
| Propulsion | 4 x Hobbywing XRotor Pro 40A (PWM), 4 x T-Motor AS2814 900KV long shaft, 9 in 2-blade props, 4S 5200 mAh LiPo |
| Power | Matek PDB-HEX, Holybro PM02 |
| Radio control | FrSky Taranis Q X7, FrSky X8R (D16, SBUS) |
| Telemetry | SiK radio pair at 460800 baud on TELEM1 |
| Positioning | OptiTrack Motive over NatNet, bridged by MAVProxy on a ground PC. No GPS, no compass. |
| Payload | 12 V electromagnet on a 5 V relay (SRD-05VDC-SL-C), switched from FMU GPIO 50 |
| Frame | Custom 3D-printed octagon body in PETG with M3 heat-set inserts |
| Autonomy | Python (pymavlink) scripts on the ground PC, GUIDED mode, local NED targets |

There is no computer on the aircraft. Motive streams pose to a ground PC, MAVProxy forwards it over the telemetry radio, and the mission script runs on the same PC.

## Repo layout

```
.
├── README.md                     This file
├── mav.parm                      Final flight controller parameters (load this)
├── mav_0_1.parm                  Earlier parameter snapshot
├── mav.tlog, mav.tlog.raw        Telemetry logs from flight testing
├── Documentation/
│   ├── drone-build-log.md        Dated build log, Aug to Dec, plus final configuration
│   ├── engineering-log.md        Faults and fixes, parameters to fly, design decisions
│   ├── AutonomyLog.md            Step-by-step commands to run an autonomous flight
│   ├── drone-optitrack-troubleshooting.md   VisOdom and origin problems
│   ├── drone-optitrack-mission.md           Mission concept and pseudocode
│   ├── motor-spin-troubleshooting.md        Motors not starting together
│   ├── prop_orientation.png      Which prop goes on which arm
│   ├── screwSizes.png            Fastener sizes
│   ├── EM_Parameters.png         Electromagnet relay parameters
│   ├── gitTips.txt               Pull, commit, push
│   └── Manuals/                  Vendor manuals and datasheets
│       ├── FrSky_Taranis_QX7_User_Manual_EN.pdf, FrSky_Taranis_QX7_Manual_FR.pdf
│       ├── FrSky_X8R_Manual.pdf
│       ├── Hobbywing_XRotor_Pro_ESC_Manual.pdf
│       ├── Holybro_SiK_Radio_V3_Quick_Start.pdf, RFD900x_Datasheet.pdf
│       ├── Matek_PDB-HEX_Manual.pdf
│       └── Songle_SRD-05VDC-SL-C_Datasheet.pdf   Relay
├── Electrical/
│   ├── KiCad/                    Wiring schematic (KiCad project, 9 sheets incl. status sheet)
│   ├── Penguin Drone Wiring.pdf  Schematic as PDF
│   ├── Quadcopter Wiring Diagram Rev G.pdf  Formal wiring drawing, current revision
│   ├── Quadcopter Wiring Diagram Rev F.pdf  Previous revision
│   ├── Harness_schedule.csv      Wire list, harnesses H01 to H05
│   └── electromagnet_wiring.png, wiringDiagram.dxf   Relay and magnet sketch
├── Mechanical/
│   ├── FCStd/                    FreeCAD source for every part
│   ├── stl/                      Print-ready parts (mounts, legs, marker holders, payloads)
│   ├── stl/fullModel/            Main airframe parts
│   ├── production_files/         Sliced prop arm for a Prusa CORE One (PETG)
│   ├── dxf/                      Fish payload outline
│   └── Component Dimensions, Marker Properties, PDB Mount Dimensions.txt
├── Planning/                     Early concept model and planning notes
└── Software/
    ├── mission-20.py             Competition mission: 20 payloads in one line
    ├── mission-10.py             Same mission, 10 payloads
    ├── mission-revise.py         Development version with cluster and line layouts
    ├── mission.py                First GUIDED test script
    ├── monitor_pos.py            Prints position and velocity at 5 Hz
    ├── target_locations.ods      Payload positions measured in Motive
    └── fix: asynchronous motor startup through ESC throttle calibration   ESC calibration procedure
```

## Building the same drone

### 1. Get the parts

Start with the subsystem table above. Manuals and datasheets for the ESCs, PDB, radios, receiver and relay are in `Documentation/Manuals/`. The Pixhawk 6C, PM02 and AS2814 motors are documented online only: see [Holybro's Pixhawk 6C docs](https://docs.holybro.com/autopilot/pixhawk-6c), [PX4's PM02 page](https://docs.px4.io/main/en/power_module/holybro_pm02.html) and [T-Motor's AS2814 page](https://store.tmotor.com/goods.php?id=939). You also need M3 heat-set inserts and screws (`Documentation/screwSizes.png`), XT60 connectors, 12 and 16 AWG power wire, and a FAT32 microSD card for the Pixhawk.

### 2. Print the frame

- Main airframe: everything in `Mechanical/stl/fullModel/` (octagon plates, prop arms, top shell, electromagnet holder, legs).
- Mounts: `ESC-mount-Body.stl`, `PDB-mount-Body.stl`, `PWM-DB-mount-Body.stl`, `Radio-Holder-Body001/002.stl`, `baseboard.stl` and `baseboard-standOff.stl` from `Mechanical/stl/`.
- OptiTrack markers: `markerMount_*cm_new.stl` and `M4-marker-screw-holder-Body.stl`.
- Optional: penguin face, beak and feet.
- Use `Mechanical/FCStd/Full_Drone_Body.FCStd` to check quantities and how the parts fit.

We printed in PETG with a 0.4 mm nozzle at 0.2 mm layers. The prop arm alone takes about 12 hours (`Mechanical/production_files/`). Press in M3 heat-set inserts where the models show them.

### 3. Wire it

Follow the KiCad schematic in `Electrical/KiCad/` and the formal drawing, `Electrical/Quadcopter Wiring Diagram Rev G.pdf`. The status sheet in the schematic marks which connections were confirmed from photos and which still need checking.

Two known wiring faults in our build. Fix them in yours:

- **The PM02 is in series with all motor current.** Its leads are rated 30 A continuous. Wire the battery straight to the PDB-HEX and power the Pixhawk from the PM02 on a side branch. If you want motor current limiting, add a current sensor rated for the full motor current.
- **The battery sense port is mismatched.** Our PM02 is plugged into POWER2, but the parameters read POWER1. Plug it into POWER1, or change `BATT_VOLT_PIN` and `BATT_CURR_PIN`.

ESC signal wires go to the Pixhawk's I/O PWM OUT through the PWM breakout (outputs 2 to 5), not to FMU PWM OUT. The relay input goes to FMU PWM OUT 1.

### 4. Set up the flight controller

1. Flash ArduCopter with the `Pixhawk6C` target, not `Pixhawk6C-bdshot`.
2. Insert a FAT32 microSD card.
3. Load `mav.parm` in Mission Planner (Config > Full Parameter List > Load from file).
4. Redo the accelerometer and radio calibrations. The offsets in the file belong to our airframe.
5. Calibrate the ESCs together using the procedure in `Software/fix: asynchronous motor startup...`. Repeat it whenever motors start unevenly.
6. With props off, run Motor Test. Arm A is front right, then B, C, D clockwise. A and C spin CCW, B and D spin CW. Match the props using `Documentation/prop_orientation.png`.

The engineering log explains every parameter group and why each value was chosen.

### 5. Set up the radio

On the Taranis Q X7: Mode 2, bind the X8R in D16, receiver failsafe set to no pulses. Arming is two-stage: turn SF on, then hold SH for 1.5 s at zero throttle. SF off disarms immediately. The logical-switch setup is in `Documentation/drone-build-log.md` under Arming.

### 6. Connect OptiTrack

1. Put at least four markers on the aircraft in an asymmetric pattern and create a rigid body in Motive. Note its ID.
2. Put the ground PC on the same network as the Motive server.
3. Follow `Documentation/AutonomyLog.md`. Start MAVProxy at 460800 baud, load the `optitrack` module, set the server, client and rigid body ID, start it, then run `setorigin`.
4. The pre-arm check should pass with no "VisOdom not healthy" message. If it doesn't, see `Documentation/drone-optitrack-troubleshooting.md`.

### 7. Lay out the field and fly

1. Place the payloads along a straight line ending at the target. The positions are in `Software/target_locations.ods` and the coordinates are in `Software/mission-20.py`.
2. Measure each payload's height in Motive and update the height list in the script.
3. Fly manually first. Then arm from the radio, switch to GUIDED and run `python3 mission-20.py` in a second terminal.
4. Keep a hand on the transmitter. Use the Land switch to stop the mission. Don't switch to Stabilize or AltHold with the throttle at zero, because the drone will drop.

## When something goes wrong

| Problem | Where to look |
| --- | --- |
| ESCs beep slowly, no motor response | Wrong firmware target; `drone-build-log.md`, Oct 12 |
| Motors start at different throttle | ESC calibration note in `Software/`; `motor-spin-troubleshooting.md` |
| Drone flips on takeoff | Motor order, spin direction and props; `prop_orientation.png` |
| "VisOdom not healthy" | `drone-optitrack-troubleshooting.md`; telemetry baud and radio settings |
| Drone not on the map | Run `setorigin` after `optitrack start` |
| GUIDED takeoff keeps climbing | Height must come from OptiTrack (`EK3_SRC1_POSZ 6`) and `TERRAIN_ENABLE 0` |
| Magnet does not switch | Relay parameters in `EM_Parameters.png`; scripts use relay 0 |
| Arming fails with "Logging failed" | Insert a FAT32 microSD card |

`Documentation/engineering-log.md` lists every fault we hit, its root cause and the fix.

## Team

| Member | Main areas |
| --- | --- |
| Nadia Pavlov (lead) | Autonomy, mission scripts, electromagnet, build log, legs and payloads |
| Nick Boeck | Airframe design in FreeCAD, ESC calibration fix, motor repair |
| Andrew Bryson | Electronics mounts, heat-set inserts, KiCad wiring schematic |
| Ethan Clegg | Flight controller and radio setup, troubleshooting guide, formal wiring drawing, documentation |
| Sam | OptiTrack troubleshooting, position monitoring and waypoint convergence code |

Instructor: William Friedel.
