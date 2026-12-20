"""Generate Arrow Air Quiver Subscale Flight Test & Engineering Evaluation Manual — Revision 1.4 (corrected against independent raw-log audit)."""
from __future__ import annotations

import csv
import io
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from docx import Document
from docx.oxml import OxmlElement as O
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont

base = Path(__file__).resolve().parent
files = [
    base / "Quiver_Battery_Logs_18_to_24.csv",
    base / "Quiver_Log19_Motor_Balance.csv",
    base / "Quiver_Log20_Motor_Balance.csv",
    base / "Quiver_Log21_Motor_Balance.csv",
    base / "Quiver_Log23_Motor_Balance.csv",
    base / "Quiver_Log24_Motor_Balance.csv",
    base / "Quiver_Navigation_Baseline_18_to_24.csv",
]
data = [list(csv.reader(f.open()))[1:] for f in files]
assert list(map(len, data)) == [9181, 657, 1123, 341, 265, 1194, 4591], list(map(len, data))

out = base / "Quiver_Flight_Test_Manual_Rev_1.4.docx"
d = Document()
sec = d.sections[0]
sec.page_width = Inches(8.5)
sec.page_height = Inches(11)
sec.left_margin = sec.right_margin = Inches(0.83)
sec.top_margin = sec.bottom_margin = Inches(0.83)
sec.header_distance = sec.footer_distance = Inches(0.4)

ink = "16324C"
teal = "006E70"
red = "A23822"
gray = "466075"
white = "FFFFFF"

style = d.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(10.5)
style.font.color.rgb = RGBColor.from_string(ink)
style.paragraph_format.space_after = Pt(5.5)
style.paragraph_format.line_spacing = 1.07

for i, sz in [(1, 22), (2, 13.5)]:
    st = d.styles["Heading " + str(i)]
    st.font.name = "Calibri"
    st.font.size = Pt(sz)
    st.font.color.rgb = RGBColor.from_string(ink if i == 1 else teal)
    st.paragraph_format.space_before = Pt(7)
    st.paragraph_format.space_after = Pt(4.5)


def run(p, t, sz=10.5, c=ink, b=False):
    r = p.add_run(t)
    r.bold = b
    r.font.name = "Calibri"
    r.font.size = Pt(sz)
    r.font.color.rgb = RGBColor.from_string(c)
    return r


def para(t, sz=10.5, c=ink, b=False):
    return run(d.add_paragraph(), t, sz, c, b)


def h(t):
    d.add_heading(t, 2)


def note(t):
    para(t, 10.5, red, True)


def page(n, t):
    a = d.add_paragraph()
    a.paragraph_format.page_break_before = True
    run(a, "QUIVER    /    " + n, 10, teal, True)
    d.add_heading(t, 1)


def table(text, width=None):
    rows = [l.split("|") for l in text.strip().splitlines()]
    N = len(rows[0])
    w = width or [1 / N] * N
    tb = d.add_table(rows=0, cols=N)
    tb.autofit = False
    for col, v in zip(tb.columns, w):
        col.width = Inches(6.8 * v)
    for i, row in enumerate(rows):
        assert len(row) == N, row
        tr = tb.add_row()
        pr = tr._tr.get_or_add_trPr()
        pr.append(O("w:cantSplit"))
        if not i:
            pr.append(O("w:tblHeader"))
        for j, (cell, cell_txt) in enumerate(zip(tr.cells, row)):
            cell.width = Inches(6.8 * w[j])
            shade = O("w:shd")
            shade.set(qn("w:fill"), ink if not i else ("E6F2F2" if i % 2 else "F2F5F8"))
            cell._tc.get_or_add_tcPr().append(shade)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.space_before = Pt(2.5)
            p.paragraph_format.line_spacing = 1.02
            run(p, cell_txt, 9.0, white if not i else ink, not i or j == 0)


def checks(seq):
    for t in seq:
        para("[    ]   " + t, 10)


