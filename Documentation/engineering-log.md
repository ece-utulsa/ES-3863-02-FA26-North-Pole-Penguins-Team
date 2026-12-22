# North Pole Penguins Drone: Engineering Log

Dec 17, 2026 · @Ethan

## Current state

The project finished on Dec 16, 2026 with 1900 points across 4 official runs. The aircraft flies fully autonomously in GUIDED mode on OptiTrack pose, picks up payloads with a 12 V electromagnet, and drops them on the moving target.

The flown configuration is a 1.5 kg Quad X:

- **Flight controller:** Pixhawk 6C, ArduCopter 4.7.1
- **Propulsion:** 4 Hobbywing XRotor Pro 40A ESCs, T-Motor AS2814 900KV motors, 9 in props, 4S 5200 mAh battery
- **Ground link:** MAVProxy on a ground PC (PC 2) runs the OptiTrack bridge and sends pose to the drone over a SiK radio at 460800 baud.
- **Mission:** `Software/mission-20.py` sweeps a straight line of 20 payloads, then drops them all at the target.

**Open faults:** the PM02 is in series between the battery and the PDB, so it carries all motor current. Do not fly until rewired (E5). The battery monitor reads the empty POWER1 port while the PM02 is on POWER2, so voltage, current and battery failsafes are not working (E4).

Sources: team repo `Documentation/drone-build-log.md`, `AutonomyLog.md`, `Software/`, `mav.parm`, git history to commit “last log entry of this project!” (Dec 16), and the course folder wiring drawings.

## Error and fix register

Twelve faults were recorded: 8 resolved, 2 mitigated, 2 open. ESC calibration (E7) cost the most time and returned once (Nov 2, then Dec 14).

| ID | First seen | Symptom | Root cause | Fix | Status |
| --- | --- | --- | --- | --- | --- |
| E1 | Sep 6 | PDB connectors could not be used without direct soldering. | Board had solder pads only; matching connectors unavailable. | Spare PDB from the lab, later the Matek PDB-HEX. | Resolved |
| E2 | Oct 12 | ESCs beep slowly (about 1 Hz) during calibration; no throttle response. | Firmware target `Pixhawk6C-bdshot` drives bidirectional DShot, which the PWM-only XRotor Pro cannot read. | Reflashed `Pixhawk6C`; `BRD_SAFETY_DEFLT 0` because there is no GPS-mounted safety switch. | Resolved |
| E3 | Oct 12 | Motor 1 still gave the no-signal tone. | Poor contact at the PWM breakout. | Swapped and reseated connectors at the breakout. | Resolved |
| E4 | Oct 12 | `PreArm: Logging failed`; battery voltage read 0 V. | No SD card; battery monitor not set for the PM02. | FAT32 microSD; `BATT_MONITOR 4`, `BATT_VOLT_MULT 18.18`, `BATT_AMP_PERVLT 36.36`. Reopened Dec 17: the PM02 is plugged into POWER2 and POWER1 is empty, but `BATT_VOLT_PIN 8` and `BATT_CURR_PIN 4` read POWER1, so battery voltage and current are not measured. Fix: move the plug to POWER1, or set the BATT pins for POWER2. | Open |
| E5 | Oct 13 | After a flip, the PDB connector fed through the PM02 overheated and its solder melted. | Inverted motors drove stalled props; current passed the PM02 lead rating (30 A cont., 60 A burst). | PDB-HEX replaced the damaged board, but the PM02 still carries all motor current. `FS_CRASH_CHECK 1`; disarm with SF on any flip. Current limit raised from 55 A to 100 A. | Open |
| E6 | Nov 2 | Lift-off but unstable; motors did not respond as a set. | Motor order and spin direction did not match ArduCopter Quad X; some props on the wrong motors. | A to D clockwise from front-right; A and C CCW, B and D CW; matching props. Outputs 2 to 5 = Motor 2, 4, 1, 3. | Resolved |
| E7 | Nov 2, again Dec 14 | Motors A and D start at low throttle; B and C need much more. | XRotor Pro ESCs entered the programming menu instead of finishing throttle endpoint calibration. | Props off, USB off. Full throttle, then power-cycle the LiPo. Lower throttle within 3 s of the 2-beep tone (3 beeps = DEO on, 4 = DEO off). Power-cycle at minimum throttle. (Nick) Repeat periodically. | Mitigated |
| E8 | Dec 7 | Pre-arm fails with VisOdom not healthy; pose stopped after prearm checks were changed. | Flight controller got no pose within 300 ms: 57600 baud SiK link saturated, and link drops between Motive, MAVProxy and the radio. | Faster radios; SiK, `SERIAL1_BAUD` and MAVProxy all at 460800; keep prearm checks on. | Resolved |
| E9 | Dec 12 | GUIDED takeoff to 2 m climbed without stopping. `Terrain: clamping offset -239 to -30`. | `TERRAIN_ENABLE 1` with no GPS; EKF source set 1 used GPS for XY and baro for Z, so height was not from OptiTrack. | `TERRAIN_ENABLE 0`; `EK3_SRC1_POSXY 6`, `EK3_SRC1_POSZ 6`; `setorigin` altitude 0. | Resolved |
| E10 | Dec 12 | Crash in manual flight. | Props not re-tightened after the motor repair. | Check prop nuts after any motor work (pre-flight item). | Resolved |
| E11 | Dec 14 | Drone fell straight down after switching GUIDED to Stabilize / AltHold. | Throttle stick at zero; manual modes take thrust from the stick. | Raise throttle to hover before any switch out of GUIDED. RC10 now triggers Land as a safer exit. | Mitigated |
| E12 | Dec 11 | VisOdom healthy but the drone does not appear on the map. | No EKF global origin set. | `setorigin 36.149989 -95.944164 0` after starting OptiTrack. | Resolved |

