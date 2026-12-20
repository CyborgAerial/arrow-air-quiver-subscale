# Quiver Subscale QGroundControl parameter history

**Reference only.** The [latest export](Quiver_QGC_Params_12-20-2026_3.params) predates Flights 23 and 24. It documents the lightweight tuning changes, not the final 8 lb configuration or the aircraft's current settings. Do not load these files wholesale onto another aircraft.

The four exports each contain 1,095 unique parameters for ArduCopter 4.6.3 (`92b0cd78`). The test aircraft used a CubeOrange and Quad X frame. The export names are unchanged. Times below are local file modification times, not telemetry timestamps.

## Export sequence

| Export (2026) | Context | Important difference from flight data |
|---|---|---|
| [Dec 5](archive/Quiver_QGC_Params_12-5-2026.params) | Early setup | Battery capacity 3,300 mAh; low and critical battery actions disabled. Not a flight reference. |
| [Dec 20, 07:03](archive/Quiver_QGC_Params_12-20-2026.params) | Before Log 21 | `BATT_CRT_MAH` is 1,500 in this export but 900 in Log 21. |
| [Dec 20, 09:26](archive/Quiver_QGC_Params_12-20-2026_2.params) | Before Log 22 | Experimental 30 Hz filters. A 3.10 Hz vertical oscillation was recorded in PosHold. |
| [Dec 20, 09:58](Quiver_QGC_Params_12-20-2026_3.params) | Before Logs 23 and 24 | `COMPASS_DISBLMSK` is **0 in the export but 32 in both logs**. Check live settings before any restore. |

## Selected values as exported

| Parameter or pair | Dec 5 | Dec 20 first | Dec 20 `_2` | Dec 20 `_3` |
|---|---:|---:|---:|---:|
| `INS_HNTCH_FREQ` / `INS_HNTCH_BW` (Hz) | 40 / 20 | 80 / 40 | 80 / 40 | 75 / 40 |
| `INS_HNTCH_REF` | 0.35 | 0.14 | 0.14 | 0.14 |
| `INS_HNTCH_HMNCS` | 3 | 3 | 7 | 7 |
| `INS_HNTCH_OPTS` | 0 | 1 | 9 | 9 |
| `INS_GYRO_FILTER` (Hz) | 20 | 20 | 30 | 20 |
| `ATC_RAT_RLL_FLTD` / `ATC_RAT_PIT_FLTD` (Hz) | 20 / 20 | 20 / 20 | 30 / 20 | 20 / 20 |
| `INS_RAW_LOG_OPT` | 0 | 10 | 10 | 0 |
| `PSC_ACCZ_P` / `PSC_ACCZ_I` | 0.50 / 1.00 | 0.50 / 1.00 | 0.50 / 1.00 | 0.25 / 0.50 |
| `ATC_RAT_YAW_P` / `ATC_RAT_YAW_I` | 0.18 / 0.015 | 0.18 / 0.015 | 0.23 / 0.023 | 0.23 / 0.023 |
| `MOT_THST_HOVER` (rounded) | 0.368431 | 0.140394 | 0.145578 | 0.143698 |
| `COMPASS_DISBLMSK` | 32 | 32 | 32 | 0 |
| `BATT_CAPACITY` (mAh) | 3300 | 9000 | 9000 | 9000 |
| `BATT_LOW_MAH` / `BATT_CRT_MAH` | 0 / 0 | 1800 / 1500 | 1800 / 900 | 1800 / 900 |
| `BATT_FS_LOW_ACT` / `BATT_FS_CRT_ACT` | 0 / 0 | 2 / 1 | 2 / 1 | 2 / 1 |

`INS_HNTCH_HMNCS` is a bitmask. The value 7 selects the fundamental, second and third harmonics. Logs 22–24 recorded 7, not 3. Several settings changed together between Logs 22 and 23; the comparison does not isolate a single cause of the improvement.

## What the exports do not capture

The comparison uses the first logged `PARM` value for each name, not the last learned value. Calibration, barometer, streaming and runtime fields can also differ. The original exports have not been edited to match the logs.

- In Log 24, `MOT_THST_HOVER` changed from 0.143698 to 0.190741 with the reported 8 lb load. No post-flight export is included.
- Log 24 used a reported 10,000 mAh pack, but the controller still recorded 9,000 mAh. Current calibration remains unresolved. Do not derive endurance or reserve limits from these files.
- Preserve the target aircraft's own sensor IDs, calibrations, radio setup and motor mapping. Back up live parameters, verify the battery monitor and failsafes for the installed hardware, and compare individual settings before making changes.

For the next revision, save a fresh QGroundControl export after verifying the live configuration. Record the firmware, pack, all-up weight and corresponding flight log alongside it.
