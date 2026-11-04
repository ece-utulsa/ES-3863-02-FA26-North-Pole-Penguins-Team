# Troubleshooting: Non-Uniform Motor Spin-Up

Not all four motors spin up concurrently. Observed on the bench and in flight on Nov 2. Components damaged in the PM02 overcurrent event have been replaced with spares, and the Matek PDB-HEX (installed week of Oct 26) now carries motor current.

Procedures are listed for Mission Planner (MP) and QGroundControl (QGC). In QGC, configuration pages are under Vehicle Setup and diagnostics under Analyze Tools. Sections are ordered from least to most complex and should be worked in sequence. Section 4 requires confirmation with Ethan before proceeding.

## Preconditions
- Propellers removed for all bench procedures.
- Battery connected only during active testing; vehicle disarmed (SF up) otherwise.

## 1. Classify the behavior
- Motor Test drives one output at a time per motor command. This is expected.
  - MP: Setup > Optional Hardware > Motor Test. Test all motors drives all four outputs simultaneously.
  - QGC: Vehicle Setup > Motors. Enable the propellers-removed interlock, then use the individual or all-motor sliders.
- Armed at minimum throttle, all four outputs run at `MOT_SPIN_ARM`. A motor that does not start indicates an output, calibration, or wiring fault; continue to section 2.
- Armed above minimum throttle with props off, non-uniform motor speeds are expected. Without propeller load or attitude response, the rate controller integrator winds up and saturates individual outputs.

## 2. Verify flight controller output
- `SERVO1_FUNCTION` to `SERVO4_FUNCTION` = 33 to 36 (Motor1 to Motor4). Outputs read approximately 1000 µs disarmed with battery connected.
  - MP: Setup > Mandatory Hardware > Servo Output.
  - QGC: Analyze Tools > MAVLink Inspector > `SERVO_OUTPUT_RAW`, fields `servo1_raw` to `servo4_raw`.
- If outputs read 0 µs, check:
  - `BRD_SAFETY_DEFLT = 0`. Hardware safety switch disabled; no GPS module installed.
  - `MOT_SAFE_DISARM = 0`. PWM output active while disarmed.
  - `ESC_CALIBRATION = 0`. No calibration pending.
  - `FRAME_CLASS = 1`, `FRAME_TYPE = 1`. Quad X.
  - MP: Config > Full Parameter List; Setup > Mandatory Hardware > Frame Type.
  - QGC: Vehicle Setup > Parameters; Vehicle Setup > Frame.
- Reboot after parameter changes.
  - MP: Data > Actions > Preflight Reboot.
  - QGC: Vehicle Setup > Parameters > Tools > Reboot Vehicle.

## 3. Verify ESC calibration and idle thresholds
- If one ESC does not start at idle, raise `MOT_SPIN_ARM` from 0.10 to 0.12 to 0.15.
- Keep `MOT_SPIN_MIN` above `MOT_SPIN_ARM`.
- Recalibrate all ESCs together so each learns the same throttle range. Required after the PDB-HEX installation and after any ESC replacement.
  - MP: Setup > Mandatory Hardware > ESC Calibration > Calibrate ESCs.
  - QGC: set `ESC_CALIBRATION = 3` in Parameters.
  - Both: disconnect USB and battery, connect battery only, wait for the ESC calibration tones to finish, then disconnect. `ESC_CALIBRATION` returns to 0 automatically.

## 4. Verify firmware target
Confirm with Ethan before proceeding.
- Firmware target must be `Pixhawk6C`, not `Pixhawk6C-bdshot`. The bdshot target is for bidirectional DShot ESCs and does not drive the XRotor Pro PWM ESCs.
  - MP: shown in the title bar. Reflash via Setup > Install Firmware.
  - QGC: shown in Vehicle Setup > Summary. Reflash via Vehicle Setup > Firmware: connect USB after opening the page, select ArduPilot, then select the `Pixhawk6C` target under advanced settings.
- After reflashing, repeat sections 2 and 3.

## 5. Isolate the faulty channel
- Swap the signal connectors of a non-responsive ESC and a known-good ESC at the breakout board.
  - Fault follows the ESC: ESC or signal lead. Calibrate the ESC alone through X8R CH3; replace it if the fault persists.
  - Fault stays on the output: breakout pin or flight controller output. Move the ESC to a spare output and reassign the corresponding `SERVOx_FUNCTION`.

## 6. Verify the motor
- Rotate by hand and check for roughness, cogging, or bearing noise.
- Measure phase-to-phase resistance; all three pairs should match.
- Check for a phase-to-case short.
- Check the shaft for runout.

## 7. Verify wiring
- Breakout board PWM IN connected to the 6C I/O PWM OUT port (MAIN outputs), not FMU PWM OUT.
- ESC signal leads on outputs 1 to 4, signal (white) on S and ground (black) on −, fully seated.
- Continuity between each ESC signal ground and flight controller ground. The XRotor Pro is optically isolated and needs this ground reference.
- ESC power leads secure at the PDB-HEX pads, with no cold or bridged solder joints.
- Motor phase connectors fully seated on all three phases.

## 8. Analyze the flight log
- Download the DataFlash log.
  - MP: Data > DataFlash Logs > Download DataFlash Log Via Mavlink.
  - QGC: Analyze Tools > Log Download.
- Plot `RCOU.C1` to `RCOU.C4` against observed motor behavior.
  - Commands consistent but one motor lagging: ESC desynchronization. Recalibrate (section 3) and check motor timing.
  - Commands divergent: tuning or motor ordering issue, not hardware.
- QGC does not plot DataFlash logs. Open the `.bin` file in MP or UAV Log Viewer.

## Closeout verification
- Motor Test each output at 5% throttle. Confirm position (A = front right on Quad X) and rotation direction.
- Run all four outputs together.
- Confirm RC input mapping.
  - MP: Setup > Mandatory Hardware > Radio Calibration.
  - QGC: Vehicle Setup > Radio.
- Arm with SF and SH; confirm all four motors idle uniformly.

## Reference
- XRotor Pro slow repeating tone (about 1 Hz): no valid throttle signal.
- Disarm after 10 s at minimum throttle is expected (`DISARM_DELAY`).
