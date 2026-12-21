"""Order-5 elements of type C1 (I2 + B) in PG(3,9): l1 fixed pointwise, l2 fixed with orbits of length 5.
Theorem C(C1): x = chi(l1)+chi(l2) mod 5, so x=36 -> exactly one of l1,l2 in L; x=37 -> both."""
import sys, time
from pg3q import PG3q, strong_model
from elementsq import representatives
G = PG3q(9); reps = representatives(9); A = reps['ord5 C1']
pm, lm = G.action(A)
fixedpts = [P for P in range(len(G.pts)) if pm[P] == P]
l1 = G.lineid[tuple(sorted(fixedpts))]
l2 = next(l for l in range(len(G.lines)) if lm[l] == l and l != l1 and not set(G.lines[l]) & set(G.lines[l1]))
print('l1', l1, 'l2', l2, flush=True)
secs = float(sys.argv[1])
for x, c1, c2 in [(36, 1, 0), (36, 0, 1), (37, 1, 1)]:
    t0 = time.time(); st, sol, no = strong_model(G, A, x, secs, fix={('l', l1): c1, ('l', l2): c2})
    print(f'ord5 C1 x={x} chi(l1)={c1} chi(l2)={c2}: {st} ({no} orbits, {time.time()-t0:.1f}s)', flush=True)
