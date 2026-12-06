#!/usr/bin/env python3
"""Quiver 1111 G10 CNC instructions for Genmitsu 4040 Pro Max."""

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

OUT = r"C:\Users\bon3z\OneDrive\Builds\Arrow Air Quiver Subscale\Fusion360\Quiver_1111_G10_CNC_4040_Pro_Max.docx"

BLUE = RGBColor(0x1B, 0x3A, 0x5C)
GRAY = RGBColor(0x55, 0x55, 0x55)
RED = RGBColor(0x8B, 0x1A, 0x1A)
AMBER = RGBColor(0x8A, 0x5A, 0x00)

doc = Document()
for section in doc.sections:
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.85)
    section.bottom_margin = Inches(0.7)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)
    footer = section.footer
    footer.is_linked_to_previous = False
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Quiver subscale 1111  |  Genmitsu 4040 Pro Max  |  Rev A  |  2026-10-02")
    r.font.size = Pt(8)
    r.font.color.rgb = GRAY
    r.font.name = "Calibri"


def shade_cell(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    shd.set(qn("w:val"), "clear")
    tcPr.append(shd)


def set_cell_border(cell):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement("w:%s" % edge)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "BFBFBF")
        tcBorders.append(el)
    tcPr.append(tcBorders)


def cell_text(cell, text, bold=False, sz=9, color=None, align=None):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    if align:
        p.alignment = align
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(sz)
    r.font.name = "Calibri"
    if color:
        r.font.color.rgb = color
    set_cell_border(cell)


def set_col_widths(table, widths):
    table.autofit = False
    for row in table.rows:
        for i, w in enumerate(widths):
            if i < len(row.cells):
                row.cells[i].width = Inches(w)


def header_row(table, headers, widths):
    for j, h in enumerate(headers):
        cell_text(table.rows[0].cells[j], h, True, 9, RGBColor(0xFF, 0xFF, 0xFF))
        shade_cell(table.rows[0].cells[j], "1B3A5C")
    set_col_widths(table, widths)


