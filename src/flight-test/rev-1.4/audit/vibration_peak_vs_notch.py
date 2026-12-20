"""Vibration peak (PIDA/PIDR/PIDP .Act, raw gyro where logged) against applied notch centre FCNS.CF."""
import numpy as np
from dfdec import load, sel
def welch(t, x, fs, N):
    tu = np.arange(t[0], t[-1], 1/fs); xu = np.interp(tu, t, x); w = np.hanning(N); acc = 0; n = 0
    for k in range(0, len(xu)-N+1, N//2):
        s = xu[k:k+N]; s = s - s.mean(); acc = acc + np.abs(np.fft.rfft(s*w))**2; n += 1
    return np.fft.rfftfreq(N, 1/fs), acc/n
def peak(f, P, lo, hi):
    m = (f >= lo) & (f <= hi); k = np.argmax(P[m]); c = (f[m]*P[m]).sum()/P[m].sum(); return f[m][k], c
PH = {20:(547,588), 21:(243.5,278.6), 22:(377,429), 23:(199,225), 24:(471,573)}
for k,(a,b) in PH.items():
    o,_ = load(k); out = []
    for nm in ('PIDA','PIDR','PIDP'):
        q = o[nm]; t = q['TimeUS']/1e6; m = (t>=a)&(t<=b)
        f,P = welch(t[m], q['Act'][m], 400, 800); pk,c = peak(f,P,55,130); out.append(f"{nm}.Act peak {pk:.1f} Hz (centroid 60-110: {peak(f,P,60,110)[1]:.1f})")
    fc = sel(o['FCNS'], I=0); t = fc['TimeUS']/1e6; m = (t>=a)&(t<=b)
    extra = ''
    if 'GYR' in o:
        g = sel(o['GYR'], I=1); t2 = g['TimeUS']/1e6; m2 = (t2>=a)&(t2<=b)
        f,P = welch(g['SampleUS'][m2]/1e6, g['GyrX'][m2], 2000, 4000); extra = f" | raw gyro IMU1 X peak {peak(f,P,55,130)[0]:.1f} Hz, 3f band peak {peak(f,P,180,290)[0]:.1f} Hz"
    print(f"L{k}: CF med {np.median(fc['CF'][m]):.1f} (p5-p95 {np.percentile(fc['CF'][m],5):.1f}-{np.percentile(fc['CF'][m],95):.1f}) | " + ' | '.join(out) + extra)