**Why it flew with E5 open.** A 15 to 18 min hover on 5.2 Ah averages about 17 to 21 A, below the PM02’s 30 A continuous rating. The risk is a hard climb, a stalled prop or a flip, where current goes well past the rating, as on Oct 13.

**Recommended fix for E5.** Wire the battery straight to the PDB-HEX and put the PM02 on a side branch that powers only the Pixhawk. This removes the overload, but the PM02 then stops measuring motor current, so `MOT_BAT_CURR_MAX` no longer protects anything. To keep that protection, add a power module or current sensor rated for the full motor current.

## Parameters to fly

These are the settings the aircraft needs, grouped by function. Values are the final ones in `mav.parm`.

To set them up, load `mav.parm` in Mission Planner (Config > Full Parameter List > Load from file). Then redo the accelerometer, radio and ESC calibrations, because the calibration offsets in the file belong to this airframe. Rows marked ⚠ need a change before flying.

### Firmware and board

| Parameter | Value | Purpose |
| --- | --- | --- |
| Firmware target | ArduCopter 4.7.1, `Pixhawk6C` | The `-bdshot` build cannot drive the PWM-only XRotor Pro ESCs (E2). |
| `BRD_SAFETY_DEFLT` | 0 | No GPS module, so no hardware safety switch. |
| `LOG_BACKEND_TYPE` | 1 | Log to a FAT32 microSD card; without one, arming fails (E4). |

### Frame and motors

| Parameter | Value | Purpose |
| --- | --- | --- |
| `FRAME_CLASS` / `FRAME_TYPE` | 1 / 1 | Quad X. |
| `SERVO2` to `SERVO5_FUNCTION` | 34, 36, 33, 35 | Breakout OUT 2 to 5 drive arms C, B, A, D (Motor 2, 4, 1, 3). OUT 1 is unused. |
| `MOT_PWM_TYPE`, `MOT_PWM_MIN` / `MAX` | 0, 1000 / 2000 µs | Normal PWM range for the XRotor Pro. |
| `MOT_SPIN_ARM` / `MIN` / `MAX` | 0.20 / 0.30 / 0.95 | Every motor starts at idle; headroom at the top. |
| `MOT_THST_HOVER` | 0.229 | Learned hover throttle. Let it re-learn after a weight change. |
| ESC calibration | Procedure, not a parameter | Repeat when motors start unevenly (E7). |

