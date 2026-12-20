"""Recompute the manual tables (battery, PID, notch, vibration, nav, EKF, PosHold, motors) from raw logs."""
import numpy as np, csv, sys
from dfdec import load, sel
np.set_printoptions(suppress=True, precision=4, linewidth=200)
from pathlib import Path
EVD = str(Path(__file__).resolve().parents[1]) + "/"

def T(d): return d['TimeUS'] / 1e6
def win(d, a, b):
    t = T(d); m = (t >= a) & (t <= b)
    return {k: (v[m] if k != '_n' else int(m.sum())) for k, v in d.items()}
def rms(x): return float(np.sqrt(np.mean(np.square(x))))
def domf(t, x):
    # resample to uniform grid, Hann, peak freq (excluding DC bin)
    dt = np.median(np.diff(t)); tu = np.arange(t[0], t[-1], dt); xu = np.interp(tu, t, x)
    xu = xu - np.polyval(np.polyfit(tu, xu, 1), tu)
    w = np.hanning(len(xu)); P = np.abs(np.fft.rfft(xu * w)) ** 2; f = np.fft.rfftfreq(len(xu), dt)
    k = 1 + np.argmax(P[1:]); return f[k], f, P
def bandfrac(f, P, lo, hi): return P[(f >= lo) & (f <= hi)].sum() / P[1:].sum()

def airborne(o):
    ev = o['EV']; t = T(ev); idv = ev['Id']
    segs = []; start = None
    for tt, i in zip(t, idv):
        if i == 28: start = tt
        elif i == 18 and start is not None: segs.append((start, tt)); start = None
    return segs
def inseg(t, segs):
    m = np.zeros(len(t), bool)
    for a, b in segs: m |= (t >= a) & (t <= b)
    return m

# motor windows from companion CSV time stamps (definition only)
def csvwin(k):
    r = list(csv.DictReader(open(EVD + f'Quiver_Log{k}_Motor_Balance.csv', encoding='utf-8-sig')))
    out = {}
    for row in r:
        s = row.get('Segment', 'Stabilize'); tt = float(row['Time_boot_s'])
        a, b, n = out.get(s, (tt, tt, 0)); out[s] = (min(a, tt), max(b, tt), n + 1)
    return out

