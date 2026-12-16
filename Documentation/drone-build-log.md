cd # Quad Build Log

Pixhawk 6C running ArduCopter 4.7.1, configured in Mission Planner. Four Hobbywing XRotor Pro 40A ESCs driving T-Motor AS2814 900KV long-shaft motors with Yunatech 9" props on a 4S 5200 mAh LiPo. Power distribution through a Matek PDB-HEX, with a Holybro PM02 supplying the flight controller. FrSky X8R receiver and Taranis Q X7 transmitter. No GPS; OptiTrack is planned for positioning. All-up weight is 1.5 kg.

Related: `motor-spin-troubleshooting.md`

## Timeline

# August 31: mostly researh
- Nick set up Raspberry Pi wifi
- Andrew made marker holder in FreeCAD
- Ethan researched setting up PixHawk and motors
- Nadia research setting up accelerometer/gyroscope with Raspberry Pi, working with PixHawk

### September 6: starting to build
- Nick measured all components to start modelling
- Nadia modelled base plate
- Ethan and Andrew went to pool for supplies to get the flight controller working, the flight controller did end up working and we got extra supplies such as Li-po's, extra raspberry pi, and raspberry pi camera
- We have an issue with the PDB connectors needing to be directly soldered which is not gonna work, so we may need a new PDB that has connectors we can find, the pool does have another PDB and connectors are there so that could be a substitute if not we need to hard solder or buy a new PDB and connectors. 

### Oct 12: ESC calibration and no-signal tone
- ESC calibration through Mission Planner produced a slow repeating tone (about 1 Hz) from the ESCs, indicating no valid throttle signal.
- Firmware target was `Pixhawk6C-bdshot`, which is for bidirectional DShot ESCs. Reflashed to `Pixhawk6C`.
- No GPS module means no hardware safety switch. Set `BRD_SAFETY_DEFLT = 0`.
- Servo Output then showed Motor1 to Motor4 at 1000 µs, confirming the configuration.
- Motor Test drove motors 2 to 4; motor 1 still gave the no-signal tone. Isolated by swapping connectors at the breakout board and resolved.
- Cleared "PreArm: Logging failed" by installing a FAT32 microSD card.
- Configured the battery monitor for the PM02, which had been reading 0 V.

### Oct 13: Radio setup and arm switch
- Q X7 set to Mode 2. Gimbal centering spring and friction strap moved to match.
- X8R bound in D16 with Ch1-8 telemetry on. SBUS to 6C RC IN. Receiver failsafe set to No pulses.
- Kept minimum stick as zero throttle. A spring-centered throttle in Alt Hold is planned instead.
- Two-stage arm switch: SF enables, holding SH for 1.5 s arms, SF off disarms immediately.

### Oct 13: OptiTrack plan
- Motive streams pose over NatNet to a bridge script, which sends `VISION_POSITION_ESTIMATE` to the 6C.
- Bridge to run on a companion computer connected to TELEM2 rather than over a telemetry radio.
- No OptiTrack camera on the vehicle. Targets will carry markers and be tracked within the capture volume.

### Oct 13: Overcurrent event during testing
- The vehicle flipped and broke a prop. The PDB connector fed through the PM02 overheated and the solder melted.
- The PM02's XT60 and 12 AWG leads are rated 30 A continuous and 60 A burst. Inverted, the motors drove into stalled props and exceeded that rating.
- Mitigations: `MOT_BAT_CURR_MAX = 55` until the power path is upgraded, `FS_CRASH_CHECK = 1`, and disarm with SF immediately on any flip.
- Selected the Matek PDB-HEX (140 A continuous) to carry motor current, leaving the PM02 to power the flight controller only.

### Oct 13: Propulsion, frame and endurance review
- Estimates at 1.5 kg on 9" props: 5 to 6 kg total thrust, 1.0 to 1.5 kg payload, 50 to 60 km/h top speed, 15 to 18 min hover on 5200 mAh.
- Staying with 9" 2-blade props at 4.3 to 4.5" pitch. APC 9x4.5MR is a better-balanced option.
- A 330 mm frame cannot clear 9" props. S500-class (500 mm) or Holybro X500 V2 frames fit.
- A 4S2P Li-ion pack would give the largest flight time increase.
- A separate race build is planned: 5" stretched-X frame, 2207 motors, 4-in-1 ESC.

### Week of Oct 26: Power path upgrade
- Installed the Matek PDB-HEX to carry motor current, replacing the PM02-fed PDB connector damaged on Oct 13.

### Nov 2: First flight after tuning
- The vehicle took off after tuning.
- Not all motors spun up together, which led to the Nov 3 troubleshooting.
- Compiled all parameter and radio changes into a reference document, each marked Set, Recommended, or Planned.

### Nov 3: Motor spin-up troubleshooting
- Damage from the overcurrent event ruled out. All damaged components replaced with spares.
- Confirmed the hardware safety switch is disabled (`BRD_SAFETY_DEFLT = 0`, then reboot).
- Wrote `motor-spin-troubleshooting.md`.

### Nov 16: Drone finally flew!
- Put motors in correct configurationg (starting with top right, A B C D clockwise)
- Set motors to correct CW or CCW, correct props as well

