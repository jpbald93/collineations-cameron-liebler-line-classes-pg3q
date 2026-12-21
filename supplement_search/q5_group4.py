"""PG(3,5) / general prime q: classes fixed by <exp(N), diag(1,l,l^2,l^3)> with N of type (4)."""
import sys, time
from pg3q import PG3q
from pg3group import group_model, jordan4_exp, torus
q = int(sys.argv[1]); xs = [int(v) for v in sys.argv[2].split(',')]; secs = float(sys.argv[3])
G = PG3q(q); F = G.F; g = jordan4_exp(F)
lams = [int(v) for v in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(1, q)
for lam in lams:
    o = F.order(lam)
    for x in xs:
        mats = [g] if lam == 1 else [g, torus(F, lam)]
        t0 = time.time(); st, L, no = group_model(G, mats, x, secs)
        print(f'q={q} x={x} torus order {o}: {st} ({no} line orbits, {time.time()-t0:.1f}s)', flush=True)
