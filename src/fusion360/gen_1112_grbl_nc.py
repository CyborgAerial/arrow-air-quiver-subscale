#!/usr/bin/env python3
"""Post GRBL .nc for Quiver 1112 on Genmitsu 4040 Pro Max from live Fusion dump."""
from __future__ import annotations

import math
from pathlib import Path

OUT = Path(
    r"C:\Users\bon3z\OneDrive\Builds\Arrow Air Quiver Subscale"
    r"\CNC\1112_middle_plate_G10_2mm_2mmBit_genmitsu4040.nc"
)

TOOL_D = 2.0
TOOL_R = TOOL_D / 2.0
F_XY = 600.0
F_Z = 150.0
S = 18000
CLEAR_Z = 5.0
RETRACT_Z = 2.0
DEPTHS = (-0.50, -1.00, -1.50, -2.00, -2.20)
TAB_Z = -1.40
TAB_HALF = 4.0
STEPOVER = 1.00
ARC_DS = 0.30
OX = 100.0
OY = 100.0


def sh_xy(p):
    return (p[0] + OX, p[1] + OY)


def sh_edge(e):
    out = dict(e)
    for k in ("sx", "ex", "cx"):
        if k in out:
            out[k] = out[k] + OX
    for k in ("sy", "ey", "cy"):
        if k in out:
            out[k] = out[k] + OY
    return out

HOLES_2 = []  # 24 corner-edge plunges omitted
HOLES_213 = [(-13.3333, 95.0), (0.0, 95.0), (13.3333, 95.0)]
HOLES_267 = [(-55.3333, -85.8), (55.3334, -85.8), (-34.5811, -63.1334), (34.5811, -63.1334)]
HOLES_28 = [
    (-60.6666, -96.0), (60.6667, -96.0), (-63.6396, -63.6396), (60.1017, -60.1017),
    (-90.0, -53.3334), (90.0, -53.3334), (-42.4264, -42.4264), (38.8885, -38.8885),
    (0.0, -34.6667), (-90.0, -26.6667), (90.0, -26.6667), (-21.2132, -21.2132),
    (17.6753, -17.6753), (-90.0, 0.0), (0.0, 0.0), (90.0, 0.0),
    (-17.6753, 17.6753), (21.2133, 21.2133), (-90.0, 26.6667), (90.0, 26.6667),
    (-38.8885, 38.8885), (42.4265, 42.4265), (-90.0, 53.3334), (90.0, 53.3334),
    (-60.1017, 60.1017), (63.6397, 63.6397),
]
HOLES_6 = [
    # Notch-edge pair omitted: (+/-60, -96.667) -> G54 (40, 3.33) and (160, 3.33)
    (-11.9526, -43.3334), (11.9526, -43.3334),
]

