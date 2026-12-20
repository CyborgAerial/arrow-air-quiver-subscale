"""Run every audit script and write audit_results.txt next to this file.
Usage:  python run_all.py      (needs numpy; first run decodes all seven logs, ~20 s)"""
import subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
out = []
for s in ('dfdec.py', 'inventory.py', 'manual_tables.py', 'extra_checks.py', 'gyro_notch_fft.py', 'vibration_peak_vs_notch.py'):
    r = subprocess.run([sys.executable, str(here / s)], capture_output=True, text=True, cwd=here)
    out.append(f"\n########## {s} (exit {r.returncode}) ##########\n{r.stdout}{r.stderr}")
    print(s, 'exit', r.returncode)
(here / 'audit_results.txt').write_text(''.join(out), encoding='utf-8')
