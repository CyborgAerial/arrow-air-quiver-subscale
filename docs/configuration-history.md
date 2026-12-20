# Configuration history

How the Quiver Subscale flight-controller configuration changed across flight logs 17–24
(12–20 December 2026). Every value below is read from the `PARM` records of the original
DataFlash logs, not from a parameter export and not from the aircraft's live settings.
All eight logs were recorded on a CubeOrange running ArduCopter 4.6.3 (`92b0cd78`), Quad X.

Related: [parameter exports](../src/params/README.md) ·
[flight-test manual, Revision 1.4](../src/flight-test/rev-1.4/) · [bill of materials](../bom/README.md)

## Flights

| Log | Date (2026) | Reported all-up weight | Modes flown | Airborne | Pack voltage at log start |
|---|---|---|---|---:|---:|
| 17 | 12 Dec | not recorded | Stabilize, AltHold, PosHold | 168 s | 23.43 V |
| 18 | 13 Dec | 6.78 lb | Stabilize, PosHold | 122 s | 25.44 V |
| 19 | 13 Dec | 6.78 lb | Stabilize | 76 s | 24.96 V |
| 20 | 19 Dec | 6.78 lb | Stabilize, PosHold | 121 s | 25.42 V |
| 21 | 20 Dec | 6.78 lb | Stabilize, PosHold | 113 s | 24.38 V |
| 22 | 20 Dec | 6.78 lb | Stabilize, PosHold | 125 s | 24.04 V |
| 23 | 20 Dec | 6.78 lb | PosHold | 33 s | 23.62 V |
| 24 | 20 Dec | 8.00 lb | Stabilize, PosHold | 132 s | 24.97 V |

Airborne time runs from the controller's not-landed event to its land-complete event.
All-up weights are the builder's reported figures; they are not measured in the logs.
Logs 18–23 used a Zeee 6S 9,000 mAh pack. Log 24 used a Tattu 10,000 mAh pack plus a 1.0 lb
test weight; its starting voltage is consistent with a 6S pack. Log 17 is not covered by the
flight-test manual; its weight and pack were not recorded.

## What changed, flight to flight

Each row lists every difference in the first-logged parameters between consecutive logs,
excluding learned values, calibration offsets and runtime counters.

| Step | Changes | Why, and what the next log showed |
|---|---|---|
| Log 17 → 18 | Flight mode 3 changed from AutoTune (15) to PosHold (16); `LOG_BITMASK` 176126 → 180223 | Switch slot reassigned; logging extended. |
| Log 18 → 19 | `INS_RAW_LOG_OPT` 0 → 10 | Raw gyro logging on all IMUs to locate the vibration peak (78–80 Hz on roll). Cost 13,431 dropped log messages. |
| Log 19 → 20 | none | Repeat baseline. Notch was still at 40 Hz, so it was not acting on the 78–80 Hz peak. |
| Log 20 → 21 | Notch moved onto the peak: `INS_HNTCH_FREQ` 40 → 80, `BW` 20 → 40, `REF` 0.35 → 0.14, `FM_RAT` 1 → 0.7, `OPTS` 0 → 1. Battery set up for the 9,000 mAh pack: `BATT_CAPACITY` 3300 → 9000, `LOW_MAH` / `CRT_MAH` 0 → 1800 / 900, `ARM` / `LOW` / `CRT_VOLT` 0 / 10.5 / 0 → 19 / 20 / 19, `FS_LOW_ACT` / `FS_CRT_ACT` 0 / 0 → 2 / 1, `BATT_VOLT_MULT` 12.2638 → 12.0293 | Primary IMU 1 roll attenuation rose to 37.7 dB. IMUs 0 and 2 stayed at about 23.7 dB: with `OPTS` = 1 only the primary IMU is notched. |
| Log 21 → 22 | `INS_HNTCH_OPTS` 1 → 9 (all IMUs), `INS_HNTCH_HMNCS` 3 → 7 (adds third harmonic), `INS_GYRO_FILTER` and `ATC_RAT_RLL_FLTD` 20 → 30 Hz, `ATC_RAT_YAW_P` / `I` 0.18 / 0.015 → 0.23 / 0.023 | All three IMUs now matched (24.3–25.3 dB), but roll D-term noise rose about 7× and a 3.10 Hz vertical oscillation appeared in PosHold. |
| Log 22 → 23 | `INS_GYRO_FILTER` and `ATC_RAT_RLL_FLTD` back to 20 Hz, `INS_HNTCH_FREQ` 80 → 75, `PSC_ACCZ_P` / `I` 0.50 / 1.00 → 0.25 / 0.50, `INS_RAW_LOG_OPT` 10 → 0 | Oscillation gone, roll D-term RMS 0.0035, no dropped log messages. Four things changed together, so the logs do not isolate one cause. No raw gyro data from here on. |
| Log 23 → 24 | none | Same configuration flown at the reported 8.00 lb. Hover thrust learned 0.144 → 0.191. Roll D-term RMS rose 4.2× but stayed below the Log 20 baseline. |