OUTLINE = [
    {"type": "Arc3D", "sx": 87.643, "sy": -99.0237, "ex": 85.286, "ey": -100.0001, "r": 3.3333, "cx": 85.286, "cy": -96.6667},
    {"type": "Line3D", "sx": 99.0237, "sy": -87.643, "ex": 87.643, "ey": -99.0237},
    {"type": "Arc3D", "sx": 100.0001, "sy": -85.286, "ex": 99.0237, "ey": -87.643, "r": 3.3333, "cx": 96.6667, "cy": -85.286},
    {"type": "Line3D", "sx": 100.0001, "sy": 85.286, "ex": 100.0001, "ey": -85.286},
    {"type": "Arc3D", "sx": 99.0237, "sy": 87.643, "ex": 100.0001, "ey": 85.286, "r": 3.3333, "cx": 96.6667, "cy": 85.286},
    {"type": "Line3D", "sx": 87.643, "sy": 99.0237, "ex": 99.0237, "ey": 87.643},
    {"type": "Arc3D", "sx": 85.286, "sy": 100.0001, "ex": 87.643, "ey": 99.0237, "r": 3.3333, "cx": 85.286, "cy": 96.6667},
    {"type": "Line3D", "sx": -85.286, "sy": 100.0001, "ex": 85.286, "ey": 100.0001},
    {"type": "Arc3D", "sx": -87.643, "sy": 99.0237, "ex": -85.286, "ey": 100.0001, "r": 3.3333, "cx": -85.286, "cy": 96.6667},
    {"type": "Line3D", "sx": -99.0237, "sy": 87.643, "ex": -87.643, "ey": 99.0237},
    {"type": "Arc3D", "sx": -100.0001, "sy": 85.286, "ex": -99.0237, "ey": 87.643, "r": 3.3333, "cx": -96.6667, "cy": 85.286},
    {"type": "Line3D", "sx": -100.0001, "sy": -85.286, "ex": -100.0001, "ey": 85.286},
    {"type": "Arc3D", "sx": -99.0237, "sy": -87.643, "ex": -100.0001, "ey": -85.286, "r": 3.3333, "cx": -96.6667, "cy": -85.286},
    {"type": "Line3D", "sx": -87.643, "sy": -99.0237, "ex": -99.0237, "ey": -87.643},
    {"type": "Arc3D", "sx": -85.286, "sy": -100.0001, "ex": -87.643, "ey": -99.0237, "r": 3.3333, "cx": -85.286, "cy": -96.6667},
    {"type": "Line3D", "sx": -59.9999, "sy": -100.0001, "ex": -85.286, "ey": -100.0001},
    {"type": "Arc3D", "sx": -56.6666, "sy": -96.6667, "ex": -59.9999, "ey": -100.0001, "r": 3.3333, "cx": -59.9999, "cy": -96.6667},
    {"type": "Line3D", "sx": -56.6666, "sy": -85.8, "ex": -56.6666, "ey": -96.6667},
    {"type": "Arc3D", "sx": -55.3333, "sy": -84.4667, "ex": -56.6666, "ey": -85.8, "r": 1.3333, "cx": -55.3333, "cy": -85.8},
    {"type": "Line3D", "sx": 55.3334, "sy": -84.4667, "ex": -55.3333, "ey": -84.4667},
    {"type": "Arc3D", "sx": 55.3334, "sy": -84.4667, "ex": 56.6667, "ey": -85.8, "r": 1.3333, "cx": 55.3334, "cy": -85.8},
    {"type": "Line3D", "sx": 56.6667, "sy": -85.8, "ex": 56.6667, "ey": -96.6667},
    {"type": "Arc3D", "sx": 60.0, "sy": -100.0001, "ex": 56.6667, "ey": -96.6667, "r": 3.3333, "cx": 60.0, "cy": -96.6667},
    {"type": "Line3D", "sx": 85.286, "sy": -100.0001, "ex": 60.0, "ey": -100.0001},
]

