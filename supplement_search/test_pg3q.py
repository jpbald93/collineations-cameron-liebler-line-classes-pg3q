import time, sys
from pg3q import PG3q, orbit_model
from elementsq import representatives
q = int(sys.argv[1]); t0 = time.time(); G = PG3q(q)
print(f'PG(3,{q}): {len(G.pts)} points, {len(G.lines)} lines, built in {time.time()-t0:.1f}s', flush=True)
assert all(len(L) == q + 1 for L in G.lines) and all(len(G.lines_in_plane[h]) == q*q+q+1 for h in range(len(G.planes)))
reps = representatives(q)
for name, A in reps.items():
    pm, lm = G.action(A)
    print(name, 'perm ok', len(set(lm)) == len(lm))
for spec in sys.argv[2:]:
    key, x, secs = spec.split(':'); x = int(x)
    name = next(n for n in reps if n.startswith(key))
    t0 = time.time(); st, sol, no = orbit_model(G, reps[name], x, float(secs))
    print(f'{name} x={x}: {st} ({no} line orbits, {time.time()-t0:.1f}s)', flush=True)