PH = {19: None, 20: None, 21: None, 22: (377, 429), 23: (199, 225), 24: (471, 573)}
for k in (19, 20, 21, 22, 23, 24):
    o, meta = load(k)
    segs = airborne(o)
    print(f"\n================ LOG {k} ================")
    print('airborne (EV28->EV18):', [(round(float(a), 2), round(float(b), 2)) for a, b in segs], 'total %.1f s' % sum(b - a for a, b in segs))
    cw = csvwin(k) if k != 22 else {}
    print('csv motor windows:', {s: (round(float(a), 2), round(float(b), 2), n) for s, (a, b, n) in cw.items()})
    if PH[k] is None and 'PosHold' in cw: PH[k] = (cw['PosHold'][0] - 0.05, cw['PosHold'][1] + 0.05)
    ph = PH[k]
    if k == 19: ph = None
    # ---------- battery
    b = sel(o['BAT'], Inst=0) if 'Inst' in o['BAT'] else sel(o['BAT'], Instance=0)
    t = T(b); V = b['Volt']; A = b['Curr']; W = V * A
    i0 = np.median(V[t <= t[0] + 2]); i1 = np.median(V[t >= t[-1] - 2])
    # 1 s rolling mean min
    dt = np.median(np.diff(t)); nwin = max(1, int(round(1 / dt)))
    rm = np.convolve(V, np.ones(nwin) / nwin, 'valid')
    air = inseg(t, segs)
    print(f"BAT n={len(t)} span {t[0]:.2f}-{t[-1]:.2f} gaps>0.25s: {int((np.diff(t)>0.25).sum())} | init/final 2s med {i0:.2f}/{i1:.2f} V | min sample {V.min():.2f} V @ {t[V.argmin()]:.2f}s (A={A[V.argmin()]:.2f}) | 1s rolling-mean min {rm.min():.2f} | "
          f"peak A {A.max():.2f} @ {t[A.argmax()]:.2f} | peak W {W.max():.1f} | CurrTot delta {b['CurrTot'][-1]-b['CurrTot'][0]:.1f} mAh | trapz {np.trapezoid(A,t)/3.6:.1f} mAh | EnrgTot delta {b['EnrgTot'][-1]-b['EnrgTot'][0]:.2f} Wh")
    print(f"   airborne: mean A {A[air].mean():.2f}, mean W {W[air].mean():.1f}, min V {V[air].min():.2f}, mAh airborne {sum(np.trapezoid(A[(t>=a)&(t<=c)],t[(t>=a)&(t<=c)]) for a,c in segs)/3.6:.1f}")
    if ph:
        m = (t >= ph[0]) & (t <= ph[1])
        print(f"   PosHold win {ph}: mean A {A[m].mean():.2f} mean W {W[m].mean():.1f} n={m.sum()}")
    p = o['POWR']; print(f"   POWR Vcc {p['Vcc'].min():.2f}-{p['Vcc'].max():.2f} V; airborne {p['Vcc'][inseg(T(p),segs)].min():.2f}-{p['Vcc'][inseg(T(p),segs)].max():.2f}")
    if not ph: continue
    # ---------- flight control in PosHold window
    c = win(o['CTUN'], *ph); f0, f, P = domf(T(c), c['ThO'])
    print(f"CTUN n={c['_n']} ThO mean {c['ThO'].mean():.4f} med {np.median(c['ThO']):.4f} std {c['ThO'].std():.4f} domf {f0:.2f} Hz; frac power 2.5-4Hz {bandfrac(f,P,2.5,4):.3f}; Alt err: DAlt-Alt rms {rms(c['DAlt']-c['Alt']):.3f} m")
    pa = win(o['PIDA'], *ph); fa, f, P = domf(T(pa), pa['Act'])
    fp, f2, P2 = domf(T(pa), pa['P'])
    print(f"PIDA n={pa['_n']} Act std {pa['Act'].std():.2f} domf {fa:.2f} Hz (2.5-4Hz frac {bandfrac(f,P,2.5,4):.3f}) | P rms {rms(pa['P']):.3f} std {pa['P'].std():.3f} domf {fp:.2f} | Tar std {pa['Tar'].std():.2f}")
    for nm in ('PIDR', 'PIDP', 'PIDY', 'PIDA'):
        q = win(o[nm], *ph)
        print(f"   {nm} D rms {rms(q['D']):.4f}  P rms {rms(q['P']):.4f}  flags&1 count {int((q['Flags'].astype(int)&1).sum())}/{q['_n']}  (whole log flags&1 {int((o[nm]['Flags'].astype(int)&1).sum())}; airborne {int((o[nm]['Flags'].astype(int)&1)[inseg(T(o[nm]),segs)].sum())})")
    a = win(o['ATT'], *ph)
    ye = (a['DesYaw'] - a['Yaw'] + 180) % 360 - 180
    print(f"ATT n={a['_n']} angle err RMS R/P/Y {rms(a['DesRoll']-a['Roll']):.3f}/{rms(a['DesPitch']-a['Pitch']):.3f}/{rms(ye):.3f} deg")
    r = win(o['RATE'], *ph)
    print(f"RATE n={r['_n']} rate err RMS R/P/Y {rms(r['RDes']-r['R']):.2f}/{rms(r['PDes']-r['P']):.2f}/{rms(r['YDes']-r['Y']):.2f} deg/s")
    # ---------- notch / vibe
    fc = o['FCNS']; cols = meta['fmts']['FCNS'][1]
    for i in sorted(set(fc['I'].tolist())):
        q = win(sel(fc, I=i), *ph)
        print(f"FCNS I={i} n={q['_n']} med CF {np.median(q['CF']):.1f} HF {np.median(q['HF']):.1f} (cols {cols})")
    ft = o['FTNS']
    for i in sorted(set(ft['I'].tolist())):
        q = win(sel(ft, I=i), *ph); print(f"FTNS I={i} med NF {np.median(q['NF']):.1f}", end=' | ')
    print()
    v = o['VIBE']
    for i in (0, 1, 2):
        q = win(sel(v, IMU=i), *ph); qa = sel(v, IMU=i); ma = inseg(T(qa), segs)
        print(f"VIBE IMU{i} PosHold med X/Y/Z {np.median(q['VibeX']):.1f}/{np.median(q['VibeY']):.1f}/{np.median(q['VibeZ']):.1f} maxY {q['VibeY'].max():.1f} | airborne maxY {qa['VibeY'][ma].max():.1f} whole maxY {qa['VibeY'].max():.1f} | Clip max {qa['Clip'].max()}")
    # ---------- nav
    g = sel(o['GPS'], I=0); ga = sel(o['GPA'], I=0); tg = T(g); mg = inseg(tg, segs); mga = inseg(T(ga), segs)
    d = np.diff(tg)
    print(f"GPS n={g['_n']} status set {sorted(set(g['Status'].tolist()))} sats {g['NSats'].min()}-{g['NSats'].max()} HDop {g['HDop'].min():.2f}-{g['HDop'].max():.2f} | air med HAcc {np.median(ga['HAcc'][mga]):.2f} VAcc {np.median(ga['VAcc'][mga]):.2f} SAcc {np.median(ga['SAcc'][mga]):.2f} | longest interval {d.max():.2f}s, gaps>0.3s {int((d>0.3).sum())}")
    mg0 = sel(o['MAG'], I=0); mm = np.sqrt(mg0['MagX'].astype(float)**2 + mg0['MagY'].astype(float)**2 + mg0['MagZ'].astype(float)**2); ma = inseg(T(mg0), segs)
    print(f"MAG0 air min/med/max {mm[ma].min():.0f}/{np.median(mm[ma]):.0f}/{mm[ma].max():.0f} mG, health min {mg0['Health'].min()}")
    # ---------- EKF
    x4 = o['XKF4']; pi = x4['PI']; print('XKF4 PI values', {int(u): int((pi == u).sum()) for u in set(pi.tolist())}, 'cores', sorted(set(x4['C'].tolist())))
    for cidx in sorted(set(x4['C'].tolist())):
        q = sel(x4, C=cidx); ma = inseg(T(q), segs)
        print(f"   XKF4 C{cidx} air peak SV {q['SV'][ma].max():.2f} SP {q['SP'][ma].max():.2f} SH {q['SH'][ma].max():.2f} SM {q['SM'][ma].max():.2f} | FS set {sorted(set(q['FS'][ma].tolist()))} TS set {sorted(set(q['TS'][ma].tolist()))}")
    x3 = o['XKF3']
    for cidx in sorted(set(x3['C'].tolist())):
        q = sel(x3, C=cidx); ma = inseg(T(q), segs)
        print(f"   XKF3 C{cidx} air P95 vel {np.percentile(np.hypot(q['IVN'][ma],q['IVE'][ma]),95):.3f} posH {np.percentile(np.hypot(q['IPN'][ma],q['IPE'][ma]),95):.3f} posD {np.percentile(np.abs(q['IPD'][ma]),95):.2f}")
    x1 = o['XKF1']; cs = sorted(set(x1['C'].tolist())); tt = None
    lanes = [sel(x1, C=cc) for cc in cs]
    common = lanes[0]['TimeUS']
    for l in lanes[1:]: common = np.intersect1d(common, l['TimeUS'])
    common = common[inseg(common / 1e6, segs)]
    L = []
    for l in lanes:
        idx = np.searchsorted(l['TimeUS'], common); L.append({kk: l[kk][idx] for kk in ('Roll', 'Pitch', 'Yaw', 'PN', 'PE')})
    R = np.array([l['Roll'] for l in L]); Pp = np.array([l['Pitch'] for l in L]); Y = np.array([l['Yaw'] for l in L])
    Yr = (Y - Y[0] + 180) % 360 - 180
    hs = np.zeros(len(common))
    for i in range(len(L)):
        for j in range(i + 1, len(L)): hs = np.maximum(hs, np.hypot(L[i]['PN'] - L[j]['PN'], L[i]['PE'] - L[j]['PE']))
    print(f"   XKF1 lanes {cs} common n={len(common)} P95 spread R/P/Y {np.percentile(np.ptp(R,0),95):.2f}/{np.percentile(np.ptp(Pp,0),95):.2f}/{np.percentile(np.ptp(Yr,0),95):.2f} deg, horiz P95 {np.percentile(hs,95):.3f} m")
    # ---------- PosHold position error
    pn = win(o['PSCN'], *ph); pe = win(o['PSCE'], *ph)
    if pn['_n'] and pe['_n']:
        j = np.clip(np.searchsorted(pe['TimeUS'], pn['TimeUS']), 0, pe['_n'] - 1)
        ok = np.abs(pe['TimeUS'][j].astype(np.int64) - pn['TimeUS'].astype(np.int64)) <= 5000
        e = np.hypot(pn['TPN'][ok] - pn['PN'][ok], pe['TPE'][j][ok] - pe['PE'][j][ok]) * 100
        tp = T(pn)[ok]
        print(f"PSC paired n={ok.sum()} span {tp[0]:.1f}-{tp[-1]:.1f} err med/P95/max {np.median(e):.2f}/{np.percentile(e,95):.2f}/{e.max():.2f} cm ; PSCN gaps>0.5s {int((np.diff(tp)>0.5).sum())}; whole-log PSCN n={o['PSCN']['_n']} span {T(o['PSCN'])[0]:.1f}-{T(o['PSCN'])[-1]:.1f}")
        # all PSC samples in log
        pn2, pe2 = o['PSCN'], o['PSCE']; j = np.clip(np.searchsorted(pe2['TimeUS'], pn2['TimeUS']), 0, pe2['_n'] - 1)
        ok = np.abs(pe2['TimeUS'][j].astype(np.int64) - pn2['TimeUS'].astype(np.int64)) <= 5000
        e = np.hypot(pn2['TPN'][ok] - pn2['PN'][ok], pe2['TPE'][j][ok] - pe2['PE'][j][ok]) * 100
        print(f"   all PSC samples n={ok.sum()} med/P95/max {np.median(e):.2f}/{np.percentile(e,95):.2f}/{e.max():.2f} cm")