SLOTS = [
    [
        {"t": "Line3D", "sx": 85.6667, "sy": -18.0, "ex": 85.6667, "ey": -8.6666},
        {"t": "Arc3D", "sx": 85.6667, "sy": -8.6666, "ex": 94.3334, "ey": -8.6666, "r": 4.3333, "cx": 90.0, "cy": -8.6666},
        {"t": "Line3D", "sx": 94.3334, "sy": -8.6666, "ex": 94.3334, "ey": -18.0},
        {"t": "Arc3D", "sx": 94.3334, "sy": -18.0, "ex": 85.6667, "ey": -18.0, "r": 4.3333, "cx": 90.0, "cy": -18.0},
    ],
    [
        {"t": "Line3D", "sx": -85.6666, "sy": 18.0, "ex": -85.6666, "ey": 8.6667},
        {"t": "Arc3D", "sx": -85.6666, "sy": 8.6667, "ex": -94.3333, "ey": 8.6667, "r": 4.3333, "cx": -89.9999, "cy": 8.6667},
        {"t": "Line3D", "sx": -94.3333, "sy": 8.6667, "ex": -94.3333, "ey": 18.0},
        {"t": "Arc3D", "sx": -94.3333, "sy": 18.0, "ex": -85.6666, "ey": 18.0, "r": 4.3333, "cx": -89.9999, "cy": 18.0},
    ],
    [
        {"t": "Line3D", "sx": 85.6667, "sy": 8.6667, "ex": 85.6667, "ey": 18.0},
        {"t": "Arc3D", "sx": 85.6667, "sy": 18.0, "ex": 94.3334, "ey": 18.0, "r": 4.3333, "cx": 90.0, "cy": 18.0},
        {"t": "Line3D", "sx": 94.3334, "sy": 18.0, "ex": 94.3334, "ey": 8.6667},
        {"t": "Arc3D", "sx": 94.3334, "sy": 8.6667, "ex": 85.6667, "ey": 8.6667, "r": 4.3333, "cx": 90.0, "cy": 8.6667},
    ],
    [
        {"t": "Line3D", "sx": -94.3333, "sy": -17.9998, "ex": -94.3333, "ey": -8.6665},
        {"t": "Arc3D", "sx": -94.3333, "sy": -8.6665, "ex": -85.6666, "ey": -8.6665, "r": 4.3333, "cx": -90.0, "cy": -8.6665},
        {"t": "Line3D", "sx": -85.6666, "sy": -8.6665, "ex": -85.6666, "ey": -17.9999},
        {"t": "Arc3D", "sx": -85.6666, "sy": -17.9999, "ex": -94.3333, "ey": -17.9998, "r": 4.3333, "cx": -90.0, "cy": -17.9998},
    ],
    [
        {"t": "Line3D", "sx": -35.5239, "sy": -62.1906, "ex": -14.3097, "ey": -40.9763},
        {"t": "Arc3D", "sx": -11.9526, "sy": -40.0, "ex": -14.3097, "ey": -40.9763, "r": 3.3333, "cx": -11.9526, "cy": -43.3334},
        {"t": "Line3D", "sx": -11.9526, "sy": -40.0, "ex": 11.9526, "ey": -40.0},
        {"t": "Arc3D", "sx": 14.3097, "sy": -40.9763, "ex": 11.9526, "ey": -40.0, "r": 3.3333, "cx": 11.9526, "cy": -43.3334},
        {"t": "Line3D", "sx": 14.3097, "sy": -40.9763, "ex": 35.5239, "ey": -62.1906},
        {"t": "Arc3D", "sx": 34.5811, "sy": -64.4667, "ex": 35.5239, "ey": -62.1906, "r": 1.3333, "cx": 34.5811, "cy": -63.1334},
        {"t": "Line3D", "sx": -34.5811, "sy": -64.4667, "ex": 34.5811, "ey": -64.4667},
        {"t": "Arc3D", "sx": -35.5239, "sy": -62.1906, "ex": -34.5811, "ey": -64.4667, "r": 1.3333, "cx": -34.5811, "cy": -63.1334},
    ],
]

TABS = []
HOLES_2 = [sh_xy(p) for p in HOLES_2]
HOLES_213 = [sh_xy(p) for p in HOLES_213]
HOLES_267 = [sh_xy(p) for p in HOLES_267]
HOLES_28 = [sh_xy(p) for p in HOLES_28]
HOLES_6 = [sh_xy(p) for p in HOLES_6]
OUTLINE = [sh_edge(e) for e in OUTLINE]
SLOTS = [[sh_edge(e) for e in slot] for slot in SLOTS]


def fmt(n: float) -> str:
    s = f"{n:.3f}"
    if s.startswith("-0.000"):
        return "0.000"
    return s


def dist(a, b) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mul(a, s):
    return (a[0] * s, a[1] * s)


def nrm(v):
    l = math.hypot(*v)
    if l < 1e-12:
        return (0.0, 0.0)
    return (v[0] / l, v[1] / l)


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def signed_area(pts):
    a = 0.0
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        a += x1 * y2 - x2 * y1
    return 0.5 * a


def close_poly(pts):
    if dist(pts[0], pts[-1]) > 1e-6:
        return pts + [pts[0]]
    return list(pts)


def unique_ring(pts):
    out = [pts[0]]
    for p in pts[1:]:
        if dist(p, out[-1]) > 1e-5:
            out.append(p)
    if dist(out[0], out[-1]) < 1e-5 and len(out) > 1:
        out.pop()
    return out


