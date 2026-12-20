"""Companion battery CSV vs raw BAT, 1 s minimum-voltage definitions, PosHold-window EKF peaks, full-log max PWM."""
import numpy as np, csv
from pathlib import Path
from dfdec import load, sel
def T(d): return d['TimeUS'] / 1e6
EVD = Path(__file__).resolve().parents[1]
r = list(csv.DictReader(open(EVD / 'Quiver_Battery_Logs_18_to_24.csv', encoding='utf-8-sig')))
for k in (18, 19, 20, 21, 22, 23, 24):
    q = [x for x in r if float(x['log']) == k]
    V = np.array([float(x['pack_V']) for x in q]); A = np.array([float(x['reported_A']) for x in q])
    o, _ = load(k); b = sel(o['BAT'], Inst=0); t = T(b)
    cen = min(np.mean(b['Volt'][(t >= x - .5) & (t <= x + .5)]) for x in t)
    rc = o['RCOU']; pw = np.array([rc['C1'], rc['C2'], rc['C3'], rc['C4']])
    print(f"L{k} csv rows {len(q)} | V matches raw: {np.allclose(V, b['Volt'], atol=1e-5)} A matches raw: {np.allclose(A, b['Curr'], atol=1e-5)} | "
          f"min V {b['Volt'].min():.2f} | centred 1 s mean min {cen:.2f} | peak A {b['Curr'].max():.2f} peak W {(b['Volt']*b['Curr']).max():.1f} | "
          f"CurrTot delta {b['CurrTot'][-1]-b['CurrTot'][0]:.1f} mAh | whole-log max PWM {pw.max()}")
PH = {20: (547, 588), 22: (377, 429), 23: (199, 225), 24: (471, 573)}
for k, (a, b_) in PH.items():
    o, _ = load(k); x = o['XKF4']
    for c in (0, 1, 2):
        q = sel(x, C=c); m = (T(q) >= a) & (T(q) <= b_)
        print(f"L{k} core {c} PosHold-window peak SV {q['SV'][m].max():.2f} SP {q['SP'][m].max():.2f} SH {q['SH'][m].max():.2f} SM {q['SM'][m].max():.2f}")