Spin directions: A and C CCW, B and D CW, with matching props. Arms run A to D clockwise from front-right.

### Power and battery

| Parameter | Value | Purpose |
| --- | --- | --- |
| `BATT_MONITOR` | 4 | Analog voltage and current from the PM02. |
| `BATT_VOLT_MULT` / `BATT_AMP_PERVLT` | 18.18 / 36.36 | PM02 scaling. |
| `BATT_VOLT_PIN` / `BATT_CURR_PIN` ⚠ | 8 / 4 | These read POWER1, but the PM02 is on POWER2. Match the pins to the port, or move the plug (E4). |
| `BATT_CAPACITY` | 5200 mAh | 4S pack. |
| `MOT_BAT_CURR_MAX` ⚠ | 100 A | Set 55 A while the PM02 stays in the battery path (E5). Works only with a valid current reading. |
| `BATT_LOW_MAH` / `BATT_CRT_MAH` ⚠ | 0 / 0 | Not set. Recommended 1300 / 780 mAh with action Land. |

### Radio, modes and arming

| Parameter | Value | Purpose |
| --- | --- | --- |
| `RCMAP_ROLL` / `PITCH` / `THROTTLE` / `YAW` | 2 / 3 / 1 / 4 | Matches the Q X7 channel order. |
| `RC7_OPTION` | 153 | Arm / disarm from the transmitter’s L1 logical switch. |
| `RC10_OPTION` | 18 | Land from a switch. Safer than leaving GUIDED for a manual mode at zero throttle. |
| `FLTMODE_CH` | 8 | Flight mode channel. |
| `FLTMODE4` / `FLTMODE6` | 2 (AltHold) / 4 (Guided) | Other mode slots are Stabilize. |
| `FS_THR_ENABLE` / `FS_THR_VALUE` | 3 / 975 µs | Lost RC: Land. |

On the transmitter: Mode 2, X8R bound in D16 with SBUS out, receiver failsafe set to no pulses. To arm, turn SF on, then hold SH for 1.5 s with throttle at minimum. SF off disarms at once.

### Safety

| Parameter | Value | Purpose |
| --- | --- | --- |
| `FS_CRASH_CHECK` | 1 | Disarm on a detected crash. |
| `FS_VIBE_ENABLE` | 1 | Vibration failsafe. |
| `DISARM_DELAY` | 10 s | Auto-disarm at idle. |
| `RTL_ALT_M` | 3.048 m | Indoor-safe return height. |
| `FENCE_ENABLE` | 0 | No geofence. |

### Position from OptiTrack

| Parameter | Value | Purpose |
| --- | --- | --- |
| `AHRS_EKF_TYPE`, `EK3_ENABLE` | 3, 1 | EKF3. |
| `EK3_SRC1_POSXY` / `POSZ` / `YAW` | 6 / 6 / 6 | Position, height and heading from OptiTrack (ExternalNav). Using GPS or baro here caused the climb-away (E9). |
| `EK3_SRC1_VELXY` / `VELZ` | 0 / 0 | Velocity from the EKF. The ArduPilot OptiTrack guide uses 6. |
| `VISO_TYPE`, `VISO_DELAY_MS` | 1, 50 ms | Pose arrives over MAVLink. |
| `VISO_POS_M_NSE` / `VEL` / `YAW` | 0.3 / 0.1 / 0.199 | Measurement noise. |
| `GPS1_TYPE`, `COMPASS_USE` | 0, 0 | No GPS; compass not used indoors. |
| `TERRAIN_ENABLE`, `WP_RFND_USE` | 0, 0 | No terrain data, no rangefinder. |

Every session, after `optitrack start` in MAVProxy, set the origin with `setorigin 36.149989 -95.944164 0`. Without it, the drone does not show on the map and cannot fly GUIDED (E12).

