# North Pole Penguins Drone: Engineering Log

## Current state

The project finished on Dec 16, 2026 with 1900 points across 4 official runs. The aircraft flies fully autonomously in GUIDED mode on OptiTrack pose, picks up payloads with a 12 V electromagnet, and drops them on the moving target.

The flown configuration is a 1.5 kg Quad X:

- **Flight controller:** Pixhawk 6C, ArduCopter 4.7.1
- **Propulsion:** 4 Hobbywing XRotor Pro 40A ESCs, T-Motor AS2814 900KV motors, 9 in props, 4S 5200 mAh battery
- **Ground link:** MAVProxy on a ground PC (PC 2) runs the OptiTrack bridge and sends pose to the drone over a SiK radio at 460800 baud.
- **Mission:** `Software/mission-20.py` sweeps a straight line of 20 payloads, then drops them all at the target.

**Open faults:** the PM02 is in series between the battery and the PDB, so it carries all motor current. Do not fly until rewired (E5). The battery monitor reads the empty POWER1 port while the PM02 is on POWER2, so voltage, current and battery failsafes are not working (E4).

Sources: team repo `Documentation/drone-build-log.md`, `AutonomyLog.md`, `Software/`, `mav.parm`, git history to commit “last log entry of this project!” (Dec 16), and the course folder wiring drawings.

## Engineering log

Every dated event from the build log, commit history and team notes, newest first. Names in parentheses are the team members the source credits.

