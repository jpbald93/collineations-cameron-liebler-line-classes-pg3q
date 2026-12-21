"""Run the type4_2s.py checks (DRY) for a list of TA cubes in one process.
usage: Q=13 python3 type4_dry_all.py X S Nn TAFILE|all"""
import sys, itertools, time
tafile = sys.argv[4]; sys.argv = sys.argv[:4] + ['0']
exec(open('type4_2s.py').read().split("if __name__ == '__main__':")[0])
if tafile == 'all':
    TAs = [(i, c) for i, c in enumerate(itertools.combinations(range(q), mA))]
else:
    TAs = [(int(l.split()[0]), tuple(map(int, l.split()[1].split(',')))) for l in open(tafile) if l.strip()]
tot = 0; allsurv = []
for i, TA in TAs:
    t0 = time.time(); reasons = {}; surv = []
    for TB in itertools.combinations(range(q), mB):
        r = check(set(TA), set(TB))
        if r: reasons[r] = reasons.get(r, 0) + 1
        else: surv.append(TB)
    tot += len(surv); allsurv += [(i, TB) for TB in surv]
    print(f'TA cube {i} {list(TA)}: {len(surv)} TB survive ({time.time() - t0:.0f}s); pruned {reasons}', flush=True)
print(f'total survivors {tot}', flush=True)
print('SURV', allsurv, flush=True)