### Telemetry link

| Parameter | Value | Purpose |
| --- | --- | --- |
| `SERIAL1_BAUD` / `SERIAL1_PROTOCOL` | 460 (460800) / 2 | TELEM1 MAVLink2. Must match the radios and MAVProxy. |
| `MAV1_*` stream rates | 0 | Frees radio bandwidth so pose arrives within 300 ms (E8). |

Set both SiK radios to 460800 baud with the same NetID, a high air speed and ECC off, using Mission Planner.

### Guided flight

| Parameter | Value | Purpose |
| --- | --- | --- |
| `WP_SPD` / `WP_SPD_UP` / `WP_SPD_DN` | 0.268 m/s each | Slow, precise moves over payloads. MAVProxy `setspeed` changes this per session. |

### Payload electromagnet

| Parameter | Value | Purpose |
| --- | --- | --- |
| `SERVO9_FUNCTION` | -1 | FMU PWM 1 used as GPIO. |
| `RELAY1_FUNCTION` / `RELAY1_PIN` | 1 / 50 | Relay 1 on GPIO 50. |
| `RELAY1_INVERTED` / `RELAY1_DEFAULT` | 0 / 0 | Relay on energizes the magnet; off at boot. |
| `RC5_OPTION` | 28 | Magnet on the CH5 switch. Scripts call relay 0. |

### Attitude tuning

| Parameter | Value | Purpose |
| --- | --- | --- |
| `ATC_RAT_RLL` / `PIT` P, I, D | 0.135, 0.135, 0.0036 | Roll and pitch rate gains. |
| `ATC_RAT_YAW` P, I | 0.18, 0.018 | Yaw rate gains. |
| `INS_HNTCH_ENABLE` | 0 | Harmonic notch off. |

## Design decisions and rationale

| Decision | Alternatives considered | Why this choice |
| --- | --- | --- |
| Pixhawk 6C with ArduCopter | Raspberry Pi or Arduino as flight computer | Proven stabilization, EKF3 with external-nav support, MAVLink tools; the team only had to write mission logic. |
| Quad X, 9 in props, AS2814 900KV, 4S | 5 in props with 2207 motors (now planned as a separate race build) | 5 to 6 kg thrust estimate at 1.5 kg all-up weight leaves margin for payload. eCalc estimate: 15 to 18 min hover. |
| Hobbywing XRotor Pro 40A on PWM | 4-in-1 AM32 ESC with bidirectional DShot | Parts on hand. PWM needs the `Pixhawk6C` firmware target and periodic throttle calibration (E7). |
| No CAN bus | DroneCAN ESCs and peripherals | Extra complexity with no benefit at this scale. |
| Planned: PDB-HEX for motor current, PM02 for the flight controller only | All current through the PM02 | PM02 leads are rated 30 A continuous; the Oct 13 overcurrent melted solder (E5). Not achieved in the final build. |
| Two-stage arm switch: SF enables, hold SH 1.5 s | Single arm switch or stick arming | Prevents accidental arming with props on. SF off disarms at once. |
| No Raspberry Pi on the aircraft: the OptiTrack bridge and mission scripts run on the ground PC (PC 2), and pose goes over SiK to TELEM1 | Onboard Raspberry Pi bridge with `mavlink-router` and systemd services | No onboard computer to power, mount or keep on Wi-Fi; the Pi’s IP address kept changing on the lab network. MAVProxy’s optitrack module already bridges Motive to MAVLink, and scripts can be edited and rerun on the ground PC between flights. The cost was radio bandwidth, solved with 460800 baud radios (E8). |
| GUIDED with `SET_POSITION_TARGET_LOCAL_NED` | Waypoint missions from GPS-style lat/lon | Local metres from the origin are exact. Converting to lat/lon risked not landing over the targets. |
| Convergence check before each step | Fixed `time.sleep()` | Waits until the drone is within 8 cm and under 0.3 m/s for 3 readings. Repeatable pickups even when travel times vary. |
| Electromagnet on a relay from FMU GPIO 50, switched by RC5 or MAVLink | Servo gripper, permanent magnet with mechanical release | One output, controllable from both the transmitter and the script. Release is passive: power off. |
| Payload magnets hung on fishing line | Rigid payload, cups to raise payload | Holds on contact, then falls cleanly when the magnet switches off. |
| Straight line of 20 payloads, one pass, one drop at the target | Clusters or an X pattern with a drop per trip | Fewest transits to the moving platform. Rules allow several payloads per trip. Gave 19/20 center-ring hits. |
| Slow waypoint speed (0.27 m/s) | Default 10 m/s | Precision over speed in a small indoor volume; reduces overshoot at pickups. |
| Foul avoidance: slow down and hold | Repulsive field | The foul goes to the faster drone, so pushing away could add relative speed. |