def sample_arc(cx, cy, x0, y0, x1, y1, r, ccw, ds=ARC_DS):
    a0 = math.atan2(y0 - cy, x0 - cx)
    a1 = math.atan2(y1 - cy, x1 - cx)
    da = a1 - a0
    if ccw:
        if da <= 1e-9:
            da += 2 * math.pi
    else:
        if da >= -1e-9:
            da -= 2 * math.pi
    arc_len = abs(da) * r
    n = max(2, int(math.ceil(arc_len / ds)))
    pts = []
    for i in range(1, n + 1):
        t = i / n
        a = a0 + da * t
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    pts[-1] = (x1, y1)
    return pts


def arc_ccw(cx, cy, sx, sy, ex, ey, r):
    """True if the minor/given Fusion arc from s to e is CCW around center."""
    a0 = math.atan2(sy - cy, sx - cx)
    a1 = math.atan2(ey - cy, ex - cx)
    da_ccw = a1 - a0
    if da_ccw <= 0:
        da_ccw += 2 * math.pi
    da_cw = a0 - a1
    if da_cw <= 0:
        da_cw += 2 * math.pi
    # Fusion 3D arcs on XY are the shorter sweep unless the loop needs the long one.
    # Use chord vs center to pick the sweep that stays on the circle near the loop.
    # Prefer shorter sweep.
    return da_ccw <= da_cw + 1e-9


def walk_edges(edges, start_key=("sx", "sy"), end_key=("ex", "ey")):
    unused = list(range(len(edges)))
    e0 = edges[unused.pop(0)]
    path = [(e0[start_key[0]], e0[start_key[1]])]
    cur = (e0[end_key[0]], e0[end_key[1]])
    segs = [(e0, False)]  # edge, reversed?

    def ends(e):
        return (e.get("sx", e.get("sx")), e.get("sy", e.get("sy"))), (
            e.get("ex", e.get("ex")),
            e.get("ey", e.get("ey")),
        )

    # generic
    def edge_ends(e):
        sx = e.get("sx", e.get("sx"))
        return (e["sx"], e["sy"]), (e["ex"], e["ey"])

    cur = (e0["ex"], e0["ey"])
    path = [(e0["sx"], e0["sy"]), cur]
    ordered = [(e0, False)]
    while unused:
        best = None
        best_d = 1e9
        best_rev = False
        for idx in unused:
            e = edges[idx]
            s = (e["sx"], e["sy"])
            t = (e["ex"], e["ey"])
            ds = dist(cur, s)
            dt = dist(cur, t)
            if ds < best_d:
                best_d, best, best_rev = ds, idx, False
            if dt < best_d:
                best_d, best, best_rev = dt, idx, True
        if best is None or best_d > 0.05:
            break
        unused.remove(best)
        e = edges[best]
        ordered.append((e, best_rev))
        nxt = (e["sx"], e["sy"]) if best_rev else (e["ex"], e["ey"])
        path.append(nxt)
        cur = nxt
    return ordered