def add_heading_colored(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = BLUE
        run.font.name = "Calibri"
    return h


def add_para(text, *, size=10.5, bold=False, color=None, space_after=8):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.font.name = "Calibri"
    r.bold = bold
    if color:
        r.font.color.rgb = color
    return p


def add_bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    if bold_prefix:
        r = p.add_run(bold_prefix)
        r.bold = True
        r.font.size = Pt(10.5)
        r.font.name = "Calibri"
        r = p.add_run(text)
        r.font.size = Pt(10.5)
        r.font.name = "Calibri"
    else:
        r = p.add_run(text)
        r.font.size = Pt(10.5)
        r.font.name = "Calibri"
    return p


# --- Title ---
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("QUIVER SUBSCALE")
r.bold = True
r.font.size = Pt(12)
r.font.color.rgb = GRAY
r.font.name = "Calibri"

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(4)
r = p.add_run("1111 Upper Plate — CNC Cut Instructions")
r.bold = True
r.font.size = Pt(22)
r.font.color.rgb = BLUE
r.font.name = "Calibri"

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Genmitsu 4040 Pro Max  ·  2 mm G10 fiberglass  ·  GRBL")
r.font.size = Pt(12)
r.font.color.rgb = GRAY
r.font.name = "Calibri"

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Rev A  ·  2026-10-02  ·  Measured from the live Fusion body after XY 2/3 scale and +1 mm thicken")
r.font.size = Pt(9)
r.font.color.rgb = GRAY
r.font.name = "Calibri"

# Warning callout
warn = doc.add_table(rows=1, cols=1)
warn.alignment = WD_TABLE_ALIGNMENT.CENTER
c = warn.rows[0].cells[0]
c.text = ""
p = c.paragraphs[0]
r = p.add_run("DO NOT CAM THIS BODY YET. ")
r.bold = True
r.font.size = Pt(10)
r.font.color.rgb = RED
r.font.name = "Calibri"
r = p.add_run(
    "The open 1111 design is 200 × 200 × 2 mm G10, but fastener holes still sit at 2/3 of source diameter. "
    "Restore those holes in Fusion (or set finished diameters in CAM) before you generate toolpaths. "
    "A uniform scale is still forbidden. Do not laser G10."
)
r.font.size = Pt(10)
r.font.name = "Calibri"
shade_cell(c, "F8E6E6")
set_cell_border(c)
set_col_widths(warn, [7.0])
doc.add_paragraph()

# --- 1 Job card ---
add_heading_colored("1. Job card", 1)
t = doc.add_table(rows=1, cols=2)
header_row(t, ["Item", "Value"], [2.4, 4.6])
rows = [
    ("Part", "1111 upper plate (Quiver subscale, filename token 0.667)"),
    ("Machine", "Genmitsu 4040 Pro Max — GRBL, 32-bit, TB67S109, NEMA17"),
    ("Envelope (rated)", "400 × 400 × 78 mm work area; 100 mm Z pass height; ±0.1 mm running accuracy"),
    ("Usable XY", "~380 × 380 mm after clamps (pack figure). 200 mm plate fits with margin."),
    ("Spindle", "710 W digital trimmer, 65 mm mount, 6,500–30,000 RPM"),
    ("Collets in the box", "ER11 3.175 mm (1/8 in) and ER11 4 mm"),
    ("Max feed (machine)", "2,000 mm/min — do not program that on G10"),
    ("Control", "GRBL sender (gSender / Candle). USB. Optional CTL4040 offline controller."),
    ("Material", "NEMA G10 glass-epoxy sheet, 2.00 mm. Fusion material is a renamed FR4 copy."),
    ("Finished outline", "200.00 × 200.00 mm, corner radii 3.33 mm (12 arcs + 12 straight edges)"),
    ("Finished thickness", "2.00 mm (STEP was 1 mm; OffsetFaces +1 mm already applied)"),
    ("Fusion origin", "Plate center. B-box X/Y −100 to +100 mm. Top face is +Z."),
    ("WCS", "G54 XY at plate center (stock center). Z0 = top of G10. G21 mm, G90, G17, G94."),
    ("Through-cut", "Program Z −2.20 mm (0.20 mm into spoilboard)"),
    ("This document is not", "G-code. CAM the restored STEP. 1112 is the same recipe; 1113 is 4 mm aluminum."),
]
for i, (a, b) in enumerate(rows):
    row = t.add_row()
    cell_text(row.cells[0], a, True, 9)
    cell_text(row.cells[1], b, False, 9)
    if i % 2:
        shade_cell(row.cells[0], "F4F7FA")
        shade_cell(row.cells[1], "F4F7FA")
set_col_widths(t, [2.4, 4.6])
doc.add_paragraph()

# --- 2 Before you CAM ---
add_heading_colored("2. Before you CAM — restore fastener holes", 1)
add_para(
    "Live Fusion measurement on 2026-10-02, after Scale1 (X=2/3, Y=2/3, Z=1) and OffsetFaces1 (+1 mm). "
    "80 unique cylindrical holes. Pack restore list for 1111 is 2.50, 3.20, 4.20, 4.50, 6.00 mm at source. "
    "Position stays at 2/3. Only diameter comes back."
)

t = doc.add_table(rows=1, cols=5)
header_row(
    t,
    ["Now (mm)", "Count", "Implied source (×1.5)", "Action", "Notes"],
    [1.15, 0.8, 1.6, 1.7, 1.75],
)
hole_rows = [
    ("2.133", "2", "3.20", "RESTORE to 3.20", "M3 clearance. In the pack table."),
    ("2.800", "17", "4.20", "RESTORE to 4.20", "In the pack table."),
    ("2.000", "24", "3.00", "Leave 3.00 unless you know it", "Not in the 1111 restore list."),
    ("2.667", "5", "4.00", "Leave 4.00 unless you know it", "Not in the 1111 restore list."),
    ("6.667", "12", "10.00", "Scale with plate", "Not a listed fastener."),
    ("7.219", "8", "10.83", "Scale with plate", "Fillet/chain likely."),
    ("8.667", "8", "13.00", "Scale with plate", "Not a listed fastener."),
    ("13.333", "4", "20.00", "Scale with plate", "20 mm tube class. Arms stay 20 mm OD."),
]
for i, rowv in enumerate(hole_rows):
    row = t.add_row()
    for j, val in enumerate(rowv):
        bold = j == 3 and val.startswith("RESTORE")
        col = RED if bold else None
        cell_text(row.cells[j], val, bold, 8, col)
    if i % 2:
        for cell in row.cells:
            shade_cell(cell, "F4F7FA")
set_col_widths(t, [1.15, 0.8, 1.6, 1.7, 1.75])
doc.add_paragraph()

add_para(
    "Source diameters 2.50, 4.50, and 6.00 mm from the pack table are not present as cylinders on this body "
    "(expected scaled sizes 1.667 / 3.000 / 4.000 mm). They are likely fillet chains, already a different size, "
    "or never in this STEP. Do not invent them. After restore, a 3.2 mm hole must still measure 3.2 mm."
)
add_bullet("Fusion: Selection Filters → Faces → cylindrical faces of one diameter → Press/Pull back to source.")
add_bullet("Or set finished hole diameters in Manufacture / your CAM instead of editing the solid.")
add_bullet("Do not uniform-scale. Do not run this job on 1211, 1221, or 2411. Those are not 4040 sheet jobs.")
add_bullet("Export STEP (and STL if you want a shop mesh) into a new output folder. Do not write back into project-quiver.")

# --- 3 Safety ---
add_heading_colored("3. Safety — G10 is not wood", 1)
add_para(
    "Glass-epoxy dust is respirable glass fibre, not sawdust. OSHA PNOR limits are 15 mg/m³ total / 5 mg/m³ respirable. "
    "A 4040 cutting G10 dry with no extraction will exceed that at the operator."
)
add_bullet("P100 or N95+ respirator, sealed eye protection, long sleeves. Vacuum the machine after, not sweep.")
add_bullet("Cut dry. No flood, no mist, no wipe-on oil. Coolant changes dielectric properties and makes a glass sludge.")
add_bullet("Do not blow the table off with compressed air. Glass grit in the 4040 linear rails and lead-screw nuts is a later accuracy failure.")
add_bullet("Extraction at the cutter. 4040-PRO MAX takes a Φ65–69 mm dust shoe (38 mm hose). Shop vac with a fine filter is the minimum.")
add_bullet("Do not laser G10. Heat chars the resin and wrecks the edge. This is a 4040 carbide job only.")
add_bullet("E-stop within reach. Air-cut the file first with Z raised 5 mm.")

# --- 4 Stock and hold-down ---
add_heading_colored("4. Stock and hold-down", 1)
add_para(
    "Rated travel is 400 × 400 mm. Clamps eat the edges; treat usable XY as ~380 mm. "
    "A 200 mm plate is not a fit problem. Clamps on the finished outline are."
)
t = doc.add_table(rows=1, cols=2)
header_row(t, ["Item", "Spec"], [2.4, 4.6])
stock = [
    ("Sheet", "2 mm G10 / Garolite / FR4 sheet, flat, no film that the bit will weld"),
    ("Blank size", "≥ 230 × 230 mm. 250 × 250 mm is easier to clamp. Thickness 2.00 ± 0.1 mm."),
    ("Spoilboard", "Sacrificial MDF on the T-track hybrid bed. You will cut 0.20 mm into it."),
    ("Hold-down", "Four T-track clamps on the blank overhang, outside the 200 mm outline plus 8 mm tool radius / tabs."),
    ("Tabs", "Four outline tabs, 8 mm wide × 0.6 mm thick, at mid-sides, clear of corner radii."),
    ("Double-sided tape", "Optional under the plate in addition to clamps. Not instead of clamps."),
    ("Keep-out", "No clamp, probe wire, or dust-shoe collision inside X/Y ±110 mm from center."),
]
for i, (a, b) in enumerate(stock):
    row = t.add_row()
    cell_text(row.cells[0], a, True, 9)
    cell_text(row.cells[1], b, False, 9)
    if i % 2:
        shade_cell(row.cells[0], "F4F7FA")
        shade_cell(row.cells[1], "F4F7FA")
set_col_widths(t, [2.4, 4.6])
doc.add_paragraph()

# --- 5 Setup ---
add_heading_colored("5. Machine setup", 1)
add_para("Order of operations on the 4040. Do not skip the air cut.")
for i, step in enumerate(
    [
        "Power on. Home all axes ($H / Homing). Confirm soft limits match 400 × 400 × 78 mm.",
        "Mount the 1/8 in (3.175 mm) ER11 collet. Pull the tool up short — 2 mm bits snap if stick-out is long. 12–15 mm stick-out is enough for 2 mm stock.",
        "Install T1. Tighten the collet nut. Spin by hand. No runout you can see.",
        "Put the G10 blank on the spoilboard, clamps on the overhang, tabs accounted for in CAM.",
        "XY zero: G54 at the center of the blank (same as Fusion plate center). Jog to center, or mark diagonals.",
        "Z zero: LED Z-probe on top of the G10, not on the spoilboard. Confirm Z0 with a paper slip after the probe.",
        "Set spindle RPM on the 710 W digital trimmer to 18,000. GRBL S-word does not drive this trimmer unless you have a PWM/relay mod — dial it by hand and still put S18000 in the file so the sender waits.",
        "Dust shoe on. Vac on. Respirator on.",
        "Load GRBL. G21 G90 G17 G94 G54. Air-cut at Z+5. Watch clamps, shoe, and probe cable.",
        "Run for real. Do not slow feed with the override if the cut turns to powder — that rubs the carbide. Reduce DOC instead, or raise feed slightly.",
    ],
    1,
):
    p = doc.add_paragraph(style="List Number")
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(step)
    r.font.size = Pt(10.5)
    r.font.name = "Calibri"

# --- 6 Tools and speeds ---
add_heading_colored("6. Tools, feeds, speeds", 1)
add_para(
    "These numbers are the ones already proven on this same 4040 Pro Max cutting 2 mm G10 (Genesis plates): "
    "2 mm single-flute carbide, 18,000 RPM, 600 mm/min XY, 150 mm/min Z, 0.5 mm DOC. "
    "Industrial G10 charts (12–18k RPM, 60–120 IPM) are for rigid routers. This machine is NEMA17 with a mixed lead-screw / rail stack. Stay on the Genesis recipe."
)

t = doc.add_table(rows=1, cols=6)
header_row(
    t,
    ["Tool", "Ø / shank", "Use", "S (RPM)", "F XY / Z (mm/min)", "DOC"],
    [0.7, 1.15, 1.7, 0.9, 1.5, 1.05],
)
tools = [
    ("T1", "2.0 mm / ER11 3.175", "Holes > 2.0 mm, pockets, outline", "18,000", "600 / 150", "0.50 mm × 4, then −2.20 through"),
    ("T2", "1.5 mm carbide drill", "Holes ≤ 2.0 mm (24× Ø2.0 as-modeled)", "14,000", "Peck 80 / 80", "0.4 mm peck, through −2.20"),
    ("T3 optional", "3.175 mm 1-flute", "Outline only, if T1 chips", "16,000", "500 / 120", "0.50 mm × 4, then −2.20"),
]
for i, rowv in enumerate(tools):
    row = t.add_row()
    for j, val in enumerate(rowv):
        cell_text(row.cells[j], val, j == 0, 8)
    if i % 2:
        for cell in row.cells:
            shade_cell(cell, "F4F7FA")
set_col_widths(t, [0.7, 1.15, 1.7, 0.9, 1.5, 1.05])
doc.add_paragraph()

add_bullet("Solid carbide, single-flute upcut or a PCB diamond-coated bit. HSS and wood spirals die in minutes and then cut oversize holes.")
add_bullet("Climb mill. Helical or ramp entry on every hole and pocket. No straight plunge.")
add_bullet("Fine powder = feed too low (rubbing). Raise feed a little or drop DOC. Do not dwell.")
add_bullet("Chip load check for T1, 1 flute: 600 mm/min ÷ 18,000 rev/min = 0.033 mm/tooth. That is conservative on purpose.")
add_bullet("Alternate file that also ran on this machine: S16000, plunge F100, cut F500, depths −0.5 / −1.0 / −1.5 / −2.0 / −2.2. Use that if 600 mm/min chatters.")
add_bullet("Max machine feed 2,000 mm/min is a rapids ceiling, not a G10 feed.")

# --- 7 Toolpath order ---
add_heading_colored("7. Toolpath order", 1)
add_para("Inside features first, outline last. Tabs on the outline only.")
t = doc.add_table(rows=1, cols=3)
header_row(t, ["#", "Op", "Detail"], [0.5, 2.0, 4.5])
ops = [
    ("1", "Spot / peck T2", "Only if you leave the 24× Ø2.0 holes at 2.0 mm. Peck. Retract to +2 mm between pecks so flutes clear glass dust."),
    ("2", "Helical mill T1", "All holes and inner loops larger than 2.0 mm. After restore: Ø3.20 (2 holes) and Ø4.20 (17 holes) are T1. Also mill the scaled 4 / 6.67 / 7.22 / 8.67 / 13.33 mm openings."),
    ("3", "Inner 4-edge loops", "Four non-round inner loops on the top face — treat as pockets, same DOC schedule, climb, ramp in."),
    ("4", "Outline T1", "Outside compensation. 200 × 200 mm, R3.33 corners. Four tabs. Four 0.5 mm passes + through to −2.20 mm."),
    ("5", "Break tabs", "Deburr with a diamond card or new carbide scraper. Do not sand G10 dry without a respirator."),
]
for i, rowv in enumerate(ops):
    row = t.add_row()
    for j, val in enumerate(rowv):
        cell_text(row.cells[j], val, j == 0, 8)
    if i % 2:
        for cell in row.cells:
            shade_cell(cell, "F4F7FA")
set_col_widths(t, [0.5, 2.0, 4.5])
doc.add_paragraph()

add_para(
    "A 2.0 mm end mill cannot mill a 2.0 mm hole — that is a drill (T2) or a restored 3.0 mm hole milled with T1. "
    "After restoring 3.20 and 4.20, T1 helical interpolation is the right op (same pattern as the Genesis 3.0 mm standoff holes)."
)

# --- 8 CAM / Fusion Manufacture ---
add_heading_colored("8. CAM settings (Fusion Manufacture or equivalent)", 1)
t = doc.add_table(rows=1, cols=2)
header_row(t, ["Setting", "Value"], [2.6, 4.4])
cam = [
    ("Post", "GRBL / grbl.cps. Millimeters. G54. No tool-length macros the 4040 cannot run."),
    ("WCS", "X0 Y0 = body center. Z0 = top face. Match the Fusion model."),
    ("Stock", "2.00 mm thick, ≥ 230 × 230, centered on the body."),
    ("Heights", "Clearance +5 mm, retract +2 mm, feed height +1 mm, top 0, bottom −2.20 mm."),
    ("Compensation", "Holes/windows inside; outline outside. Cutter radius 1.00 mm for T1."),
    ("Lead-in", "Helical diameter = hole − 0.2 mm, pitch 0.5 mm, or 2 mm ramp on outline."),
    ("Coolant word", "M9 / off. Do not post M8."),
    ("Spindle", "M3 S18000 plus G4 P3 dwell so the trimmer is up to speed. Dial the trimmer to 18k by hand."),
    ("Soft limits", "Keep all motion inside X 10–390, Y 10–390 mm in machine space after you set G54."),
]
for i, (a, b) in enumerate(cam):
    row = t.add_row()
    cell_text(row.cells[0], a, True, 9)
    cell_text(row.cells[1], b, False, 9)
    if i % 2:
        shade_cell(row.cells[0], "F4F7FA")
        shade_cell(row.cells[1], "F4F7FA")
set_col_widths(t, [2.6, 4.4])
doc.add_paragraph()

# --- 9 Inspection ---
add_heading_colored("9. Inspection before you pull it off the bed", 1)
t = doc.add_table(rows=1, cols=3)
header_row(t, ["Check", "Target", "Fail if"], [2.2, 2.4, 2.4])
insp = [
    ("Outline X × Y", "200.0 × 200.0 mm ± 0.2", "≥ 201 or ≤ 199 — tool wear or wrong scale"),
    ("Thickness", "2.00 mm (stock, not cut)", "You did not machine thickness; reject bad sheet"),
    ("M3 hole (restored)", "3.20 mm, M3 screw free-fits", "Still ~2.13 mm — you CAM’d the scaled body"),
    ("4.20 mm holes", "4.20 mm", "Still ~2.80 mm — same failure"),
    ("20 mm-class bore", "~13.3 mm (scaled)", "Restored to 20 mm by mistake"),
    ("Edge", "Light fiber, no delam > 0.5 mm", "White crushed glass = dull bit or plunge"),
    ("Tabs", "Four, removable without bending the plate", "Plate rings or lifts mid-cut — stop"),
]
for i, rowv in enumerate(insp):
    row = t.add_row()
    for j, val in enumerate(rowv):
        cell_text(row.cells[j], val, j == 0, 8)
    if i % 2:
        for cell in row.cells:
            shade_cell(cell, "F4F7FA")
set_col_widths(t, [2.2, 2.4, 2.4])
doc.add_paragraph()

# --- 10 Do not ---
add_heading_colored("10. Do not", 1)
add_bullet("Do not uniform-scale the model or the CAM stock to “get thickness.” Thickness is already 2 mm.")
add_bullet("Do not mill 1113 (4 mm aluminum) with this G10 recipe. Aluminum: shallow DOC, aluminum-specific carbide, lube, slow. It fits the 4040 but it is a different job.")
add_bullet("Do not mill 1112 until that plate is also XY-scaled and thickened the same way.")
add_bullet("Do not put hinge / latch / QR pockets at 2/3 pitch. Those stay full-size and are a later feature.")
add_bullet("Do not drill a BrotherHobby pattern. Motor is on standby.")
add_bullet("Do not cut 1211 / 1221 tubes on the 4040. Laser-cut tube, not sheet.")

# --- 11 Header block ---
add_heading_colored("11. Suggested G-code header (not a program)", 1)
add_para("Paste as comments at the top of the posted file. This is not toolpath.")
code = doc.add_paragraph()
code.paragraph_format.space_before = Pt(4)
code.paragraph_format.space_after = Pt(8)
run = code.add_run(
    "; Quiver 1111 upper plate  200 x 200 x 2 mm G10\n"
    "; Machine : Genmitsu 4040 Pro Max  GRBL\n"
    "; Tool    : T1 2.0 mm 1-flute carbide  ER11 3.175  (T2 1.5 mm drill if Ø<=2.0 remain)\n"
    "; S18000  F600 XY  F150 Z  DOC 0.50 mm x 4  through Z-2.20\n"
    "; WCS     : G54 center of stock, Z0 top of G10\n"
    "; Restore 3.20 and 4.20 mm holes BEFORE posting. Dry cut. Extraction + P100.\n"
    "G90 G21 G17 G94 G54\n"
    "G40 G49 G80\n"
    "G0 Z5.000\n"
    "M3 S18000\n"
    "G4 P3"
)
run.font.name = "Consolas"
run.font.size = Pt(9)

add_heading_colored("12. Still open", 1)
add_bullet("Restore 3.20 and 4.20 mm holes on this Fusion body, then export STEP to an output folder.")
add_bullet("Confirm whether the 24× Ø3.00 (as-modeled Ø2.00) holes should stay 3.00 or become 4.50 from the pack table.")
add_bullet("1112: same 2 mm G10 recipe after its own XY scale + thicken.")
add_bullet("1113: 4 mm aluminum, different tools and DOC, same 4040 envelope.")

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("— End of document —")
r.bold = True
r.font.size = Pt(11)
r.font.color.rgb = GRAY
r.font.name = "Calibri"

doc.save(OUT)
print(OUT)
