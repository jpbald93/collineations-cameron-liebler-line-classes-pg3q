"""Collect the status of the PG(3,9) order-7 cube split from all logs: x = 36, (70, 56) (default) or x = 37, (56, 21)
(argument 37).
A cube counts as decided if some log reports it INFEASIBLE (a FEASIBLE line would be printed separately)."""
import re, glob, sys
X = sys.argv[1] if len(sys.argv) > 1 else '36'
if X == '36':
    logs = ['split_x36_bg0.log', 'q9_fc_cubes_hard.log', 'q9_fc_cubes_sample.log'] + sorted(glob.glob('split_x36_bg1*.log')) + sorted(glob.glob('pass*_x36*.log'))
else:
    logs = sorted(glob.glob('split_x37_*.log')) + sorted(glob.glob('pass*_x37*.log'))
status = {}
for fn in logs:
    try: txt = open(fn).read()
    except FileNotFoundError: continue
    if 'FEASIBLE' in txt.replace('INFEASIBLE', ''): print('!!! a FEASIBLE line in', fn)
    for m in re.finditer(r'cube (\d+): (\w+)', txt):
        c, st = int(m.group(1)), m.group(2)
        if status.get(c) != 'INFEASIBLE': status[c] = st
# cubes pruned by the planar prechecks (q9_ord7_precheck.py, q9_ord7_precheck2.py, q9_ord7_precheck3.py) are infeasible by the identities
pre = {'36': 'q9_x36_precheck2.log', '37': 'q9_x37_precheck3.log'}[X]
pruned = 0
try:
    surv2 = {int(v) for v in open(pre).read().split('SURVIVORS3 ' if 'precheck3' in pre else 'SURVIVORS2 ')[1].split(',') if v.strip()}
    for c in range(9438):
        if c not in surv2 and status.get(c) != 'INFEASIBLE':
            status[c] = 'INFEASIBLE'; pruned += 1
except FileNotFoundError:
    surv2 = None
print(f'precheck: {9438 - len(surv2) if surv2 is not None else 0} cubes pruned by the identities ({pruned} of them not run by the solver)')
done = sorted(status)
inf = [c for c in done if status[c] == 'INFEASIBLE']; und = [c for c in done if status[c] != 'INFEASIBLE']
# ranges of cubes run
ranges, start = [], None
for c in range(9439):
    if c in status and start is None: start = c
    if c not in status and start is not None: ranges.append((start, c - 1)); start = None
print(f'cubes run: {len(done)} of 9438 ({len(inf)} infeasible, {len(und)} undecided)')
remaining = [c for c in range(9438) if c not in status]
open(f'x{X}_remaining.txt', 'w').write(','.join(map(str, remaining)))
print(f'not yet run (precheck survivors): {len(remaining)} (listed in x{X}_remaining.txt)')
print('undecided:', ','.join(map(str, und)))