| Date | Area | Type | Entry | Why / result |
| --- | --- | --- | --- | --- |
| Dec 17 | Power | Error | Confirmed PM02 in series: battery to PM02 to PDB-HEX. The Oct 13 plan was not carried out. | The PM02 carries all motor current. See E5. |
| Dec 17 | Power | Error | Confirmed PM02 on POWER2 with POWER1 unpopulated. BATT\_VOLT\_PIN 8 and BATT\_CURR\_PIN 4 read POWER1. | No valid battery voltage or current reading. E4 reopened. |
| Dec 16 | Mission | Test | 4 official runs: 8/10 center ring; 17/20 center; 19/20 center (best); 19/20 second ring. 1900 points total. | Final strategy: magnets hung on string, payloads in one straight line ending at the target. |
| Dec 16 | Software | Change | `mission-10.py` and `mission-20.py`: magnet on for the whole sweep, descend to each payload at 0.5 m spacing, one drop at the target (0, 6.25 m). | One pass collects every payload; one drop cuts transit time and moving-target risk. |
| Dec 16 | Software | Change | Straight-line payload method added to `mission-revise.py`. | Replaced the cluster and X layouts. |
| Dec 15 | Mission | Test | First autonomous scoring run: 5 payloads collected and dropped, 500 points. | Full pickup-to-drop loop proven. |
| Dec 15 | Payload | Decision | Magnet payload hung on fishing line. | Holds under the energized magnet, heavy enough to fall when it switches off. |
| Dec 15 | Parameters | Change | EKF to ExternalNav, terrain off, TELEM1 460800, waypoint speed 0.27 m/s, RTL 3.05 m, RC10 = Land, FLTMODE6 = Guided, relay not inverted. | Set up for autonomous flight. Details in Parameter change history. |
| Dec 15 | Software | Change | `wait_until_reached()` added: 8 cm tolerance, under 0.3 m/s, 3 stable readings, 20 s timeout. `monitor_pos.py` prints LOCAL\_POSITION\_NED at 5 Hz. (Sam) | Replaced fixed sleeps with a convergence check. |
| Dec 14 | Propulsion | Fix | ESC throttle calibration redone; all four motors start together. (Nick) | See Error and fix register E7. |
| Dec 14 | Propulsion | Fix | ESC for motor B replaced. | Faulty unit. |
| Dec 14 | Mission | Test | First autonomous hover; flies to OptiTrack positions. Targets marked on the field. | Coordinate system understood. |
| Dec 14 | Flight | Error | Mode change GUIDED to Stabilize / AltHold with throttle at zero: drone fell straight down. | Stick throttle sets thrust in manual modes. Rule: raise throttle to hover before switching. |
| Dec 14 | Payload | Change | Cups added under payloads so the magnet can reach them. | Gap between magnet and payload too large. |
| Dec 14 | Software | Fix | `mission.py`: relay index 1 to 0; toggle replaced by `magnet_on()` / `magnet_off()`; RTL replaced by LAND. | Relay numbers start at 0; RTL needs a home the setup did not give. |
| Dec 14 | Ops | Change | `setorigin` altitude 1 to 0 m; MAVProxy baud 460800; manual GUIDED flight from MAVProxy (`arm throttle`, `takeoff`, `position X Y Z`, `setspeed`). | Test moves without a script. |
| Dec 14 | Docs | Change | Wiring diagram Rev A to G, 19-point verification checklist, Q X7 manuals. (Ethan, revising Andrew’s KiCad v2 to v4) | Formal record of as-built wiring. |
| Dec 12 | Flight | Error | GUIDED climb to 2 m kept climbing; manual recovery. Message: `Terrain: clamping offset -239 to -30`. | See E9. |
| Dec 12 | Flight | Error | Crash in manual flight. | Props not re-tightened after the motor repair. |
| Dec 12 | Propulsion | Fix | Motor problem fixed mechanically. (Nick) | Restored flight. |
| Dec 12 | Electrical | Change | Electrical folder cleanup; wiring diagram Rev 3 and Rev 4 in KiCad and PDF. (Andrew) | Single wiring source. |
| Dec 11 | Telemetry | Change | Faster radios fitted; baud 57600 to 115200 to 460800. Untested `mission.py` and troubleshooting guides added. (Sam) | VisOdom needs pose under 300 ms; the old link saturated. |
| Dec 10 | Autonomy | Test | Motive data reaches PC 2 and MAVProxy. | First pose stream. |
| Dec 10 | Autonomy | Error | Disabling the VisOdom prearm check stopped Motive data reaching the flight controller. | See E8. |
| Dec 9 | Payload | Change | Fish-shaped payload designed (DXF and STL). | Team theme; flat base. |
| Dec 7 | Payload | Fix | Electromagnet works from RC5: `SERVO9_FUNCTION -1`, `RC5_OPTION 28`, `RELAY1_FUNCTION 1`, `RELAY1_PIN 50`. | FMU PWM 1 as GPIO drives the relay. |
| Dec 7 | Autonomy | Error | Pre-arm fails with VisOdom not healthy: the flight controller is not receiving VISION\_POSITION\_ESTIMATE. | See E8. |
| Dec 4 | Payload | Test | Magnet hardware works; software control not yet. Legs shortened so the magnet reaches. Relay wiring sketch drawn. | Autonomy research starts. |
| Nov 30 | Frame | Change | Full printed body uploaded: octagon plates, prop arms, top shell, electromagnet holder. (Nick) | Final airframe. |
| Nov 18 | Frame | Change | M3 heat-set inserts in PDB and PWM-DB mounts. | Repeated disassembly without stripping PETG. |
| Nov 16 | Propulsion | Fix | First good flight: motors ordered A to D clockwise from front-right; CW / CCW props corrected. | See E6. |
| Nov 10-13 | Flight | Test | DataFlash log and video analysis of the flip on takeoff. Hypothesis: RC throttle channel mapping. (Ethan) | Hypothesis wrong. The cause was motor order, spin direction and props (E6), fixed Nov 16. |
| Nov 9 to 12 | Frame | Change | Base spacing raised for the LiPo; radio holder fixed per instructor; screw sizes updated; legs strengthened. | Fit and durability. |
| Nov 3 | Frame | Change | Tester legs printed. | Protect the LiPo during test landings. |
| Nov 3 | Propulsion | Test | Spin-up troubleshooting: damage ruled out, spares fitted, safety switch confirmed off; guide written. | See E6, E7. |
| Nov 2 | Flight | Error | First flight after tuning lifted off; motors did not spin up together. | See E6, E7. |
| Oct 26 week | Power | Change | Matek PDB-HEX installed as the distribution board. PM02 stayed in series. | Replaced the damaged PM02-fed PDB connector. |
| Oct 13 | Power | Error | Flip broke a prop; PDB connector fed through the PM02 overheated and the solder melted. | See E5. |
| Oct 13 | Power | Decision | Plan: PDB-HEX (140 A) carries motor current; PM02 powers the FC only; `MOT_BAT_CURR_MAX 55`; `FS_CRASH_CHECK 1`. | Not carried out in the final wiring. Intended to keep current inside the PM02 lead rating. |
| Oct 13 | Propulsion | Decision | Propulsion review: 5 to 6 kg thrust, 15 to 18 min hover estimated; stay on 9 in props; S500-class frame needed. | eCalc sizing. |
| Oct 13 | RC | Change | Q X7 Mode 2; X8R D16 SBUS; failsafe no pulses; two-stage arm switch (SF + hold SH 1.5 s). | Prevent accidental arming. |
| Oct 13 | Autonomy | Decision | OptiTrack plan: Motive to NatNet to `VISION_POSITION_ESTIMATE`; no camera on the vehicle. | Rules require OptiTrack. |
| Oct 12 | Propulsion | Fix | ESC no-signal tone fixed by reflashing `Pixhawk6C` (not `-bdshot`); `BRD_SAFETY_DEFLT 0`; motor 1 fixed by reseating at the breakout. | See E2, E3. |
| Oct 12 | FC | Fix | `PreArm: Logging failed` cleared with a FAT32 microSD; PM02 battery monitor configured (was 0 V). | See E4. |
| Sep 6 | Power | Error | Original PDB needed direct-soldered leads; alternative PDB sought. | See E1. |
| Sep 6 | FC | Test | Flight controller powered and working; spare LiPos, Pi and camera collected. (Ethan, Andrew) | Bench setup. |
| Aug 31 | Setup | Change | Pi Wi-Fi set up (Nick); marker holder modeled (Andrew); Pixhawk and motor research (Ethan); IMU research (Nadia). | Project start. |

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

