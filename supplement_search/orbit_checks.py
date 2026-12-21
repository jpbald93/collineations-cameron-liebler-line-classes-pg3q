import sys, time
from pg3q import PG3q, orbit_model, strong_model
from elementsq import representatives
q = int(sys.argv[1]); G = PG3q(q); reps = representatives(q); secs = float(sys.argv[2])
for spec in sys.argv[3:]:
    key, xs = spec.split('@'); name = next(n for n in reps if n.startswith(key))
    for x in map(int, xs.split(',')):
        t0 = time.time(); st, sol, no = strong_model(G, reps[name], x, secs)
        print(f'q={q} {name} x={x}: {st} ({no} orbits, {time.time()-t0:.1f}s)', flush=True)
