# Quiver Subscale flight-test manual — Revision 1.4

**Engineering review, not a flight release.** Covers flight logs 18–24
(13–20 December 2026): CubeOrange, ArduCopter 4.6.3, Quad X, 6.78 lb baseline
and the first 8.0 lb flight.

Revision 1.4 supersedes Revision 1.3. Its flight-data figures were recomputed
from the original DataFlash `.bin` files with an independently written decoder
(`audit/`), and the following Revision 1.3 errors were corrected:

| Area | Correction |
|---|---|
| Harmonic notch | `INS_HNTCH_HMNCS` recorded in Logs 22–24 is **7**, not 3 |
| Log 22 battery | Whole column replaced with raw `BAT[0]` values (min 20.96 V, 17.26 A, 227.5 mAh) |
| Log 23 battery | One-second minimum voltage 21.86 V, not 22.02 V |
| EKF / navigation | Recomputed over one airborne definition (Log 20 peak velocity innovation ratio 0.52) |
| Scope of claims | Motor-command balance is not a measured CG; current-sensor error is suspected, not calibrated; the payload table is a planning estimate, not flight qualified |

Open items before adding payload: calibrate current sensing against an
independent reference, and measure the flown notch with raw gyro logging
(`INS_RAW_LOG_OPT = 9`) at 8.0 lb — Logs 23–24 carry no raw gyro data.

## Contents

| File | Description |
|---|---|
| `Quiver_Flight_Test_Manual_Rev_1.4.docx` | The manual |
| `Quiver_Manual_Rev1_4.py` | Generator (`uv run --no-project --with python-docx --with pillow python Quiver_Manual_Rev1_4.py`) |
| `Quiver_Battery_Logs_18_to_24.csv` | `BAT[0]` voltage / indicated current per log |
| `Quiver_Log*_Motor_Balance.csv` | Motor PWM and modelled thrust-command shares |
| `Quiver_Navigation_Baseline_18_to_24.csv` | GPS quality, compass magnitude, EKF ratios (no coordinates) |
| `audit/` | Decoder, analysis scripts and their actual output (`audit_results.txt`) |

## Reproducing the audit

The raw logs are not published. With your own copies of the seven `.bin`
files and `numpy` installed:

```bash
QUIVER_LOGDIR=/path/to/logs python audit/run_all.py
```

`audit_results.txt` is the output of that run; the flight-controller hardware
UID has been redacted from it.

Indicated current and power throughout come from an uncalibrated sensor.
Position-hold errors are estimator-relative, not surveyed accuracy.