def chart():
    im = Image.new("RGB", (1400, 660), "white")
    dr = ImageDraw.Draw(im)
    ff = Path("C:/Windows/Fonts/calibri.ttf")
    font = ImageFont.truetype(str(ff), 21) if ff.exists() else ImageFont.load_default(size=19)

    def tx(x, y, s, c=ink):
        dr.text((x, y), s, fill="#" + c, font=font)

    pw = 590
    panels = [
        (20, "LOG 20 (6.78 lb Baseline)"),
        (22, "LOG 22 (3.1 Hz Bounce)"),
        (23, "LOG 23 (6.78 lb Clean Phase D)"),
        (24, "LOG 24 (8.0 lb Tattu Phase E)"),
    ]
    for idx, (num, title) in enumerate(panels):
        row, col = divmod(idx, 2)
        left = 68 + col * 685
        top = 12 + row * 325
        a = [(float(r[1]), float(r[2])) for r in data[0] if int(float(r[0])) == num]
        tx(left, top, title)
        X = lambda t: left + (t - a[0][0]) * pw / (a[-1][0] - a[0][0])
        Y = lambda v: (top + 265) - (v - 20) * 42
        for v in range(20, 26):
            dr.line((left, Y(v), left + pw, Y(v)), fill="#CBD9DF", width=2)
            tx(left - 36, Y(v) - 11, str(v))
        t0, v0 = a[0]
        for t, v in a[1:]:
            if t - t0 <= 0.35:
                dr.line((X(t0), Y(v0), X(t), Y(v)), fill="#" + teal, width=3)
            t0, v0 = t, v
        for k in range(4):
            t = a[0][0] + (a[-1][0] - a[0][0]) * k / 3
            tx(X(t) - 22, top + 275, f"{round(t)} s", gray)
        t_m, v_m = min(a, key=lambda r: r[1])
        x, y = X(t_m), Y(v_m)
        dr.ellipse((x - 6, y - 6, x + 6, y + 6), fill="#" + red)
        tx(min(x + 8, left + pw - 65), y - 12, f"{v_m:.2f}", red)

    buf = io.BytesIO()
    im.save(buf, "PNG")
    buf.seek(0)
    d.add_picture(buf, width=Inches(6.77))


# Header / Footer
run(
    sec.header.paragraphs[0],
    "ARROW AIR    /    QUIVER SUBSCALE                                     FLIGHT ENGINEERING     •     QVR–FT–01",
    9,
    teal,
    True,
)
f_p = sec.footer.paragraphs[0]
run(
    f_p,
    "QVR–FT–01     /     REV 1.4                 ENGINEERING REVIEW     •     NOT A FLIGHT RELEASE                     ",
    8,
    gray,
    True,
)
for field in ["PAGE", "NUMPAGES"]:
    if field == "NUMPAGES":
        run(f_p, "  /  ", 9, gray)
    q = O("w:fldSimple")
    q.set(qn("w:instr"), field)
    f_p._p.append(q)

d.core_properties.title = "Arrow Air Quiver Subscale | Flight Test and Engineering Evaluation Manual"
d.core_properties.author = "Quiver engineering review"
d.core_properties.subject = "Revision 1.4 • Flight logs 18–24 • Corrected against independent raw-log audit"

# ==================== COVER ====================
para("REVISION 1.4     /     FLIGHT DATA • 13–20 DECEMBER 2026     /     AUDIT-CORRECTED", 11, teal, True)
para("Arrow Air Quiver Subscale", 30, ink, True)
para("Flight Test and Engineering\nEvaluation Manual", 24, teal, True)
para("CubeOrange   /   ArduCopter 4.6.3   /   Quad X   /   Logs 18–24 (Phase E: 8.0 lb AUW)", 12, gray)

h("Flight status")
para(
    "PHASE D TUNE FLOWN & 8.0 lb (PHASE E STEP 1) DEMONSTRATED — Log 23 shows the 3.1 Hz PosHold vertical bounce gone "
    "(PSC_ACCZ_P=0.25 / I=0.50, INS_GYRO_FILTER=20, INS_HNTCH_FREQ=75, HMNCS=7, OPTS=9, RAW_LOG=0) with 0 DSF.Dp drops "
    "and 0.0035 Roll D RMS. Log 24 flew the reported 8.0 lb (3.63 kg) Tattu 10,000 mAh + 1 lb payload build: "
    "MOT_THST_HOVER learned to 0.191, notch centre followed throttle to 84.9 / 169.8 Hz, motor commands split "
    "L/R 50.0/50.0% and F/R 50.8/49.2%, and PosHold estimator-relative error was 2.18 cm median. "
    "Flight-data figures in this revision were recomputed from the original .bin files by an independent decoder, except where marked not re-verified.",
    10.5,
    teal,
    True,
)
note(
    "HOLD PAYLOAD AT 8.0 lb UNTIL: (1) current sensing is calibrated against a charger/meter reference — indicated hover power "
    "(206 W) is below the 251 W ideal-rotor bound, so the reading is not credible; (2) one 8 lb hop with INS_RAW_LOG_OPT = 9 measures "
    "the notch actually flown (never measured in Logs 23–24); (3) BATT_CAPACITY / LOW / CRT_MAH are set for the Tattu pack; "
    "(4) the ReadytoSky 30 A ESC 6S rating is documented. Endurance and maximum-payload figures are planning estimates only."
)

