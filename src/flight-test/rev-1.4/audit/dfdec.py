"""Independent DataFlash decoder (written from scratch for the Rev 1.3 audit)."""
import struct, sys, os, pickle, tempfile
from pathlib import Path
import numpy as np

# default assumes the original build-folder layout; in this repository set QUIVER_LOGDIR
# Override with QUIVER_LOGDIR when the .bin files live elsewhere (they are not in the Git repository).
LOGDIR = os.environ.get("QUIVER_LOGDIR", str(Path(__file__).resolve().parents[3] / "Flight Logs"))
# decoded caches are large (hundreds of MB): keep them out of OneDrive
CACHE = os.environ.get("QUIVER_CACHE", os.path.join(tempfile.gettempdir(), "quiver_dfcache"))
os.makedirs(CACHE, exist_ok=True)
FILES = {
    18: "log_18_2026-12-13-09-35-34.bin", 19: "log_19_2026-12-13-10-06-38.bin",
    20: "log_20_2026-12-19-09-58-58.bin", 21: "log_21_2026-12-20-08-58-04.bin",
    22: "log_22_2026-12-20-09-36-52.bin", 23: "log_23_2026-12-20-10-05-20.bin",
    24: "log_24_2026-12-20-12-29-00.bin",
}
NP = {'b': ('i1', 1), 'B': ('u1', 1), 'h': ('<i2', 1), 'H': ('<u2', 1), 'i': ('<i4', 1), 'I': ('<u4', 1),
      'f': ('<f4', 1), 'd': ('<f8', 1), 'n': ('S4', 1), 'N': ('S16', 1), 'Z': ('S64', 1),
      'c': ('<i2', 0.01), 'C': ('<u2', 0.01), 'e': ('<i4', 0.01), 'E': ('<u4', 0.01), 'L': ('<i4', 1e-7),
      'M': ('u1', 1), 'q': ('<i8', 1), 'Q': ('<u8', 1), 'a': (('<i2', 32), 1), 'g': ('<f2', 1)}


def decode(path):
    data = open(path, 'rb').read()
    n = len(data)
    fmts = {}      # id -> (len, name, fmt, cols)
    offs = {}      # id -> list of offsets
    bad = []       # (start, end) spans skipped
    lens = [0] * 256
    off = 0
    FMTLEN = 89
    lens[128] = FMTLEN
    lists = [None] * 256
    lists[128] = []
    while off + 3 <= n:
        if data[off] != 0xA3 or data[off + 1] != 0x95 or lens[data[off + 2]] == 0:
            s = off
            off += 1
            while off + 3 <= n and not (data[off] == 0xA3 and data[off + 1] == 0x95 and lens[data[off + 2]]):
                off += 1
            bad.append((s, off))
            continue
        t = data[off + 2]
        L = lens[t]
        if off + L > n:
            bad.append((off, n))
            off = n
            break
        if t == 128:
            tid, tl, nm, fm, cols = struct.unpack_from('<BB4s16s64s', data, off + 3)
            nm = nm.split(b'\0')[0].decode(); fm = fm.split(b'\0')[0].decode(); cols = cols.split(b'\0')[0].decode()
            fmts[tid] = (tl, nm, fm, cols.split(',') if cols else [])
            lens[tid] = tl
            if lists[tid] is None:
                lists[tid] = []
        lists[t].append(off)
        off += L
    tail = n - off
    out = {}
    buf = np.frombuffer(data, dtype=np.uint8)
    for tid, (tl, nm, fm, cols) in fmts.items():
        o = lists[tid]
        if not o:
            continue
        dt = np.dtype([(c, NP[ch][0]) for c, ch in zip(cols, fm)])
        if dt.itemsize != tl - 3:
            out[nm] = {'_error': f'size mismatch {dt.itemsize} vs {tl-3}', '_n': len(o)}
            continue
        o = np.asarray(o, dtype=np.int64)
        raw = buf[(o[:, None] + 3 + np.arange(tl - 3)[None, :])].copy().view(dt).reshape(-1)
        d = {}
        for c, ch in zip(cols, fm):
            sc = NP[ch][1]
            v = raw[c]
            if ch in 'nNZ':
                v = np.array([x.split(b'\0')[0].decode('latin-1') for x in v], dtype=object)
            elif sc != 1:
                v = v.astype(np.float64) * sc
            elif ch in 'fg':
                v = v.astype(np.float64)
            d[c] = v
        d['_n'] = len(o)
        out[nm] = d
    meta = {'size': n, 'bad': bad, 'tail': tail, 'fmts': {v[1]: (v[2], v[3]) for v in fmts.values()},
            'counts': {fmts[t][1]: len(lists[t]) for t in fmts if lists[t]}}
    return out, meta


def load(k):
    p = os.path.join(CACHE, f'log{k}.pkl')
    if os.path.exists(p):
        return pickle.load(open(p, 'rb'))
    r = decode(os.path.join(LOGDIR, FILES[k]))
    pickle.dump(r, open(p, 'wb'), protocol=4)
    return r


def sel(d, **kw):
    """filter message dict by column equality (e.g. I=0)"""
    m = np.ones(d['_n'], bool)
    for k, v in kw.items():
        m &= d[k] == v
    return {k: (v[m] if k != '_n' else int(m.sum())) for k, v in d.items()}


if __name__ == '__main__':
    for k in FILES:
        out, meta = load(k)
        print(k, meta['size'], 'badspans', len(meta['bad']), sum(b - a for a, b in meta['bad']), 'tail', meta['tail'],
              'records', sum(meta['counts'].values()), 'types', len(meta['counts']),
              'errs', [n for n, d in out.items() if '_error' in d])
