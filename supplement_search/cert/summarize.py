"""Summarise cert_runs/*/results.tsv: for each family, how many instances are verified UNSAT, and which are not.
usage: python3 cert/summarize.py [WORK]"""
import sys, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from instances import FAMILIES
work = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('WORK', 'cert_runs')
for fam, (n, _) in FAMILIES.items():
    p = os.path.join(work, fam, 'results.tsv')
    if not os.path.exists(p): print(f'{fam:20s} not run'); continue
    best = {}
    for line in open(p):
        f = line.rstrip('\n').split('\t')
        if len(f) < 4: continue
        if best.get(f[0], ('', ''))[1] != 'VERIFIED': best[f[0]] = (f[1], f[2])
    ver = sorted(k for k, v in best.items() if v[1] == 'VERIFIED')
    sat = sorted(k for k, v in best.items() if v[0] == 'SATISFIABLE')
    other = sorted(k for k, v in best.items() if v[1] != 'VERIFIED' and v[0] != 'SATISFIABLE')
    print(f'{fam:20s} {len(ver)} of {n} verified UNSAT' + (f'; {len(other)} not yet: {other[:10]}' if other else '')
          + (f'; SATISFIABLE (would contradict the claim): {sat}' if sat else ''))