h("Revision 1.4 corrections to Revision 1.3")
table(
    """Area|Revision 1.4 correction
Harmonic notch baseline|INS_HNTCH_HMNCS recorded in Logs 22–24 is 7 (1st+2nd+3rd harmonics), not 3 as printed in Rev 1.3. Keep 7 — setting 3 would change the configuration that was flown.
Log 22 battery column|Rev 1.3 values matched no log. Corrected from raw BAT[0]: 24.04 / 23.39 V, min 20.96 V (1 s 21.79 V), 17.26 A / 362 W, 227.5 mAh. Log 23 1 s minimum corrected 22.02 → 21.86 V.
Notch evidence|Added measured pre/post gyro attenuation. Only Logs 21–22 have raw gyro data; the final FREQ=75 / 20 Hz / HMNCS=7 configuration (Logs 23–24) has not been measured.
EKF and navigation tables|Recomputed over one stated definition (airborne = not-landed to land-complete events). Log 20 peak velocity innovation ratio is 0.52, not 0.19; Log 22 lane yaw spread 2.89°, not 1.60°.
Claims re-scoped|“Dead-centre CG” → motor-command balance. “~2–2.5× current under-read” → suspected, uncalibrated. “Maximum safe payload” → preliminary planning estimate, not flight qualified. Roll D rise at 8 lb is 4.2×, not “slight”.""",
    [0.24, 0.76],
)
para(
    "Revision 1.4 supersedes Revision 1.3. Tune and 8.0 lb flight results stand; electrical calibration, notch re-measurement and payload envelope remain open.",
    9.5,
    gray,
)

# ==================== 01 CONFIGURATION ====================
page("01   /   CONFIGURATION", "Campaign overview (Logs 18–24)")
table(
    """Item|Configuration
Aircraft|Quad X • CubeOrange • ArduCopter 4.6.3, commit 92b0cd78
Propulsion|BrotherHobby 3515, 680 KV • 12 × 5 × 3 propellers • ReadytoSky 30 A ESCs (6S rating still to be documented)
Lightweight build (Logs 18–23)|Zeee 6S 9,000 mAh LiPo • AUW 6.78 lb (3.073 kg) • MOT_THST_HOVER = 0.144
Phase E build (Log 24)|Tattu 6S 10,000 mAh + 1.0 lb payload • AUW 8.00 lb (3.629 kg; 7.0 lb empty+Tattu) • MOT_THST_HOVER = 0.191""",
    [0.29, 0.71],
)

h("Flight log progression • seconds after controller boot")
table(
    """Log|Date|AUW|Key milestone & analysis windows
18–20|13–19 Dec|6.78 lb|Pre-Phase D baseline: 78–80 Hz raw-gyro roll peak (Logs 19–20), battery failsafes off. (Rev 1.3 “85–97% Roll D noise” figure not re-verified.)
21|20 Dec|6.78 lb|Notch effective on primary IMU 1 only (37.7 dB, 0.95 °/s residual; IMUs 0/2 23.7–23.8 dB = low-pass only) — OPTS=1 left backup IMUs un-notched.
22|20 Dec|6.78 lb|PosHold (377–429 s): OPTS=9, HMNCS=7, 30 Hz LPF — all three IMUs equal (24.3–25.3 dB); 3.10 Hz vertical bounce; Roll D 0.0575.
23|20 Dec|6.78 lb|PosHold (199–225 s): bounce gone, 0 DSF.Dp drops, Roll D 0.0035, 2.45 cm PosHold. No raw gyro logged.
24|20 Dec|8.00 lb|Stab (434–452 s) + PosHold (471–573 s): ThO 0.185, CF 84.9 Hz, command split L/R 50/50%, 2.18 cm PosHold. No raw gyro logged.""",
    [0.09, 0.13, 0.10, 0.68],
)

# ==================== 02 RELEASE CHECK ====================
page("02   /   RELEASE CHECK", "Actions before expanding payload (>8 lb)")
note("The 8.0 lb configuration flew cleanly in Log 24. Close every item below before adding payload; none is closed by the existing logs.")
checks(
    [
        "Calibrate current sensing against an independent reference (charger mAh returned for a known flight, or an inline meter at two or more loads, including zero offset). Do not apply a guessed multiplier to BATT_AMP_PERVLT.",
        "Fly one short 8.0 lb hop with INS_RAW_LOG_OPT = 9 and confirm pre/post gyro attenuation on all three IMUs with the flown notch (FREQ 75, BW 40, HMNCS 7, OPTS 9, 20 Hz LPF). Accel-Z vibration peaked near 89 Hz in Log 24 against an 84.9 Hz notch centre.",
        "Keep INS_HNTCH_HMNCS = 7 as flown. Do not set 3 from Revision 1.3.",
        "Update battery parameters for the Tattu 10,000 mAh pack: BATT_CAPACITY = 10000, BATT_LOW_MAH = 2000, BATT_CRT_MAH = 1000 (Log 24 still had 9000 / 1800 / 900).",
        "Raise BATT_ARM_VOLT from 19.0 V to 22.2–22.8 V (and consider BATT_LOW_VOLT / BATT_CRT_VOLT = 21.0 / 19.8 V).",
        "Document the exact ReadytoSky ESC model and its rated input voltage and continuous current from the data sheet.",
        "Confirm physical CG on a balance point; verify structure, then step payload in +1–2 lb increments, checking motor and ESC temperatures after each flight.",
    ]
)