### Playing field setup

The field was laid out so one flight collects every payload and ends at the target. The final layout is in `Software/mission-20.py`, and payload positions measured in Motive are in `Software/target_locations.ods`.

| Element | Setup | Why |
| --- | --- | --- |
| Origin | EKF origin set with `setorigin 36.149989 -95.944164 0` at the pool. All targets are local metres (north, east, down) from it. | Repeatable coordinates every session; GPS-style lat/lon was not precise enough to hit targets. |
| Axes | Motive is Y-up; the drone uses NED, z down. The scripts swap Motive’s axes (“Y for drone means Z for optitrack”). | The coordinate system differs in Motive, MAVProxy and the scripts. This was one of the hardest parts to get right. |
| Payload line | 20 payloads in one straight line, 0.5 m apart, from 4.5 m south to 5.0 m north of the origin. | The drone sweeps the line once with the magnet on, collecting each payload without a trip to the target in between. |
| Pickup heights | Each payload’s height measured in Motive (2.56 to 2.71 m below the origin). The script descends 3.5 cm past each one to make contact. | Heights vary along the line, so one fixed height would miss some payloads. |
| Payloads | Magnets hung on fishing line, raised on cups so the drone’s electromagnet can reach. | Holds on contact, then falls cleanly when the magnet switches off. |
| Target | At the end of the line, 6.25 m north of the origin. The drone climbs 0.3 m above cruise, moves over it, then descends to 2.35 m below the origin to drop. | Ending the line at the target makes the final transit short; one drop for all payloads. |
| Start and cruise | Take off at the origin and move to the start of the line. Cruise level is 1.8 m below the origin. | Clear of the payloads and cups while moving between points. |
| Field marks | Target positions marked on the floor. | Payloads go back to the same measured positions after each run. |

## Personal contributions

The team split the work by subsystem: Nadia led autonomy and integration, Nick did the airframe, Andrew did mounts and wiring schematics, Ethan did flight controller setup and documentation, and Sam helped with mission software. The table is built from git authorship and the names credited in the build log. Commit counts measure uploads, not effort: web uploads make one commit per file.

| Member | Commits | Main contributions |
| --- | --- | --- |
| Nadia Pavlov (team lead) | 78 | Autonomy: MAVProxy and OptiTrack bring-up, `mission-revise.py`, `mission-10.py`, `mission-20.py`, straight-line payload strategy, Dec 15 parameter set. Electromagnet control path and relay parameters; working Dec 7. Build log Nov to Dec. Tester legs, stand-offs, penguin face and feet, fish payload, prop-orientation chart. |
| Nick Boeck | 70 | Airframe in FreeCAD: octagon plates, prop arms (V3 to V4), top shell, legs, electromagnet holder, dropping mechanism. Component dimensions and marker properties. ESC calibration fix (E7). Mechanical motor repair (Dec 12). Raspberry Pi Wi-Fi. |
| Andrew Bryson | 33 | OptiTrack marker holder (M4). PDB, PWM breakout, ESC and radio mounts; M3 heat-set inserts; baseboard spacing for the LiPo. KiCad wiring diagram v2 to v4 with status sheet, the base for the formal Rev A to G drawing. Pool supply run (Sep 6). |
| Ethan | 17 | Flight controller and radio setup, Oct 12 to 13 (see below). Revised Andrew’s KiCad wiring diagram into formal drawing Rev A to G; verification checklist. Manuals and reference documents. |
| Sam | 3 | OptiTrack troubleshooting guide, mission concept, first `mission.py`, `wait_until_reached()` and `monitor_pos.py`. Telemetry baud upgrade with Nadia (Dec 11). |

