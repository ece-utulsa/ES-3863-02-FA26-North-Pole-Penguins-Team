# Quad Build Notes

**Setup:** Pixhawk 6C, 4x Hobbywing XRotor Pro 40A, 4x T-Motor, 4S LiPo, FrSky X8R + Taranis Q X7. ArduCopter 4.7.1, Mission Planner. No GPS yet.

## Status

- ESCs calibrated, all four motors spin in Motor Test.
- X8R bound to the QX7, SBUS into the 6C RC IN.
- Radio set to Mode 2 (throttle left).
- Two-stage arm switch set up on the QX7.

## Wiring

- Breakout board PWM IN goes to the 6C **I/O PWM OUT** port (not FMU).
- ESCs 1 to 4 go on breakout outputs 1 to 4. White = signal, black = ground. The ESCs are opto, so the ground pin must be connected.
- X8R SBUS port goes to 6C RC IN.

## Key parameters

| Parameter | Value | Why |
|---|---|---|
| `MOT_PWM_TYPE` | 0 | Normal PWM (ESCs don't support DShot) |
| `MOT_PWM_MIN` / `MAX` | 1000 / 2000 | ESC range |
| `BRD_SAFETY_DEFLT` | 0 | No GPS means no safety button |
| `SERVO1-4_FUNCTION` | 33-36 | Motor1 to Motor4 |
| `RC7_OPTION` | 153 | Arm switch on CH7 |
| `BATT_MONITOR` | 4 | Analog power module (reboot after setting) |
| `BATT_VOLT_MULT` / `BATT_AMP_PERVLT` | 18.18 / 36.36 | PM02 scaling; adjust voltage against a multimeter |

## Problems we hit

- **Wrong firmware.** It came with `Pixhawk6C-bdshot`. Reflashed to plain `Pixhawk6C` (Setup > Install Firmware).
- **Slow ESC beep (about 1/s) = no signal.** Causes for us: the wrong firmware, the safety switch, and a bad channel.
- **Motor 1 dead, others fine.** Found by swapping the ESC 1 and ESC 2 plugs on the breakout to see whether the fault followed the ESC or stayed on the output. Fixed. If an output ever dies, move the ESC to a spare output and reassign `SERVOx_FUNCTION`.
- **"PreArm: Logging failed."** Needs a FAT32 microSD card (32 GB or smaller) in the 6C.
- **Battery reads 0 V.** Set up the battery monitor and reboot.
- **Disarms after 10 s on the bench.** Normal. ArduPilot auto-disarms at idle throttle.

## Procedures

**ESC calibration** (props off): Setup > Mandatory Hardware > ESC Calibration > Calibrate ESCs. Unplug USB and battery, then plug in the battery only. Wait for the beeps to finish, then unplug. Redo after any firmware or `MOT_PWM_TYPE` change.

**Binding:** On the QX7, set Internal RF to D16. Hold the X8R's F/S button and power on (solid red + green = bind mode). Press [Bnd] on the radio and pick Ch1-8 Telem ON. Power cycle; solid green = connected. If it won't bind, the radio and receiver firmware versions don't match.

**Radio calibration:** Center all trims first. Don't use radio trims to fix drift.

## Arming

- **SF on**, then **hold SH 1.5 s** to arm. Throttle must be all the way down.
- **SF off** disarms instantly.

QX7 setup:

| | Function | V1 | V2 | AND switch | Delay |
|---|---|---|---|---|---|
| L1 | Sticky | L2 | SF↑ | SF↓ | 0 |
| L2 | AND | SH↓ | SF↓ | --- | 1.5 |

CH7 mix: one line, source L1, weight 100, trim off, no switch.

## To do

- [ ] Confirm the arm switch holds
- [ ] Check battery voltage against a multimeter
- [ ] Flight modes on a 3-position switch (CH5)
- [ ] Accel and compass calibration
- [ ] Radio failsafe: QX7 set to No pulses, ArduPilot action Land
- [ ] Range check (about 30 m)
- [ ] Add GPS, then Loiter and RTL
- [ ] Check motor directions and props before first flight