# ==================== 03 POWER, ENDURANCE & PAYLOAD ====================
page("03   /   POWER & PAYLOAD", "Battery performance, endurance & payload planning")
table(
    """Metric (BAT[0])|Log 20 (6.78 lb)|Log 22 (6.78 lb)|Log 23 (6.78 lb)|Log 24 (8.0 lb Tattu)
Initial / final V (2 s med)|25.42 / 24.70 V|24.04 / 23.39 V|23.62 / 23.34 V|24.97 / 24.34 V
Min sample / 1 s min V|22.64 / 23.14 V|20.96 / 21.79 V|21.61 / 21.86 V|22.84 / 22.89 V
Peak indicated A / W|12.89 A / 292 W|17.26 A / 362 W|12.38 A / 268 W|13.93 A / 321 W
PosHold avg indicated A / W|7.03 A / 163.6 W|6.69 A / 147.3 W|6.94 A / 152.8 W|8.91 A / 206.1 W
CurrTot delta / Cube Vcc|232.8 mAh / 5.02–5.26 V|227.5 mAh / 5.03–5.26 V|62.7 mAh / 5.05–5.26 V|319.3 mAh / 5.02–5.26 V""",
    [0.31, 0.17, 0.17, 0.17, 0.18],
)
chart()
para(
    "BAT.Volt against seconds since boot for milestone Logs 20, 22, 23 and 24. Log 24 (Tattu 10 Ah, 8.0 lb) held 22.84 V min across 131 s airborne. Log 22 minimum (20.96 V) occurred in Stabilize at 302.0 s. Current and power are as indicated by an uncalibrated sensor.",
    9,
    gray,
)

h("Current-sensor plausibility and endurance (8.0 lb AUW, 6S 10,000 mAh Tattu)")
note(
    "DO NOT plan endurance from the logged 8.91 A (~54 min). Ideal actuator-disk hover power for 3.63 kg on four 12\" props at sea-level density is 251 W; "
    "the indicated 206 W is below that bound, which no real propulsion system can achieve. The same holds at 6.78 lb (ideal 196 W vs 153 W indicated). "
    "The sensor (BATT_AMP_PERVLT = 17.0) therefore under-reads, or the stated mass is wrong. The size of the error is not established by these logs."
)
para(
    "Planning estimate only, not flight validated: assuming 50–55% overall hover efficiency (460–520 W, 20–23 A), 80% of 10,000 mAh gives roughly 20–24 min steady hover. "
    "Replace this with a measured figure once current is calibrated: flight time ≈ airborne minutes × (8000 / charger mAh returned for that flight).",
    10,
    teal,
    True,
)

h("Preliminary payload planning estimate — NOT FLIGHT QUALIFIED (model extrapolated from Log 24)")
table(
    """ESC / hardware regime|Planning payload|Total AUW|Est. ThO|Est. hover W / A|Est. peak/ESC (2.5×)|Est. hover time|Limiting factor
Current 30 A ESCs (cap)|~4–5 lb (1.8–2.3 kg)|11–12 lb|0.28–0.32|780–950 W / 35–43 A|23–28 A|~11–13 min|30 A ESC current/heat
Upgraded 45–60 A 6S ESCs|~7–8 lb (3.2–3.6 kg)|14–15 lb|0.40–0.45|1,150–1,300 W / 52–59 A|33–38 A|~8–9 min|2:1 T/W at low voltage""",
    [0.21, 0.14, 0.09, 0.09, 0.15, 0.11, 0.09, 0.12],
)
para(
    "Every value in this table is a model output built on the uncalibrated current sensor and an assumed efficiency. The logs contain no ESC current, RPM or temperature data, "
    "and an ESC upgrade alone does not establish motor, propeller, wiring, battery or structural capacity. Do not use it as a limit.",
    9.5,
    red,
    True,
)