def densify_ordered(ordered):
    # Prefer arc bulges away from the edge-endpoint centroid so 180 deg
    # slot caps open outward instead of folding into a thin crescent.
    ends = []
    for e, _rev in ordered:
        ends.append((e["sx"], e["sy"]))
        ends.append((e["ex"], e["ey"]))
    cx0 = sum(p[0] for p in ends) / len(ends)
    cy0 = sum(p[1] for p in ends) / len(ends)

    def bulge_ccw(cx, cy, x0, y0, x1, y1, r):
        a0 = math.atan2(y0 - cy, x0 - cx)
        a1 = math.atan2(y1 - cy, x1 - cx)
        da_ccw = a1 - a0
        if da_ccw <= 1e-9:
            da_ccw += 2 * math.pi
        da_cw = a0 - a1
        if da_cw <= 1e-9:
            da_cw += 2 * math.pi
        mid_ccw = (cx + r * math.cos(a0 + da_ccw / 2), cy + r * math.sin(a0 + da_ccw / 2))
        mid_cw = (cx + r * math.cos(a0 - da_cw / 2), cy + r * math.sin(a0 - da_cw / 2))
        d_ccw = math.hypot(mid_ccw[0] - cx0, mid_ccw[1] - cy0)
        d_cw = math.hypot(mid_cw[0] - cx0, mid_cw[1] - cy0)
        return d_ccw >= d_cw

    pts = []
    for e, rev in ordered:
        typ = e.get("type") or e.get("t")
        if rev:
            x0, y0 = e["ex"], e["ey"]
            x1, y1 = e["sx"], e["sy"]
        else:
            x0, y0 = e["sx"], e["sy"]
            x1, y1 = e["ex"], e["ey"]
        if not pts:
            pts.append((x0, y0))
        if typ in ("Line3D",):
            if dist(pts[-1], (x1, y1)) > 1e-6:
                pts.append((x1, y1))
        elif typ in ("Arc3D",):
            cx, cy, r = e["cx"], e["cy"], e["r"]
            if r > 2.5:
                ccw = bulge_ccw(cx, cy, x0, y0, x1, y1, r)
            else:
                ccw = arc_ccw(cx, cy, x0, y0, x1, y1, r)
            pts.extend(sample_arc(cx, cy, x0, y0, x1, y1, r, ccw))
        else:
            pts.append((x1, y1))
    return unique_ring(pts)


def offset_ring(pts, dist_out):
    """Vertex offset. dist_out > 0 grows a CCW ring (outward)."""
    ring = unique_ring(pts)
    n = len(ring)
    area = signed_area(ring)
    ccw = area > 0
    # Left normal of CCW travel is inward. Outward = right normal = (ey, -ex) for CCW.
    sign = 1.0 if ccw else -1.0
    out = []
    for i in range(n):
        p0 = ring[i - 1]
        p1 = ring[i]
        p2 = ring[(i + 1) % n]
        e1 = nrm(sub(p1, p0))
        e2 = nrm(sub(p2, p1))
        # outward normals
        n1 = (e1[1] * sign, -e1[0] * sign)
        n2 = (e2[1] * sign, -e2[0] * sign)
        bis = add(n1, n2)
        bl = math.hypot(*bis)
        if bl < 1e-9:
            off = mul(n1, dist_out)
        else:
            bisu = (bis[0] / bl, bis[1] / bl)
            c = bisu[0] * n1[0] + bisu[1] * n1[1]
            if abs(c) < 0.2:
                c = 0.2 if c >= 0 else -0.2
            mag = dist_out / c
            if abs(mag) > abs(dist_out) * 4:
                mag = math.copysign(abs(dist_out) * 4, mag)
            off = mul(bisu, mag)
        out.append(add(p1, off))
    return out


def inward_offsets(ring, first_in, step):
    """Successive inward offsets until the ring collapses."""
    area = signed_area(ring)
    rings = []
    d = first_in
    prev = ring
    for _ in range(40):
        # inward is negative outward for CCW
        sign = -1.0 if area > 0 else 1.0
        cand = offset_ring(prev, sign * d if not rings else sign * step)
        # After first, offset previous toolpath by step
        if rings:
            cand = offset_ring(prev, sign * step)
        else:
            cand = offset_ring(ring, sign * first_in)
        ca = signed_area(cand)
        if abs(ca) < 1.0 or abs(ca) >= abs(area) * 1.05:
            break
        if len(unique_ring(cand)) < 4:
            break
        # self-intersect crude: bbox shrink
        xs = [p[0] for p in cand]
        ys = [p[1] for p in cand]
        if max(xs) - min(xs) < TOOL_D * 0.6 or max(ys) - min(ys) < TOOL_D * 0.6:
            # still cut a center pass if it fits
            rings.append(cand)
            break
        rings.append(cand)
        prev = cand
        area = ca
        d = step
    return rings


def near_tab(p):
    for t in TABS:
        if dist(p, t) <= TAB_HALF:
            return True
    return False


def g1(x, y, z=None, f=None):
    parts = ["G1", f"X{fmt(x)}", f"Y{fmt(y)}"]
    if z is not None:
        parts.append(f"Z{fmt(z)}")
    if f is not None:
        parts.append(f"F{fmt(f)}")
    return " ".join(parts)


