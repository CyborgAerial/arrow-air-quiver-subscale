"""Pre/post-filter raw gyro attenuation per IMU (Logs 19-22, the only logs with raw GYR)."""
import numpy as np
from dfdec import load, sel
FS = 2000.0; N = 2048
def segments(s, x, a, b):
    """s SampleUS (int64), x signal; yield uniform-resampled gap-free blocks"""
    d = np.diff(s); brk = np.where(d > 2500)[0]
    st = np.r_[0, brk + 1]; en = np.r_[brk + 1, len(s)]
    for i, j in zip(st, en):
        if j - i < 100: continue
        tu = np.arange(s[i], s[j - 1], 1e6 / FS)
        if len(tu) < N: continue
        yield np.interp(tu, s[i:j], x[i:j])
def psd(blocks):
    w = np.hanning(N); acc = 0; n = 0
    for blk in blocks:
        for k in range(0, len(blk) - N + 1, N // 2):
            seg = blk[k:k + N]; seg = seg - seg.mean()
            P = np.abs(np.fft.rfft(seg * w)) ** 2 / (N * np.sum(w * w)); P[1:-1] *= 2
            acc = acc + P; n += 1
    return np.fft.rfftfreq(N, 1 / FS), acc / max(n, 1), n
WIN = {19: (183, 250), 20: (547, 588), 21: (243.5, 278.6), 22: (377, 429)}
for k, (a, b) in WIN.items():
    o, _ = load(k); g = o['GYR']; fc = sel(o['FCNS'], I=0)
    p = {}
    for nm in ('INS_HNTCH_OPTS', 'INS_HNTCH_HMNCS', 'INS_HNTCH_FREQ', 'INS_GYRO_FILTER'):
        p[nm] = float(o['PARM']['Value'][o['PARM']['Name'] == nm][-1])
    print(f"\n=== LOG {k} window {a}-{b} s  params {p}")
    for imu in (0, 1, 2):
        pre = sel(g, I=imu); post = sel(g, I=imu + 3)
        res = []
        for ax in ('GyrX', 'GyrY', 'GyrZ'):
            out = {}
            for tag, q in (('pre', pre), ('post', post)):
                t = q['TimeUS'] / 1e6; m = (t >= a) & (t <= b)
                s = q['SampleUS'][m].astype(np.int64); x = q[ax][m] * 180 / np.pi
                f, P, n = psd(segments(s, x, a, b)); out[tag] = (f, P, n)
            f, Pp, n1 = out['pre']; _, Pq, n2 = out['post']
            band = (f >= 50) & (f <= 130); fpk = f[band][np.argmax(Pp[band])]
            bb = (f >= fpk - 10) & (f <= fpk + 10)
            att = 10 * np.log10(Pp[bb].sum() / Pq[bb].sum())
            b2 = (f >= 2 * fpk - 15) & (f <= 2 * fpk + 15); att2 = 10 * np.log10(Pp[b2].sum() / Pq[b2].sum())
            b3 = (f >= 3 * fpk - 20) & (f <= 3 * fpk + 20); att3 = 10 * np.log10(Pp[b3].sum() / Pq[b3].sum())
            res.append(f"{ax[-1]}: peak {fpk:.0f} Hz pre {np.sqrt(Pp[bb].sum()):.2f} -> post {np.sqrt(Pq[bb].sum()):.3f} dps rms, att {att:.1f} dB (2f {att2:.1f} dB, 3f {att3:.1f} dB) nseg {n1}/{n2}")
        print(f"  IMU{imu}: " + " | ".join(res))
