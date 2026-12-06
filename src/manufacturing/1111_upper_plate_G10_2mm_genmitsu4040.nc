; ================================================================
; Quiver subscale — 1111 upper plate
; Genmitsu 4040 Pro Max / GRBL
; Rev A  2026-10-02
; ================================================================
; Machine  : Genmitsu 4040 Pro Max
;            400 x 400 x 78 mm, 710 W trimmer 6500-30000 RPM
;            ER11 3.175 mm and 4 mm collets, GRBL 32-bit
; Material : 2.00 mm G10 fiberglass (NEMA G10 / Garolite)
;            Fusion body after XY 2/3 scale + OffsetFaces +1 mm
; Outline  : 200.00 x 200.00 mm, corner R 3.33 mm
; Tool T1  : 2.0 mm 1-flute carbide, ER11 3.175, stick-out 12-15 mm
; Tool T2  : 1.5 mm carbide drill (holes <= 2.0 mm only)
; Spindle  : 18000 RPM — DIAL THE TRIMMER BY HAND (S-word may not drive it)
; Feed XY  : 600 mm/min
; Feed Z   : 150 mm/min
; DOC/pass : 0.50 mm x 4, through Z-2.20 (0.20 mm into spoilboard)
; Alt if chatter: S16000  plunge F100  cut F500  same DOC ladder
;
; WCS: G54 XY = CENTER of stock (Fusion plate center, bbox +/-100 mm)
;      Z0 = TOP of G10, not spoilboard. G21 mm, G90, G17, G94.
; Stock: >= 230 x 230 mm G10, 250 x 250 easier to clamp. Tabs 8 x 0.6 mm.
; Usable XY after clamps ~380 mm. 200 mm plate fits.
;
; SAFETY
;   G10 dust is respirable glass fibre. P100/N95+, extraction at cutter.
;   Cut DRY. No flood, no mist, no air-blast on the rails.
;   Do not laser G10. E-stop in reach. Air-cut at Z+5 first.
;
; DO NOT RUN THIS FILE AS A CUT.
; This is the shop card in .nc form. No toolpath. CAM the restored STEP.
;
; HOLES — live Fusion 2026-10-02, 80 cylinders. Position already at 2/3.
; Restore diameter only before CAM:
;   2 x  2.133 mm  ->  RESTORE 3.20 mm   (M3 clearance)
;  17 x  2.800 mm  ->  RESTORE 4.20 mm
;  24 x  2.000 mm  ->  leave 3.00 mm unless you know otherwise (T2 if left at 2.0)
;   5 x  2.667 mm  ->  leave 4.00 mm unless you know otherwise
;  12 x  6.667 mm  ->  scale with plate
;   8 x  7.219 mm  ->  scale with plate
;   8 x  8.667 mm  ->  scale with plate
;   4 x 13.333 mm  ->  scale with plate (20 mm tube class; arms stay 20 mm OD)
; Pack 2.50 / 4.50 / 6.00 mm not present as cylinders on this body. Do not invent them.
;
; TOOLPATH ORDER (when you CAM)
;   1  T2 peck  only if Ø2.0 holes stay 2.0
;   2  T1 helical mill  all holes/windows > 2.0 mm (climb, no plunge)
;   3  T1 inner 4-edge loops as pockets
;   4  T1 outline outside-comp, 4 tabs, 4 x 0.5 mm then Z-2.20
;   5  break tabs, diamond-card deburr, respirator on
;
; CAM
;   Post GRBL mm G54. Clearance +5, retract +2, feed +1, bottom -2.20
;   Compensation: holes inside, outline outside, T1 radius 1.00 mm
;   M9 only. No M8. Helical/ramp entry. Climb.
;
; INSPECT
;   Outline 200.0 x 200.0 +/- 0.2 mm
;   M3 hole must measure 3.20 not ~2.13 (scaled body if it does)
;   4.20 must measure 4.20 not ~2.80
;   13.3 mm bores stay scaled — do not restore to 20 mm
;
; NOT THIS JOB
;   1112 same G10 recipe after its own scale+thicken
;   1113 is 4 mm aluminum, different tools
;   1211 / 1221 / 2411 are not 4040 sheet jobs
;   No uniform scale. No BrotherHobby pattern. Hinge/latch/QR stay full-size pitch.
; ================================================================

G90
G21
G17
G94
G54
G40 G49 G80
G0 Z5.000

; End of shop card. No motion. Load the posted CAM file to cut.
M2