### Dec 4: Electromagnet Mostly Working
- Have not updated log in a while, but drone flies well
- Electromagnet hardware works
- EM software has been configured, but not working. I think the issue is the controls have been altered from the side of the controller; will have to check with Ethan when he is back.
- Starting autonomy research

### Dec 7: ELECTROMAGNET WORKS!!!
- set SERVO9_FUNCTION to GPIO (-1)
- set RC5_OPTION to Relay1 On/Off (28)
- set RELAY1_FUNCTION to 1
- set RELAY1_PIN to 50
- now we just have autonomy left, and finish rebuilding the nice model

### Dec 10: Baby Steps in autonomy
- We have motive sending the data to my computer and it reading it no problem
- We can mostly get the motive data through MAVProxy as well
- We got major error when we tried to remove prearm check fails (specifically VisOdom not healthy)
- Once we messed up prearm check stuff, the motive data stopped going through
- TO DO; get motive data working again!

### Dec 11: Autonomy with Sam
- Changed baud rate of radios from 57600 to 115200
- Switched to new speedier radios
- Changed baud rate to 460800
- Plus a lot of other stuff, see Sam's log in same folder

### Dec 12: Continuing our dreams of autonomy
- Had drone motor problems, but Nick fixed them mechanically
- Set up a simple guided mission where it should've just gone up 2 meters, but it went up uncontrollabely until we switched to manual and rescued it. Error message was: ```AP: Terrain: clamping offset -239 to -30``` 
- We did not tighten the props again, so when we tried to fly it manually it crashed.
- Apparently the drone thought its origin altitude is 239m.

### Dec 14: It is now a penguin!
- Had to replace ESC for motor B
- Added penguin face
- WE HAVE HOVERED AUTONOMOUSLY
- Drone can fly autonomously to locations based on optitrack
- To pick up fish: put on cups so magnet can reach, two fish, then scary magnet, repeat
- Figured out ESC calibration issue
- Targets are marked on field
- Learned that it is dangerous to change from guided to stabilize/althold if throttle is at 0 (drone falls straight down)
- To do:
    - Code final mission with all targets (should be easier now that we understand coordinate system)
    - Test magnet lifting while flying

### Dec 15: We have autonomy!
- We collected 500 points - picked up 5 payloads and dropped them in the system
- Use mission-revise.py to run the competition mission
- Switched lifting mechanism to magnet hanging on fishing line - strong enough to hold on, but heavy enough to fall when EM is turned off
- Trickiest parts are recalibrating the ESCs periodically, and understanding the coordinate system, which is different in every software (Motive, MAVProxy, etc.)

### Dec 16: We got 1900 points!
- 4 official runs:
    - Run one got 8 out of 10 in center ring
    - Run two got 17 out of 20 in center ring
    - Run three got 19 out of 20 in center ring (best round)
    - Run four got 19 out of 20 in second ring
- Final strategy was magnets hanging from string, lining them up in straight line and ending at the target

## Current configuration

### Wiring
- Breakout board PWM IN to 6C I/O PWM OUT, not FMU. ESCs 1 to 4 on outputs 1 to 4, white on signal and black on ground.
- X8R SBUS to 6C RC IN. PM02 on POWER1 for flight controller power.
- Battery to PDB-HEX. ESCs powered from the PDB-HEX pads.

### Key parameters
| Parameter | Value | Purpose |
|---|---|---|
| `MOT_PWM_TYPE` | 0 | Normal PWM |
| `MOT_PWM_MIN` / `MAX` | 1000 / 2000 | ESC throttle range |
| `BRD_SAFETY_DEFLT` | 0 | No hardware safety switch |
| `SERVO1-4_FUNCTION` | 33-36 | Motor1 to Motor4 |
| `RC7_OPTION` | 153 | Arm/disarm on CH7 |
| `BATT_MONITOR` | 4 | Analog voltage and current |
| `BATT_VOLT_MULT` / `BATT_AMP_PERVLT` | 18.18 / 36.36 | PM02 scaling |
| `MOT_BAT_CURR_MAX` | 55 | Current limit, pending confirmation |

### Arming
- SF on, then hold SH for 1.5 s with throttle at minimum. SF off disarms immediately.
- L1: Sticky, V1 L2, V2 SF↑, AND SF↓. L2: AND, SH↓ and SF↓, delay 1.5 s. CH7 mix source L1.

## To do
- [x] Upgrade power path (PDB-HEX installed week of Oct 26)
- [ ] Resolve non-uniform motor spin-up (`motor-spin-troubleshooting.md`)
- [ ] Match battery monitor scaling to the board doing current sensing (PM02: 36.36, PDB-HEX: 80)
- [ ] Confirm the arm switch latch after the motor fix
- [ ] Battery failsafes: `BATT_LOW_MAH = 1300`, `BATT_CRT_MAH = 780`, action Land
- [ ] Radio failsafe in Mission Planner set to Land
- [ ] Accelerometer calibration; set `MOT_SPIN_ARM` and `MOT_SPIN_MIN`
- [ ] Range check at about 30 m
- [ ] OptiTrack bridge, then Loiter
- [ ] Verify motor order, rotation direction and prop orientation before the next flight