## Parameter change history

The Dec 15 rows come from the `mav.parm` diff in commit “moving towards autonomous flight”. The earlier rows come from the build log. A “Default” in the From column means the log gives no earlier value. Final values are in `mav.parm`. Accelerometer and gyro calibrations were also redone on Dec 15 and are not listed.

| Date | Parameter | From | To | Reason |
| --- | --- | --- | --- | --- |
| Dec 15 | `EK3_SRC1_POSXY` | 3 (GPS) | 6 (ExternalNav) | Horizontal position from OptiTrack; there is no GPS. |
| Dec 15 | `EK3_SRC1_POSZ` | 1 (Baro) | 6 (ExternalNav) | Height from OptiTrack, not the barometer. Fixes E9. |
| Dec 15 | `TERRAIN_ENABLE` | 1 | 0 | Terrain data needs GPS; caused the -239 m offset (E9). |
| Dec 15 | `SERIAL1_BAUD` | 57 (57600) | 460 (460800) | Match the faster radios so pose arrives within 300 ms (E8). |
| Dec 15 | `MAV1_*` / `MAV2_*` stream rates | 2 to 10 Hz | 0 | Not stated in the log. Probably freed radio bandwidth for pose traffic. |
| Dec 15 | `WP_SPD`, `WP_SPD_UP`, `WP_SPD_DN` | 10, 2.5, 1.5 m/s | 0.268 m/s each | Slow, precise moves over payloads; safe indoors. |
| Dec 15 | `RTL_ALT_M` | 15 m | 3.048 m (10 ft) | Default height would hit the ceiling indoors. |
| Dec 15 | `RC10_OPTION` | 0 | 18 (Land) | Switch to Land from the transmitter. |
| Dec 15 | `FLTMODE6` | 9 (Land) | 4 (Guided) | Enter GUIDED from the mode switch for scripted flight. |
| Dec 15 | `RELAY1_INVERTED` | 1 | 0 | Not stated in the log. With 0, relay ON in the script energizes the magnet. |
| Dec 15 | `MOT_THST_HOVER` | 0.35 | 0.229 | Learned hover throttle after flights. |
| Dec 15 | `WP_RFND_USE` | 1 | 0 | No rangefinder fitted. |
| Dec 14 | `setorigin` altitude (MAVProxy) | 1 m | 0 m | Origin at field level for local NED heights. |
| Dec 7 | `SERVO9_FUNCTION` | Default | -1 (GPIO) | FMU PWM 1 used as GPIO for the relay. |
| Dec 7 | `RC5_OPTION` | Default | 28 (Relay1 on/off) | Magnet on the CH5 switch. |
| Dec 7 | `RELAY1_FUNCTION` / `RELAY1_PIN` | Default | 1 / 50 | Relay 1 on GPIO 50 (FMU PWM 1). |
| By Nov 16 (date not logged) | `SERVO2` to `SERVO5_FUNCTION` | 33 to 36 on outputs 1 to 4 | 34, 36, 33, 35 on outputs 2 to 5 | ESCs wired to breakout OUT 2 to 5; match Quad X motor order. |
| After Nov 3 (date not logged) | `MOT_SPIN_ARM` / `MOT_SPIN_MIN` | 0.10 / Default | 0.20 / 0.30 | Every ESC starts reliably at idle. |
| Oct 13 | `MOT_BAT_CURR_MAX` | Default | 55 A | Protect the PM02 after E5. Later raised to 100 A (date not logged) so the limit would not hold back motor and ESC output, for maximum performance. The PM02 is still in series, so 100 A is above its lead rating. The limit depends on a current reading that was never verified: the sense pins read the empty POWER1 port (E4), so neither 55 A nor 100 A may ever have acted. |
| Oct 13 | `FS_CRASH_CHECK` | Default | 1 | Auto-disarm on crash. |
| Oct 13 | `RC7_OPTION` | Default | 153 (Arm/Disarm) | Two-stage arm switch. |
| Oct 12 | Firmware target | `Pixhawk6C-bdshot` | `Pixhawk6C` | PWM ESCs (E2). |
| Oct 12 | `BRD_SAFETY_DEFLT` | 1 | 0 | No hardware safety switch. |
| Oct 12 | `BATT_MONITOR`, `BATT_VOLT_MULT`, `BATT_AMP_PERVLT` | Default | 4, 18.18, 36.36 | PM02 analog scaling (E4). |
| Oct 12 | `MOT_PWM_TYPE`, `MOT_PWM_MIN` / `MAX` | Default | 0, 1000 / 2000 µs | Standard PWM range for the XRotor Pro. |

