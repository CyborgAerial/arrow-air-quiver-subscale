# Quiver subscale — Fusion 360 handoff

This folder is the transfer pack for the chat that started 2026-10-01.
The other computer only needs this folder plus Autodesk Fusion 360.
It does not need the Hermes chat, and it must not edit the clone.

Clone (read-only, not in this pack): `C:\Users\bon3z\project-quiver`

## What is locked

- Scale **2/3** (filename token `0.667`). Set by 20 mm tube / 30 mm arm tube.
- Arms stay **20 mm OD × 240 mm**, with 20 mm folding clamps. Do not reopen 0.75.
- Plates **300 × 300 → 200 × 200 mm** in X and Y only.
- Thickness is **not** scaled. 1111 and 1112 are **2 mm G10** (the STEP is 1 mm; thicken them). 1113 stays **4 mm aluminum**. *(As built, December 2026: 1113 was cut from **2 mm G10** like the other two plates — see the [bill of materials](../../bom/README.md). The 4 mm steps below record the original plan.)*
- Fasteners stay **M3**. Do not scale hole diameters.
- Hinge (GN 237-30-30), latch, and quick-release pockets stay at **full-size pitch**. Those parts have no 2/3 twin. A uniform Scale shrinks those holes. Do not use one.
- Do not scale COTS: 20 mm clamps (1411 class), 20 mm gear adapters (1330), latches, QR plates, anything in the 3000-series equipment BOM.
- Motor is on standby. Do not draw a BrotherHobby bolt pattern until the model number is given. Do not scale an X6 plate onto this frame.
- Props are 12-inch tri-blades. They clear at 2/3 (~80 mm gap on a 544 mm diagonal). Do not shrink the frame for them.

## What the viewing meshes got wrong

Already in `..\3DP File\`:

| File | What it is |
|---|---|
| `2411_main_enclosure_scale0.667.stl` | Uniform 2/3 of the shell, including walls and hinge/latch pockets. Viewing only. Not a print. |
| `1111_upper_plate_scale0.667_noholes.stl` | Outline only, 200×200×1.00. No holes. Thickness not raised to 2 mm. |
| `1112_mid_plate_scale0.667_noholes.stl` | Outline only, 200×200×1.00. No holes. |
| `1113_lower_plate_scale0.667_noholes.stl` | Outline only, 200×200×4.00. No holes. |

Those plate STLs were a Bambu Studio preview. Fusion is the path that keeps the holes.

## Shop (do not re-derive)

- Bambu X1C: 256 mm cube, PETG-CF, 6 walls. 200 mm plates fit. The scaled enclosure is 220.1 × 212.8 × 60.7 mm (~36 mm spare).
- Genmitsu 4040 Pro Max: travel 400 × 400 × 78 mm. Usable XY about 380 mm after clamps. 200 mm plates fit. 2 mm G10 is the 4040 job. 4 mm aluminum is slow (shallow DOC, aluminum bits, lube) but it fits.
- Do not laser G10. Dry carbide, extraction, respirator.
- Beams and battery walls (1211, 1221) are laser-cut tube, not 4040 sheet jobs, even after scaling.

## On the Fusion computer

1. Copy this whole `Fusion360` folder onto that machine. Leave it outside any clone of the repo.
2. Install Fusion 360. Confirm **Scripts and Add-Ins** can see a folder you pick (Utilities panel, or Shift+S).
3. File → Open each file in `source-step\` (1111, 1112, 1113). Confirm the document unit is millimeters. These STEP files are millimeters.
4. Outline scale, once per plate. Optional script: Utilities → Scripts and Add-Ins (Shift+S) → add `scripts\`, run `quiver_plate_xy_scale`. It refuses unless the document is 1111, 1112, or 1113, and it refuses unless you first switch to Direct Modeling (browser → right-click the top component → Do not capture Design History). It copies the solid into the root and scales **X = 2/3, Y = 2/3, Z = 1** about the plate center. Thickness and hole diameters are not fixed by the script.
5. If the script's MoveFeature rejects the transform, do it by hand: Solid → Modify → Scale → Nonuniform → X `2/3`, Y `2/3`, Z `1`, point at the plate center. Do not uniform-scale.
6. The message box (or Measure) must read about **200 × 200**, with thickness still **1.00 / 1.00 / 4.00**. Hole diameters shrank. Restore them by hand — see the table below. A per-hole Offset script fails on a few hundred holes, and many holes are fillet chains rather than one cylinder.
7. After the XY scale, fastener holes sit at 1.667, 2.133, 2.800, 3.000, 3.333, 4.000 mm. Select one diameter's cylindrical faces (Selection Filters → Faces) and Press/Pull the diameter back to the source value in the table. Position stays at 2/3.
8. Thickness, by hand: 1111 and 1112, Press/Pull one broad face by **+1 mm** so the plate is **2 mm**. Leave 1113 at **4 mm**.
9. Check before export: outline 200 × 200, thickness 2 / 2 / 4, a 3.2 mm hole still 3.2 mm. Export STEP (and STL if you want a shop mesh) into a new `output\` folder. Do not write those files back into the clone.

### Hole diameters to restore by hand

Measured from the source STEP circles, full size, in mm:

| Plate | Diameters present | Leave alone (not a fastener hole) |
|---|---|---|
| 1111 | 2.50, 3.20, 4.20, 4.50, 6.00 | — |
| 1112 | 3.20, 4.20, 4.50, 6.00 | — |
| 1113 | 2.50, 3.20, 4.20, 4.50, 5.00, 6.00 | 15, 16, 18, 22, 30, 32, 34 (lightening / access) |

2.50, 3.20, 4.20, 4.50, 5.00, and 6.00 go back to the source diameter after the scale. The large 1113 bores are not in that list — they scale to 2/3 with the plate. If one of those large bores is actually a COTS pocket (GN 237, latch, QR), do not scale it; place it at full-size pitch by hand. Do not guess which bore that is from this pack.

Corner radii scale with the outline. That is intended.

## Do not do

- Do not uniform-scale (that shrinks thickness and every hole).
- Do not run the script on 1211, 1221, or 2411. Those are not in this pack. 2411 has no STEP here — only an STL, and the viewing mesh is already exported.
- Do not thicken 1113, and do not leave 1111/1112 at the STEP's 1 mm.
- Do not modify `C:\Users\bon3z\project-quiver`.

## Still open when you get back

- BrotherHobby model number, then the outer-tube mount (bolt circle + 20 mm bore).
- Whether any large 1113 bore is a COTS pocket that must stay full size.
- Hinge, latch, and QR pockets: full-size pitch on the 200 mm plate, as a later feature, not as a scaled hole.
