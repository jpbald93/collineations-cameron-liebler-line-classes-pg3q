"""Restart strategy for the hard x=37 biaxial subproblems: short runs with fresh random seeds, round after round,
skipping subproblems already shown infeasible (by any log that biax_status.py reads).
usage: python3 biax_lottery.py WORKER NWORKERS SECONDS ROUNDS"""
import sys, os, subprocess, re
w, nw, secs, rounds = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
tasks = [(0, '1:1', s) for s in (36, 56, 76)] + [(1, '1:1', s) for s in (36, 56, 76)] + \
        [(2, '6:1', s) for s in (31, 51, 71)] + [(3, '6:1', s) for s in (31, 51, 71)]
def closed():
    out = subprocess.run(['python3', 'biax_status.py'], capture_output=True, text=True).stdout
    done = set()
    for l in out.splitlines():
        m = re.match(r'config (\d) nh=(\d) e=(\d): whole=(\w+); by s: \{(.*)\}', l)
        if not m: continue
        c = int(m.group(1))
        for kv in m.group(5).split(','):
            if kv.strip():
                s, v = kv.split(':');
                if v.strip(" '") == 'INFEASIBLE': done.add((c, int(s)))
    return done
for r in range(rounds):
    for i, (c, sub, s) in enumerate(tasks):
        if i % nw != w or (c, s) in closed(): continue
        seed = 1000 * (r + 1) + 17 * i + 1 + int(os.environ.get('SEEDOFF', '0'))
        env = dict(os.environ, CUBES=str(c), SUB=sub, SPLITS='1', SVALS=str(s), MOM='1', SEED=str(seed))
        log = f'biax_mom_x37_c{c}_lot_s{s}_seed{seed}.log'
        with open(log, 'w') as f:
            subprocess.run(['python3', 'q9_biax2.py', '37', str(secs)], env=env, stdout=f, stderr=subprocess.STDOUT)
        print(f'round {r} config {c} s={s} seed {seed}: ' + open(log).read().split('\n')[1].strip(), flush=True)