## Design decisions and rationale

| Decision | Alternatives considered | Why this choice |
| --- | --- | --- |
| Pixhawk 6C with ArduCopter | Raspberry Pi or Arduino as flight computer | Proven stabilization, EKF3 with external-nav support, MAVLink tools; the team only had to write mission logic. |
| Quad X, 9 in props, AS2814 900KV, 4S | 5 in props with 2207 motors (now planned as a separate race build) | 5 to 6 kg thrust estimate at 1.5 kg all-up weight leaves margin for payload. eCalc estimate: 15 to 18 min hover. |
| Hobbywing XRotor Pro 40A on PWM | 4-in-1 AM32 ESC with bidirectional DShot | Parts on hand. PWM needs the `Pixhawk6C` firmware target and periodic throttle calibration (E7). |
| No CAN bus | DroneCAN ESCs and peripherals | Extra complexity with no benefit at this scale. |
| Planned: PDB-HEX for motor current, PM02 for the flight controller only | All current through the PM02 | PM02 leads are rated 30 A continuous; the Oct 13 overcurrent melted solder (E5). Not achieved in the final build. |
| Two-stage arm switch: SF enables, hold SH 1.5 s | Single arm switch or stick arming | Prevents accidental arming with props on. SF off disarms at once. |
| Pose from Motive to MAVProxy on PC 2, then over SiK to TELEM1 | Onboard Raspberry Pi bridge with `mavlink-router` and systemd services | No onboard computer to power or mount. The cost was radio bandwidth, solved with 460800 baud radios (E8). |
| GUIDED with `SET_POSITION_TARGET_LOCAL_NED` | Waypoint missions from GPS-style lat/lon | Local metres from the origin are exact. Converting to lat/lon risked not landing over the targets. |
| Convergence check before each step | Fixed `time.sleep()` | Waits until the drone is within 8 cm and under 0.3 m/s for 3 readings. Repeatable pickups even when travel times vary. |
| Electromagnet on a relay from FMU GPIO 50, switched by RC5 or MAVLink | Servo gripper, permanent magnet with mechanical release | One output, controllable from both the transmitter and the script. Release is passive: power off. |
| Payload magnets hung on fishing line | Rigid payload, cups to raise payload | Holds on contact, then falls cleanly when the magnet switches off. |
| Straight line of 20 payloads, one pass, one drop at the target | Clusters or an X pattern with a drop per trip | Fewest transits to the moving platform. Rules allow several payloads per trip. Gave 19/20 center-ring hits. |
| Slow waypoint speed (0.27 m/s) | Default 10 m/s | Precision over speed in a small indoor volume; reduces overshoot at pickups. |
| Foul avoidance: slow down and hold | Repulsive field | The foul goes to the faster drone, so pushing away could add relative speed. |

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
| Sep 3 | Design review against the rules page. Choices adopted: no CAN bus (PWM ESC wiring is enough); several payloads per trip after confirming the rule allows it; target the center ring; slow-down-and-hold foul avoidance, because the foul goes to the faster drone. |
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