def g0(*args, **kw):
    # g0 X Y or Z
    parts = ["G0"]
    if "x" in kw:
        parts.append(f"X{fmt(kw['x'])}")
    if "y" in kw:
        parts.append(f"Y{fmt(kw['y'])}")
    if "z" in kw:
        parts.append(f"Z{fmt(kw['z'])}")
    return " ".join(parts)


def emit_helix_hole(lines, cx, cy, hole_d, depths):
    hole_r = hole_d / 2.0
    r_max = hole_r - TOOL_R
    if r_max < -0.02:
        lines.append(
            f"; SKIP hole D={hole_d:.3f} @ ({cx:.4f},{cy:.4f}) - tool {TOOL_D:.2f} too large"
        )
        return
    if r_max < 0.08:
        lines.append(f"; hole D={hole_d:.3f} @ ({cx:.4f},{cy:.4f}) plunge (bit = hole)")
        lines.append(g0(z=CLEAR_Z))
        lines.append(g0(x=cx, y=cy))
        lines.append(g0(z=RETRACT_Z))
        lines.append(g1(cx, cy, 0.0, F_Z))
        for z in depths:
            lines.append(g1(cx, cy, z, F_Z))
        lines.append(g0(z=CLEAR_Z))
        return
    # One circle per depth (no helical G2+Z, no inner stepover). Candle draws this as a hole.
    lines.append(f"; hole D={hole_d:.3f} @ ({cx:.4f},{cy:.4f}) helix_r={r_max:.3f}")
    sx, sy = cx + r_max, cy
    lines.append(g0(z=CLEAR_Z))
    lines.append(g0(x=sx, y=sy))
    lines.append(g0(z=RETRACT_Z))
    lines.append(g1(sx, sy, 0.0, F_Z))
    for z in depths:
        lines.append(g1(sx, sy, z, F_Z))
        lines.append(
            f"G2 X{fmt(sx)} Y{fmt(sy)} I{fmt(cx - sx)} J{fmt(cy - sy)} F{fmt(F_XY)}"
        )
    lines.append(g0(z=CLEAR_Z))


def emit_ring_at_z(lines, ring, z, f, tabs=False):
    if not ring:
        return
    x0, y0 = ring[0]
    lines.append(g1(x0, y0, z, f))
    for p in ring[1:] + [ring[0]]:
        zz = TAB_Z if (tabs and z < TAB_Z and near_tab(p)) else z
        lines.append(g1(p[0], p[1], zz, F_XY))


def emit_pocket(lines, wall_ring, depths, name):
    offs = inward_offsets(wall_ring, TOOL_R, STEPOVER)
    if not offs:
        lines.append(f"; SKIP pocket {name} (offset failed)")
        return
    # Wall contour only (slug drops on through-cut). No interior fill — Candle was a blob.
    ring = offs[0]
    lines.append(f"; pocket {name}  wall contour only")
    start = ring[0]
    lines.append(g0(z=CLEAR_Z))
    lines.append(g0(x=start[0], y=start[1]))
    lines.append(g0(z=RETRACT_Z))
    lines.append(g1(start[0], start[1], 0.0, F_Z))
    for z in depths:
        lines.append(g1(start[0], start[1], z, F_Z))
        emit_ring_at_z(lines, ring, z, F_XY, tabs=False)
    lines.append(g0(z=CLEAR_Z))


def reverse_ordered(ordered):
    return [(e, not rev) for e, rev in reversed(ordered)]


def travel_ends(e, rev):
    if rev:
        return (e["ex"], e["ey"]), (e["sx"], e["sy"])
    return (e["sx"], e["sy"]), (e["ex"], e["ey"])