# ==================== 04 CONFIGURATION CONTROL ====================
page("04   /   CONFIGURATION CONTROL", "Recorded Phase D / E parameter baseline")
para("Values recorded in the PARM stream of Logs 23–24 (not a read of the aircraft’s live settings), plus the Tattu 10 Ah updates needed before next flight.")
table(
    """Parameter|Log 23–24 active|Recommended next|Purpose
INS_HNTCH_MODE / REF / OPTS|1 / 0.14 / 9|Keep (1 / 0.14 / 9)|Throttle-tracking DoubleNotch on all 3 IMUs
INS_HNTCH_FREQ / BW / ATT|75 / 40 / 30|Keep; re-check with raw gyro|Centre follows throttle: 77.2 Hz (6.8 lb) → 84.9 Hz (8.0 lb)
INS_HNTCH_HMNCS / FM_RAT|7 / 0.7|Keep (7 / 0.7)|1st+2nd+3rd harmonics, 52.5 Hz floor (Rev 1.3 printed 3 in error)
INS_GYRO_FILTER / FLTD|20 / 20|Keep (20 / 20)|Log 22 flew 30 / 30 (roll) with 7× higher Roll D than Log 21
INS_RAW_LOG_OPT|0|Keep 0 (9 only for checks)|0 DSF.Dp logger drops
PSC_ACCZ_P / PSC_ACCZ_I|0.25 / 0.50|Keep|3.10 Hz PosHold bounce absent since this change (Logs 23–24)
ATC_RAT_YAW_P / I|0.23 / 0.023|Keep|Clean yaw tracking, 0 limit flags
BATT_CAPACITY / LOW / CRT_MAH|9000 / 1800 / 900|10000 / 2000 / 1000|Match Tattu 10,000 mAh pack
BATT_AMP_PERVLT|17.0|Calibrate vs charger / meter|Indicated hover power is below the ideal-rotor bound
BATT_ARM / LOW / CRT_VOLT|19 / 20 / 19|22.2 / 21.0 / 19.8|Safer 6S LiPo arming and reserve margins""",
    [0.29, 0.18, 0.21, 0.32],
)

# ==================== 05 FLIGHT CONTROL & VERTICAL LOOP ====================
page("05   /   FLIGHT CONTROL", "3.1 Hz bounce resolution & Phase E tracking")
para(
    "In Log 22 PosHold, PSC_ACCZ_P=0.50 / I=1.00 on the lightly loaded frame (ThO 0.142) produced a 3.10 Hz vertical oscillation: 91% of CTUN.ThO variance sat in the 2.5–4 Hz band "
    "(ThO std 0.0108, PIDA.P RMS 20.80). In Log 23, with PSC_ACCZ_P/I at 0.25/0.50, that band holds 2.6% of ThO variance (PIDA.P RMS 3.23), and 1.1% at 8.0 lb in Log 24 (PIDA.P RMS 2.26). "
    "The gyro filter (30 → 20 Hz) and notch frequency (80 → 75) changed in the same step, so the logs show the bounce is gone but do not isolate the accel-Z gains as the sole cause. "
    "Windows: Log 20 547–588 s, Log 22 377–429 s, Log 23 199–225 s, Log 24 471–573 s since boot."
)
table(
    """PosHold metric|Log 20 (pre-PhD)|Log 22 (bounce)|Log 23 (6.78 lb)|Log 24 (8.0 lb, 101 s)
CTUN.ThO std / 2.5–4 Hz share|0.0051 / 12%|0.0108 / 91% (3.10 Hz)|0.0034 / 2.6%|0.0051 / 1.1%
PIDA Act std / P RMS|43.6 / 7.50|72.6 (3.10 Hz) / 20.80|40.1 / 3.23|29.4 / 2.26
Roll D-term RMS (PIDR.D)|0.0231|0.0575 (30 Hz LPF)|0.0035|0.0148
Pitch D-term RMS (PIDP.D)|0.0104|0.0129|0.0018|0.0045
Angle RMS (R / P / Y, °)|0.297 / 0.422 / 1.761|0.486 / 0.397 / 0.735|0.305 / 0.183 / 0.426|0.209 / 0.165 / 0.383
Rate err RMS (R / P / Y, °/s)|4.46 / 3.00 / 11.24|5.60 / 3.03 / 3.47|2.32 / 1.32 / 2.06|1.72 / 1.22 / 2.10
PID limits (Flags & 1) in window|0|0|0|0""",
    [0.27, 0.18, 0.19, 0.18, 0.18],
)
para(
    "PID tuning status: Roll/Pitch/Yaw tracking at 8.0 lb (0.21/0.17/0.38° RMS) needs no immediate gain changes. Limit flags are zero inside each PosHold window (they do occur around take-off and landing). "
    "Defer Phase F AutoTune (AUTOTUNE_AGGR = 0.075) until the final operational payload weight is installed.",
    9.5,
    gray,
)