# ================= motors
print("\n================ MOTOR BALANCE ================")
def motors(k, a, b, label):
    o, _ = load(k); r = win(o['RCOU'], a, b)
    pw = np.array([r['C1'], r['C2'], r['C3'], r['C4']], float)
    u = np.clip((pw - 1150) / 800, 0, 1); q = 0.35 * u + 0.65 * u * u
    s = q.sum(1); tot = s.sum(); sh = 100 * s / tot
    lo = int((pw <= 1150).sum()); hi = int((pw >= 1950).sum())
    print(f"L{k} {label} [{a:.2f},{b:.2f}] n={r['_n']} F/R {sh[0]+sh[2]:.2f}/{sh[1]+sh[3]:.2f} L/R {sh[1]+sh[2]:.2f}/{sh[0]+sh[3]:.2f} CCW/CW {sh[0]+sh[1]:.2f}/{sh[2]+sh[3]:.2f} | per motor {np.round(sh,2)} | lo hits {lo} hi {hi} max {pw.max():.0f} min {pw.min():.0f} | mean pwm {np.round(pw.mean(1),0)}")
for k in (19, 20, 21, 23, 24):
    for s, (a, b, n) in csvwin(k).items(): motors(k, a - 0.02, b + 0.02, s + f'(csv n={n})')
o, _ = load(22); motors(22, 377, 429, 'PosHold(not in manual)')