def offset_outline_prims(ordered, dist_out):
    """Outside offset of a closed line/arc loop. Walk must be CCW; dist_out > 0 is outside."""
    prims = []
    for e, rev in ordered:
        typ = e.get("type") or e.get("t")
        p0, p1 = travel_ends(e, rev)
        if typ == "Line3D":
            t = nrm(sub(p1, p0))
            # CCW walk: outward = rotate tangent 90 CW
            n = (t[1], -t[0])
            prims.append(
                {
                    "type": "line",
                    "p0": add(p0, mul(n, dist_out)),
                    "p1": add(p1, mul(n, dist_out)),
                }
            )
        elif typ == "Arc3D":
            cx, cy, r = e["cx"], e["cy"], e["r"]
            ccw = arc_ccw(cx, cy, p0[0], p0[1], p1[0], p1[1], r)
            # CCW loop + CCW arc = convex (grow). CCW loop + CW arc = concave (shrink).
            r2 = r + dist_out if ccw else r - dist_out
            if r2 < 0.2:
                r2 = 0.2
            s = r2 / r
            q0 = (cx + (p0[0] - cx) * s, cy + (p0[1] - cy) * s)
            q1 = (cx + (p1[0] - cx) * s, cy + (p1[1] - cy) * s)
            prims.append(
                {
                    "type": "arc",
                    "p0": q0,
                    "p1": q1,
                    "c": (cx, cy),
                    "ccw": ccw,
                    "r": r2,
                }
            )
        else:
            prims.append({"type": "line", "p0": p0, "p1": p1})
    return prims


def emit_prims_at_z(lines, prims, z):
    x0, y0 = prims[0]["p0"]
    lines.append(g1(x0, y0, z, F_XY))
    for pr in prims:
        x1, y1 = pr["p1"]
        if pr["type"] == "line":
            lines.append(g1(x1, y1, z, F_XY))
        else:
            cx, cy = pr["c"]
            sx, sy = pr["p0"]
            word = "G3" if pr["ccw"] else "G2"
            lines.append(
                f"{word} X{fmt(x1)} Y{fmt(y1)} I{fmt(cx - sx)} J{fmt(cy - sy)} F{fmt(F_XY)}"
            )


def emit_outline(lines, toolpath, depths):
    # toolpath unused; exact line/arc offset is posted as G2/G3 for Candle.
    ordered = walk_edges(OUTLINE)
    ring = densify_ordered(ordered)
    if signed_area(ring) < 0:
        ordered = reverse_ordered(ordered)
    prims = offset_outline_prims(ordered, TOOL_R)
    x0, y0 = prims[0]["p0"]
    lines.append(
        "; outline outside G2/G3, no tabs, through-cut. Cutter-center is 1 mm outside the 200 mm plate."
    )
    lines.append(g0(z=CLEAR_Z))
    lines.append(g0(x=x0, y=y0))
    lines.append(g0(z=RETRACT_Z))
    lines.append(g1(x0, y0, 0.0, F_Z))
    for z in depths:
        lines.append(g1(x0, y0, z, F_Z))
        emit_prims_at_z(lines, prims, z)
    lines.append(g0(z=CLEAR_Z))