# ==================== 06 VIBRATION & FILTERING ====================
page("06   /   VIBRATION & FILTERING", "Notch measurement & 8.0 lb vibration check")
table(
    """Metric (PosHold)|Log 21 (OPTS=1)|Log 22 (OPTS=9, 30 Hz)|Log 23 (OPTS=9, 20 Hz)|Log 24 (8.0 lb, 20 Hz)
FCNS median CF / HF (Hz)|81.2 / 162.5|79.5 / 158.9|77.2 / 154.3|84.9 / 169.8
Measured roll attenuation IMU 0 / 1 / 2 (dB)|23.7 / 37.7 / 23.8|24.4 / 24.3 / 25.3|not measured (no raw gyro)|not measured (no raw gyro)
Raw-gyro roll peak vs CF (Hz)|77.0 vs 81.2|73.5 vs 79.5|— (accel-Z peak ≈ 80–82)|— (accel-Z peak ≈ 89)
VIBE IMU 0 med Y (max) m/s²|18.9 (26.7)|22.4 (29.0)|12.8 (17.5)|16.0 (19.6)
VIBE IMU 1 med Y (max) m/s²|19.3 (27.3)|22.9 (29.8)|13.0 (17.8)|16.3 (20.0)
VIBE IMU 2 med Y (max) m/s²|7.3 (12.1)|11.5 (17.5)|3.2 (7.1)|5.5 (8.7)
Clip count (all IMUs) / DSF.Dp|0 / 13,540|0 / 19,436|0 / 0|0 / 0""",
    [0.27, 0.18, 0.19, 0.18, 0.18],
)
para(
    "Attenuation is total pre→post filter chain (low-pass + notch) in a ±10 Hz band at the raw roll peak, 2 kHz gyro, Hann-windowed averaged power. "
    "In Log 21 the notch added ~14 dB on IMU 1 only. In Log 22 all three IMUs matched, but the total was only ~24 dB: the low-pass was at 30 Hz and the peak sat ~6 Hz below the notch centre. "
    "The configuration finally adopted (FREQ 75, 20 Hz, HMNCS 7, OPTS 9) was flown only with raw logging off, so its attenuation is inferred from D-term noise, not measured. "
    "Log 24 PIDR.D RMS rose 4.2× from 0.0035 (6.78 lb) to 0.0148 (8.0 lb) — still below the Log 20 baseline (0.0231) with zero limiting. "
    "VIBE maxima are within the PosHold window; whole-flight Y peaks reached 29.8 / 31.0 m/s² on IMU 0 / 1 in Log 21. "
    "Fly one short hop with INS_RAW_LOG_OPT = 9 at 8.0 lb, and again at final payload, before AutoTune.",
    9.5,
    gray,
)

# ==================== 07 PROPULSION ====================
page("07   /   PROPULSION", "Motor command balance (Logs 19–24)")
table(
    """Window|AUW|n|Front / Rear|Left / Right|CCW / CW|Endpoint hits / max µs
Log 19 Stabilize|6.78 lb|657|49.27 / 50.73%|49.43 / 50.57%|45.64 / 54.36%|3 lo / 0 hi (1568)
Log 20 PosHold|6.78 lb|401|49.32 / 50.68%|50.31 / 49.69%|45.42 / 54.58%|1 lo / 0 hi (1461)
Log 21 PosHold|6.78 lb|341|49.57 / 50.43%|50.37 / 49.63%|46.95 / 53.05%|0 / 0 (1452)
Log 23 PosHold|6.78 lb|265|47.68 / 52.32%|51.15 / 48.85%|47.95 / 52.05%|0 / 0 (1423)
Log 24 Stabilize|8.00 lb|182|50.48 / 49.52%|51.48 / 48.52%|47.35 / 52.65%|0 / 0 (1490)
Log 24 PosHold|8.00 lb|1,012|50.76 / 49.24%|49.99 / 50.01%|47.98 / 52.02%|0 / 0 (1479)""",
    [0.19, 0.09, 0.07, 0.16, 0.16, 0.16, 0.17],
)
para(
    "Shares are modelled thrust command (PWM through MOT_SPIN_MIN/MAX and MOT_THST_EXPO = 0.65), summed over each window. Log 24 command split is even left/right (49.99 / 50.01%) "
    "and fore/aft (50.76 / 49.24%), with window max PWM 1479 µs (~41% of running range; whole-log max 1509 µs). This is command balance, not a measured centre of gravity — confirm CG physically. "
    "The CW pair carries 52–54.6% in every log, consistent with a standing yaw correction (motor/arm alignment or prop differences) rather than a CG offset.",
    9.5,
    gray,
)