## Values that changed

| Parameter | Log 17 | Log 18 | Log 19 | Log 20 | Log 21 | Log 22 | Log 23 | Log 24 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `INS_HNTCH_FREQ` / `INS_HNTCH_BW` | 40 / 20 | 40 / 20 | 40 / 20 | 40 / 20 | 80 / 40 | 80 / 40 | 75 / 40 | 75 / 40 |
| `INS_HNTCH_REF` | 0.35 | 0.35 | 0.35 | 0.35 | 0.14 | 0.14 | 0.14 | 0.14 |
| `INS_HNTCH_FM_RAT` | 1 | 1 | 1 | 1 | 0.7 | 0.7 | 0.7 | 0.7 |
| `INS_HNTCH_HMNCS` | 3 | 3 | 3 | 3 | 3 | 7 | 7 | 7 |
| `INS_HNTCH_OPTS` | 0 | 0 | 0 | 0 | 1 | 9 | 9 | 9 |
| `INS_GYRO_FILTER` | 20 | 20 | 20 | 20 | 20 | 30 | 20 | 20 |
| `ATC_RAT_RLL_FLTD` / `ATC_RAT_PIT_FLTD` | 20 / 20 | 20 / 20 | 20 / 20 | 20 / 20 | 20 / 20 | 30 / 20 | 20 / 20 | 20 / 20 |
| `INS_RAW_LOG_OPT` | 0 | 0 | 10 | 10 | 10 | 10 | 0 | 0 |
| `PSC_ACCZ_P` / `PSC_ACCZ_I` | 0.5 / 1 | 0.5 / 1 | 0.5 / 1 | 0.5 / 1 | 0.5 / 1 | 0.5 / 1 | 0.25 / 0.5 | 0.25 / 0.5 |
| `ATC_RAT_YAW_P` / `ATC_RAT_YAW_I` | 0.18 / 0.015 | 0.18 / 0.015 | 0.18 / 0.015 | 0.18 / 0.015 | 0.18 / 0.015 | 0.23 / 0.023 | 0.23 / 0.023 | 0.23 / 0.023 |
| `BATT_CAPACITY` | 3300 | 3300 | 3300 | 3300 | 9000 | 9000 | 9000 | 9000 |
| `BATT_LOW_MAH` / `BATT_CRT_MAH` | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 1800 / 900 | 1800 / 900 | 1800 / 900 | 1800 / 900 |
| `BATT_ARM_VOLT` / `BATT_LOW_VOLT` / `BATT_CRT_VOLT` | 0 / 10.5 / 0 | 0 / 10.5 / 0 | 0 / 10.5 / 0 | 0 / 10.5 / 0 | 19 / 20 / 19 | 19 / 20 / 19 | 19 / 20 / 19 | 19 / 20 / 19 |
| `BATT_FS_LOW_ACT` / `BATT_FS_CRT_ACT` | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 2 / 1 | 2 / 1 | 2 / 1 | 2 / 1 |
| `BATT_VOLT_MULT` | 12.2638 | 12.2638 | 12.2638 | 12.2638 | 12.0293 | 12.0293 | 12.0293 | 12.0293 |
| `FLTMODE3` | 15 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| `LOG_BITMASK` | 176126 | 180223 | 180223 | 180223 | 180223 | 180223 | 180223 | 180223 |
| `MOT_THST_HOVER` at start → end | 0.368 → 0.163 | 0.163 → 0.140 | 0.140 → 0.140 | 0.140 → 0.140 | 0.140 → 0.146 | 0.146 → 0.144 | 0.144 → 0.144 | 0.144 → 0.191 |

`INS_HNTCH_HMNCS` is a bitmask: 3 selects the fundamental and second harmonic, 7 adds the third.
`MOT_THST_HOVER` is learned in flight and saved at disarm. The 0.368 at the start of Log 17
matches the 5 December export, before any hover learning.

