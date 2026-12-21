"""Validate the lex-leader encoding (strong_model(..., symperms=...)): in PG(3,5), classes with x = 10, 13 invariant under
the biaxial involution exist; every blockdiag(M1, M2) commutes with it, so adding lex-leader constraints for many such
elements must keep the model feasible."""
import random, time
from pg3q import PG3q, strong_model
from elementsq import representatives, blockdiag
G = PG3q(5); F = G.F; A = representatives(5)['ord2 biaxial']; print(A)
random.seed(1)
def rand_gl2():
    while True:
        a, b, c, d = (random.randrange(5) for _ in range(4))
        if (a * d - b * c) % 5: return [[a, b], [c, d]]
perms = [G.action(blockdiag(rand_gl2(), rand_gl2()))[1] for _ in range(40)]
for x in (10, 13):
    for k in (0, 5, 40):
        t0 = time.time(); st, sol, no = strong_model(G, A, x, 300, symperms=perms[:k] if k else None)
        print(f'x={x} with {k} lex-leader permutations: {st} ({time.time() - t0:.1f}s)', flush=True)