# ==================== 08 NAVIGATION ====================
page("08   /   NAVIGATION", "GPS and magnetic environment (Logs 20–24)")
table(
    """Navigation evidence|Log 20|Log 22|Log 23|Log 24 (8.0 lb)
GPS samples / fix / sats|761 / 3D / 14–15|777 / 3D / 13–15|272 / 3D / 14–16|817 / 3D / 17–18
HDOP / air med HAcc / VAcc|0.70–0.87 / 0.61 / 0.84 m|0.72–0.83 / 0.58 / 0.87 m|0.64–0.74 / 0.50 / 0.83 m|0.64–0.66 / 0.51 / 0.81 m
Airborne med SAcc|0.19 m/s|0.19 m/s|0.20 m/s|0.17 m/s
Longest GPS interval / gaps|0.40 s (3)|0.62 s (1)|0.22 s (0)|0.22 s (0)
DSF.Dp drops|20,125|19,436|0|0
MAG 0 air min/med/max (mG)|402 / 420 / 444|404 / 421 / 439|411 / 421 / 433|409 / 424 / 442""",
    [0.28, 0.18, 0.18, 0.18, 0.18],
)
para(
    "Airborne = EKF not-landed to land-complete events. No GPS record gaps and no PreArm magnetic messages in Logs 23 and 24; Logs 20–22 each logged a post-flight "
    "“PreArm: Check mag field (xy diff 103–116 > 100)”. MAG 0 airborne median stayed at 420–424 mG across all four logs. Accuracy figures are receiver self-estimates.",
    9.5,
    gray,
)

# ==================== 09 ESTIMATION ====================
page("09   /   ESTIMATION", "EKF3 and PosHold accuracy (Logs 20–24)")
table(
    """Airborne EKF3 & PosHold metric|Log 20|Log 22|Log 23 (6.78 lb)|Log 24 (8.0 lb)
XKF4 peak SV / SP (worst core)|0.52 / 0.04|0.29 / 0.04|0.12 / 0.01|0.14 / 0.02
XKF4 peak SH / SM (worst core)|0.08 / 0.36|0.06 / 0.37|0.04 / 0.38|0.09 / 0.05
XKF3 core 1 P95 vel / pos H / pos D|0.206 / 0.112 / 0.42|0.230 / 0.123 / 0.40|0.094 / 0.040 / 0.34|0.095 / 0.050 / 0.33
XKF1 P95 R/P/Y spread (°)|1.01 / 0.88 / 1.23|1.39 / 0.94 / 2.89|1.00 / 0.81 / 2.36|1.07 / 0.70 / 0.83
XKF1 P95 horiz spread (m)|0.037 m|0.061 m|0.027 m|0.041 m
PosHold PSCN/PSCE med / P95|5.16 / 10.29 cm (n=165)|5.09 / 13.37 cm (n=113)|2.45 / 5.60 cm (n=229)|2.18 / 5.13 cm (n=869)""",
    [0.31, 0.17, 0.17, 0.17, 0.18],
)
para(
    "EKF rows cover the whole airborne period of each log; all innovation ratios stay well below 1.0. PosHold error is target-minus-estimate from PSCN/PSCE paired within 5 ms "
    "(Log 24: 2.18 cm median / 5.13 cm P95 / 7.37 cm max over 869 pairs between 471 and 573 s, with three recording gaps and target changes — not one continuous 101 s fixed-point hold). "
    "These are estimator-relative control errors, not surveyed position or geolocation accuracy.",
    9.5,
    gray,
)

# ==================== 10 VALIDATION ====================
page("10   /   VALIDATION", "Staged test program status")
table(
    """Phase|Status|Summary & remaining gates
A • Bench|PARTIAL|Failsafe actions configured (not exercised in flight). Remaining: independent voltage and current calibration, ESC data sheet, BATT_CAPACITY=10000, BATT_ARM_VOLT≥22.2 V.
B • Payload power|PENDING|Run full avionics/companion-computer/camera bench EMI & supply-droop check when powered payload replaces deadweight.
C • Baseline|COMPLETE|Lightweight baseline verified across Logs 18–20.
D • Filtering & Z-loop|FLOWN — NOTCH RE-CHECK OPEN|Logs 21–23: all-IMU notch (OPTS=9, HMNCS=7, FREQ=75), 20 Hz LPF, PSC_ACCZ=0.25/0.50, 0 DSF.Dp drops, Roll D 0.0035. Final notch not yet measured with raw gyro.
E • Equipment (8.0 lb)|STEP 1 FLOWN|Log 24 flew the reported 8.0 lb AUW cleanly. Hold at 8.0 lb until the Section 02 items close; no payload ceiling is established.
F • PID & Release|PENDING|Raw-gyro check (INS_RAW_LOG_OPT=9) at 8.0 lb and at final AUW, then ArduCopter AutoTune (AUTOTUNE_AGGR=0.075) in calm wind.""",
    [0.19, 0.15, 0.66],
)
h("Stop conditions")
note("Terminate safely for abnormal oscillation, loss of control margin, sensor warnings, supply instability, excessive ESC/motor heat (>65 °C) or shifting payload.")