def main():
    lines = []
    a = lines.append
    a("; ================================================================")
    a("; Quiver subscale 1112 middle plate")
    a("; Genmitsu 4040 Pro Max / GRBL")
    a("; From live Fusion 1112_middle_plate_667 after XY 2/3, 2 mm G10")
    a("; ================================================================")
    a("; Machine  : Genmitsu 4040 Pro Max")
    a("; Material : 2.00 mm G10 fiberglass")
    a("; Tool     : 2.0 mm 1-flute carbide  ER11 3.175  stick-out 12-15 mm")
    a("; Spindle  : 18000 RPM - DIAL THE 710W TRIMMER BY HAND")
    a("; Feed XY  : 600 mm/min")
    a("; Feed Z   : 150 mm/min")
    a("; DOC      : 0.50 mm x 4 then through Z-2.20")
    a("; WCS      : G54 lower-left of 200 x 200 plate (Fusion -100,-100), Z0 = top of G10")
    a(";           Plate occupies X 0-200, Y 0-200. Toolpath extends ~1 mm outside for T1.")
    a("; Stock    : >= 230 x 230 mm  (250 x 250 easier to clamp)")
    a("; Tabs     : none. Outline is a through-cut. Clamps on blank overhang only.")
    a(";")
    a("; SAFETY: G10 dust. P100, extraction at cutter, DRY, no air-blast.")
    a("; Air-cut at Z+5 before cutting. E-stop in reach.")
    a("; Do not laser G10.")
    a(";")
    a("; Holes as-modeled (still 2/3 scale, not restored):")
    a(";   3x D2.13, 4x D2.67, 26x D2.80, 2x D6.67 (window).")
    a(";   Corner-edge D2.00/D6.67 and bottom-notch D6.67 omitted.")
    a("; Slots omitted. 8x D8.67 slot-end cylinders not cut.")
    a("; Inner 8-edge window pocketed. Outline last. No tabs.")
    a("; ================================================================")
    a("G90")
    a("G21")
    a("G17")
    a("G94")
    a("G54")
    a("G0 Z5.000")
    a("M3 S18000")
    a("G4 P3")

    a("")
    a("; ----- Op 1: D2.133 holes (3) -----")
    for cx, cy in HOLES_213:
        emit_helix_hole(lines, cx, cy, 2.1333, DEPTHS)

    a("")
    a("; ----- Op 2: D2.667 holes (4) -----")
    for cx, cy in HOLES_267:
        emit_helix_hole(lines, cx, cy, 2.6667, DEPTHS)

    a("")
    a("; ----- Op 3: D2.800 holes (26) -----")
    for cx, cy in HOLES_28:
        emit_helix_hole(lines, cx, cy, 2.8, DEPTHS)

    a("")
    a("; ----- Op 4: D6.667 holes (2, notch-edge omitted) -----")
    for cx, cy in HOLES_6:
        emit_helix_hole(lines, cx, cy, 6.6667, DEPTHS)

    a("")
    a("; ----- Op 6: inner window (slots omitted) -----")
    slot = SLOTS[-1]
    edges = []
    for e in slot:
        ee = {
            "type": e["t"],
            "sx": e["sx"],
            "sy": e["sy"],
            "ex": e["ex"],
            "ey": e["ey"],
        }
        if "r" in e:
            ee["r"] = e["r"]
            ee["cx"] = e["cx"]
            ee["cy"] = e["cy"]
        edges.append(ee)
    w_ord = walk_edges(edges)
    w_ring = densify_ordered(w_ord)
    if signed_area(w_ring) < 0:
        w_ord = reverse_ordered(w_ord)
    w_prims = offset_outline_prims(w_ord, -TOOL_R)
    wx, wy = w_prims[0]["p0"]
    a("; pocket window  wall G2/G3, no fill")
    a(g0(z=CLEAR_Z))
    a(g0(x=wx, y=wy))
    a(g0(z=RETRACT_Z))
    a(g1(wx, wy, 0.0, F_Z))
    for z in DEPTHS:
        a(g1(wx, wy, z, F_Z))
        emit_prims_at_z(lines, w_prims, z)
    a(g0(z=CLEAR_Z))

    a("")
    a("; ----- Op 7: outside outline -----")
    ordered = walk_edges(OUTLINE)
    outline = densify_ordered(ordered)
    if signed_area(outline) < 0:
        outline.reverse()
    toolpath = offset_ring(outline, TOOL_R)
    emit_outline(lines, toolpath, DEPTHS)

    a("")
    a("G0 Z5.000")
    a("M5")
    a("M2")

    text = "\n".join(lines) + "\n"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="ascii", newline="\n")
    n_g = sum(1 for ln in lines if ln.startswith(("G0", "G1", "G2", "G3")))
    xs, ys = zip(*toolpath)
    print(f"wrote {OUT}")
    print(f"lines={len(lines)} motions={n_g} bytes={len(text)}")
    print(f"outline pts={len(outline)} toolpath pts={len(toolpath)}")
    print(f"outline area={signed_area(outline):.1f} toolpath bbox "
          f"X[{min(xs):.2f},{max(xs):.2f}] Y[{min(ys):.2f},{max(ys):.2f}]")
    print(f"outline bbox X[{min(p[0] for p in outline):.2f},{max(p[0] for p in outline):.2f}] "
          f"Y[{min(p[1] for p in outline):.2f},{max(p[1] for p in outline):.2f}]")


if __name__ == "__main__":
    main()