### Ethan: Contributions

| Date | Contribution or choice |
| --- | --- |
| Sep 3 | Added the Pixhawk standards: Autopilot Bus (DS-010), Payload Bus (DS-014), v6C (DS-018). |
| Sep 3 | Design review against the rules page. Choices adopted: no CAN bus (PWM ESC wiring is enough); several payloads per trip after confirming the rule allows it; target the center ring; slow-down-and-hold foul avoidance, because the foul goes to the faster drone. Analysis drafted with Claude; Ethan supplied the rules and confirmed the multi-payload rule. |
| Sep 6 | Pool trip with Andrew; got the flight controller working; collected LiPos, Pi and camera. |
| Oct 7-8 | Added the XRotor Pro and XRotor 4-in-1 ESC manuals, the OSHA electrical safety manual, and the QGroundControl guide. |
| Oct 12 | Read the Mission Planner title bar (`Pixhawk6C-bdshot`) and reflashed `Pixhawk6C`; set `BRD_SAFETY_DEFLT 0`; fixed motor 1 at the breakout; SD card; PM02 battery monitor. Fixes E2, E3, E4. |
| Oct 13 | Radio setup: Q X7 Mode 2, X8R D16 SBUS, no-pulse failsafe. Two-stage arm switch built from logical switches L1 and L2. |
| Oct 13 | Overcurrent root cause (PM02 leads rated 30 A cont.). Chose the Matek PDB-HEX (140 A) for motor current; set `MOT_BAT_CURR_MAX 55` and `FS_CRASH_CHECK 1`. E5 remains open because the PM02 stayed in series. |
| Oct 13 | Propulsion and frame review: kept 9 in props, needs a 500 mm-class frame, 15 to 18 min hover estimate. OptiTrack pose-bridge plan. |
| Nov 3 | Wrote the 8-section motor spin-up troubleshooting procedure with Mission Planner and QGC paths. |
| Nov 3 | Recorded the current wiring, key parameter table, arming logic and to-do list. |
| Nov 10-13 | Analyzed the DataFlash logs and video of the flip on takeoff. Hypothesis: RC throttle channel mapping (`RCMAP_THROTTLE`), with props and motor direction ruled out. The hypothesis was wrong. The cause was motor order, spin direction and props (E6); fixing those gave the first good flight on Nov 16. `RCMAP_THROTTLE` stayed at 1 in the final file. |
| Dec 7 | Assisted Nadia with basic troubleshooting of the electromagnet. Nadia planned the control path (relay on FMU GPIO, `RELAY1_*` parameters) and set the parameters; the magnet worked on Dec 7. Same day, diagnosed VisOdom not healthy as missing `VISION_POSITION_ESTIMATE` (E8). |
| Dec 14 | Revised Andrew’s KiCad wiring diagram (v2 to v4) into formal drawing 3863-01-0001, Rev A to G, 3 sheets. The revision flagged three issues: PM02 in series in the battery path; PM02 on POWER2 while `BATT_VOLT_PIN 8` and `BATT_CURR_PIN 4` read POWER1; and diode D3 polarity. None is recorded as resolved. The build log does not mention them, and the final `mav.parm` still reads POWER1. The series connection was confirmed on Dec 17. |
| Dec 14 | 19-point aircraft verification checklist (power, motors, payload, radios, records). |
| Dec 14 | Added the Q X7 manuals (EN) and updated the README (team name and colors). |
| Dec 17 | Documentation compendium and this engineering log. |