## Values that stayed the same in all eight logs

| Area | Parameters | Value |
|---|---|---|
| Frame | `FRAME_CLASS / FRAME_TYPE` | 1 / 1 (Quad X) |
| Rate roll P / I / D | `ATC_RAT_RLL_*` | 0.10 / 0.10 / 0.004 |
| Rate pitch P / I / D | `ATC_RAT_PIT_*` | 0.10 / 0.10 / 0.004 |
| Angle P roll / pitch / yaw | `ATC_ANG_*_P` | 4.5 / 4.5 / 4.5 |
| Motor output | `MOT_PWM_TYPE, MOT_SPIN_ARM / MIN / MAX, MOT_THST_EXPO` | Normal PWM, 0.10 / 0.15 / 0.95, 0.65 |
| Battery voltage compensation | `MOT_BAT_VOLT_MAX / MIN` | 0 / 0 (off) |
| Battery monitor | `BATT_MONITOR, BATT_VOLT_PIN / CURR_PIN, BATT_AMP_PERVLT / OFFSET` | 4 (analog voltage and current), 14 / 15, 17 / 0 |
| Notch | `INS_HNTCH_ENABLE / MODE / ATT` | 1 / 1 (throttle) / 30 dB |
| GPS | `GPS1_TYPE, CAN_P1_DRIVER, CAN_D1_PROTOCOL` | 9 (DroneCAN), 1, 1 |
| Compass | `COMPASS_USE / USE2 / USE3, COMPASS_DISBLMSK` | 1 / 0 / 1, 32 |
| EKF | `EK3_IMU_MASK, EK3_PRIMARY` | 7 (all three IMUs), 1 |
| Failsafes and checks | `FS_THR_ENABLE, FS_EKF_ACTION, FENCE_ENABLE, ARMING_CHECK` | 1, 1, 0, 260 |
| Flight modes 1 / 2 / 4–6 | `FLTMODE*` | Stabilize / AltHold / Stabilize |
| RC and telemetry | `RC_PROTOCOLS, SERIAL1_PROTOCOL / SERIAL2_PROTOCOL` | 1 (all), 2 / 2 (MAVLink 2) |
| AutoTune | `AUTOTUNE_AGGR` | 0.05 |

## Configuration as last flown (Log 24)

```text
INS_HNTCH_ENABLE 1     INS_HNTCH_MODE 1      INS_HNTCH_FREQ 75    INS_HNTCH_BW 40
INS_HNTCH_ATT 30       INS_HNTCH_REF 0.14    INS_HNTCH_HMNCS 7    INS_HNTCH_OPTS 9
INS_HNTCH_FM_RAT 0.7   INS_GYRO_FILTER 20    ATC_RAT_RLL_FLTD 20  ATC_RAT_PIT_FLTD 20
PSC_ACCZ_P 0.25        PSC_ACCZ_I 0.50       ATC_RAT_YAW_P 0.23   ATC_RAT_YAW_I 0.023
INS_RAW_LOG_OPT 0      MOT_THST_HOVER 0.190741 (learned at 8.00 lb, saved at disarm)
```

These are recorded values from one aircraft. Do not load them onto another airframe, and
read the live parameters before treating them as this aircraft's current state.

## Open configuration items

- **Battery parameters do not match the 10,000 mAh pack.** Log 24 still recorded
  `BATT_CAPACITY` 9000 with `LOW_MAH` / `CRT_MAH` 1800 / 900.
- **Current sensing is uncalibrated.** `BATT_AMP_PERVLT` has been 17 since Log 17. Indicated
  hover power is below the ideal-rotor minimum for the reported weight, so the reading is not
  credible. Do not derive endurance from it.
- **The flown notch has not been measured.** Raw gyro logging was off in Logs 23–24.
- **`BATT_ARM_VOLT` is 19 V**, low for a 6S pack.
- **`ARMING_CHECK` is 260, not 1 (all checks).** In the firmware's bitmask (`AP_Arming.h` at
  `92b0cd78`) that value enables only the compass and battery-level checks; the barometer,
  GPS, INS, parameter, RC, board-voltage and logging checks are off. Decide whether to restore them.
- **No geofence** (`FENCE_ENABLE` 0).
- **Exports and logs disagree in two places**, listed in the
  [parameter history](../src/params/README.md): `BATT_CRT_MAH` (first 20 December export) and
  `COMPASS_DISBLMSK` (latest export). No export has been taken since Log 24.
