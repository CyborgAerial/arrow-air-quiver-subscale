"""Per-log inventory: integrity, messages, modes, arming, key parameters, logger drops."""
import numpy as np, sys
from dfdec import load, FILES
KEYS = ['INS_HNTCH_ENABLE','INS_HNTCH_MODE','INS_HNTCH_REF','INS_HNTCH_OPTS','INS_HNTCH_FREQ','INS_HNTCH_BW','INS_HNTCH_ATT',
        'INS_HNTCH_HMNCS','INS_HNTCH_FM_RAT','INS_GYRO_FILTER','ATC_RAT_RLL_FLTD','ATC_RAT_PIT_FLTD','ATC_RAT_RLL_FLTT','ATC_RAT_YAW_FLTE','INS_RAW_LOG_OPT','INS_LOG_BAT_MASK',
        'PSC_ACCZ_P','PSC_ACCZ_I','PSC_ACCZ_D','ATC_RAT_YAW_P','ATC_RAT_YAW_I','ATC_RAT_RLL_P','ATC_RAT_RLL_I','ATC_RAT_RLL_D','ATC_RAT_PIT_P','ATC_RAT_PIT_D',
        'BATT_CAPACITY','BATT_LOW_MAH','BATT_CRT_MAH','BATT_AMP_PERVLT','BATT_AMP_OFFSET','BATT_VOLT_MULT','BATT_ARM_VOLT','BATT_LOW_VOLT','BATT_CRT_VOLT',
        'BATT_FS_LOW_ACT','BATT_FS_CRT_ACT','BATT_MONITOR','MOT_THST_HOVER','MOT_SPIN_MIN','MOT_SPIN_MAX','MOT_SPIN_ARM','MOT_PWM_MIN','MOT_PWM_MAX','MOT_THST_EXPO',
        'MOT_BAT_VOLT_MAX','MOT_BAT_VOLT_MIN','FRAME_CLASS','FRAME_TYPE','SERVO1_FUNCTION','SERVO2_FUNCTION','SERVO3_FUNCTION','SERVO4_FUNCTION',
        'COMPASS_DISBLMSK','COMPASS_USE','COMPASS_USE2','COMPASS_USE3','AUTOTUNE_AGGR','EK3_IMU_MASK','LOG_BITMASK','MOT_PWM_TYPE','SERVO_BLH_MASK','SERVO_DSHOT_RATE']
for k in FILES:
    o, m = load(k)
    print(f"\n===== LOG {k} size {m['size']} bad {m['bad']} =====")
    # time span
    t = np.concatenate([o[n]['TimeUS'] for n in ('ATT','BAT','CTUN') if n in o])
    print('TimeUS span %.2f - %.2f s' % (t.min()/1e6, t.max()/1e6))
    for n in ('ATT','RATE','CTUN','BAT','VIBE','GYR','FTN','FTNS','FCNS','FCN','PIDR','PIDA','PSCN','PSCE','PSCD','RCOU','MOTB','XKF1','XKF3','XKF4','GPS','GPA','MAG','DSF','POWR','BCL','ESC','RPM','ARM','EV','ERR','MODE','MSG','PARM','ISBH'):
        if n in o: print(f"  {n}:{o[n]['_n']}", end='')
    print()
    for a,b in zip(o['MSG']['TimeUS'], o['MSG']['Message']):
        if not b.startswith('CAN['): print('  MSG %.2f %s' % (a/1e6, b))  # skip periodic CAN node stats
    md = o['MODE']
    for i in range(md['_n']): print('  MODE %.2f mode=%d rsn=%d' % (md['TimeUS'][i]/1e6, md['Mode'][i], md['Rsn'][i]))
    if 'ARM' in o:
        a = o['ARM']
        for i in range(a['_n']): print('  ARM %.2f state=%d' % (a['TimeUS'][i]/1e6, a['ArmState'][i]))
    if 'EV' in o:
        print('  EV', [(round(float(a)/1e6,2), int(b)) for a,b in zip(o['EV']['TimeUS'], o['EV']['Id'])])
    if 'ERR' in o:
        print('  ERR', [(round(float(a)/1e6,2), int(b), int(c)) for a,b,c in zip(o['ERR']['TimeUS'], o['ERR']['Subsys'], o['ERR']['ECode'])])
    p = o['PARM']
    hist = {}
    for tt, nm, v in zip(p['TimeUS'], p['Name'], p['Value']):
        hist.setdefault(nm, []).append((tt/1e6, float(v)))
    print('  PARM count', p['_n'], 'unique', len(hist))
    for kk in KEYS:
        if kk in hist:
            h = hist[kk]
            vals = [h[0]] + [x for i, x in enumerate(h[1:]) if x[1] != h[i][1]]
            s = '%g' % vals[0][1] + ''.join(' -> %g@%.1f' % (v, tt) for tt, v in vals[1:])
            print(f'    {kk} = {s}')
    # any param that changed within log after first 5s
    ch = [(nm, h) for nm, h in hist.items() if len(set(v for _, v in h)) > 1]
    print('  changed in-log:', [(nm, [round(v, 5) for _, v in h]) for nm, h in ch][:40])
    d = o['DSF']
    print('  DSF fields', m['fmts']['DSF'][1], 'Dp first/last', d['Dp'][0], d['Dp'][-1], 'max', d['Dp'].max(), 'n increments', int((np.diff(d['Dp'].astype(np.int64)) > 0).sum()),
          'sum pos diffs', int(np.clip(np.diff(d['Dp'].astype(np.int64)), 0, None).sum()))