# ==================== 11 FIELD COPY ====================
page("11   /   FIELD COPY", "Configuration and acceptance record")
para("Duplicate this sheet for each payload increment (Phase E) and final AutoTune (Phase F).")
table(
    """Identification|Entry
Date / pilot / reviewer|____________________________________________
Build ID / AUW / payload|____________________________________________
Pack model / serial / mAh returned|____________________________________________
ESC rating / post-flight temp|____________________________________________
CG check / parameter backup|____________________________________________""",
    [0.37, 0.63],
)
h("Record the evidence")
table(
    """Check|Measured value or file|Pass / hold
BATT_CAPACITY=10000 & AMP_PERVLT|____________________________|__________
Voltage & current cal verified|____________________________|__________
MOT_THST_HOVER / FCNS.CF|____________________________|__________
PIDA vertical stability (no bounce)|____________________________|__________
VIBE max / Clip / DSF.Dp = 0|____________________________|__________
Motors F/R, L/R, max PWM < 1750|____________________________|__________
GPS / MAG 0 / EKF4 peaks|____________________________|__________
Flight time / charger mAh returned|____________________________|__________""",
    [0.40, 0.42, 0.18],
)
h("Decision")
para("[    ] Hold       [    ] Repeat phase ______       [    ] Accept tested configuration only")
para("Reviewer signature: ____________________________     Date: ___________________")

# ==================== 12 TRACEABILITY ====================
page("12   /   TRACEABILITY", "Evidence and technical references")
h("Original DataFlash recordings (Logs 18–24)")
para(
    "log_18_2026-12-13-09-35-34.bin   •   log_19_2026-12-13-10-06-38.bin   •   log_20_2026-12-19-09-58-58.bin\n"
    "log_21_2026-12-20-08-58-04.bin   •   log_22_2026-12-20-09-36-52.bin   •   log_23_2026-12-20-10-05-20.bin\n"
    "log_24_2026-12-20-12-29-00.bin\n"
    "All seven decode to the final byte with no corrupt spans; Logs 21 and 23 end in one truncated record (16 and 38 bytes).",
    9.5,
    ink,
    True,
)
h("Companion CSV files • included in the Rev 1.4 evidence archive")
for f_path, arr in zip(files, data):
    para(f"{f_path.name}    /    {len(arr):,} rows", 9.5, teal, True)
para(
    "CSV files are unchanged from Revision 1.3. Battery CSV voltage and current columns were re-checked against raw BAT[0] for all seven logs; interpolated navigation columns were not re-checked. "
    "Navigation CSV omits geographic coordinates.",
    9,
    gray,
)

h("Independent audit scripts • audit/")
para(
    "dfdec.py (decoder)   •   inventory.py   •   manual_tables.py   •   extra_checks.py   •   gyro_notch_fft.py   •   vibration_peak_vs_notch.py   •   run_all.py   •   audit_results.txt",
    9.5,
    teal,
    True,
)
para(
    "Every corrected figure in this revision is reproduced by run_all.py from the original .bin files; audit_results.txt is its actual output. "
    "Not re-verified in this revision: Log 18 detail, the Rev 1.3 “85–97% Roll D noise” figure, and the payload planning table (model only). "
    "Revision 1.4 supersedes Revision 1.3. No aircraft parameters or flight logs were modified.",
    9,
    gray,
)

d.save(out)
rd = Document(out)
assert len(rd.inline_shapes) == 1
assert len([p for p in rd.paragraphs if p.style.name == "Heading 1"]) == 12

bundle = base / "Quiver_Rev_1.4_Manual_and_Evidence.zip"
with ZipFile(bundle, "w", ZIP_DEFLATED) as z:
    for path in [out, *files, Path(__file__)]:
        z.write(path, path.name)
    for path in sorted((base / "audit").iterdir()):
        if path.is_file():
            z.write(path, "audit/" + path.name)
with ZipFile(bundle) as z:
    assert z.testzip() is None
    print("ZIP contents:", z.namelist())
print(f"Saved: {out} | tables={len(rd.tables)} | size={out.stat().st_size:,} bytes")
