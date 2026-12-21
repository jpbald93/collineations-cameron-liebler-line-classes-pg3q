"""PG(3,9), element g = I2 + B of order 5, type (C1): g fixes l1 = <e1,e2> pointwise and l2 = <e3,e4>, and has two
orbits of length 5 on the points of l2.  The 100 lines meeting l1 and l2 form 20 <g>-orbits (P, j): P in l1, j = orbit
on l2.  Theorem C (C1) and the transversal lemma give: x = 36 -> exactly one of l1, l2 in L and 9 class orbits among
the 20; x = 37 -> both in L and 11 class orbits.  The normaliser (GL(2,9) on l1, GF(81)* and Frobenius on l2) acts on
the 20 orbits as PGL(2,9) x C2; we split by the class orbits up to this group.
usage: [FLAGCUTS=1] [CUBES=i,j] python3 q9_c1_cubes.py X SECONDS [first last]"""
import sys, os, time, itertools
from pg3q import PG3q, strong_model, orbits
from elementsq import representatives, Ext, blockdiag

G = PG3q(9); F = G.F; A = representatives(9)['ord5 C1']
pm, lm = G.action(A); lorb, lrep = orbits(lm)
l1 = G.lineid[tuple(sorted({G.pid[G.norm(v)] for v in [(a, b, 0, 0) for a in range(9) for b in range(9) if (a, b) != (0, 0)]}))]
l2 = G.lineid[tuple(sorted({G.pid[G.norm(v)] for v in [(0, 0, a, b) for a in range(9) for b in range(9) if (a, b) != (0, 0)]}))]
L1, L2 = G.lines[l1], G.lines[l2]
porb_l2 = {}
for Q in L2:
    o = [Q]; R = pm[Q]
    while R != Q: o.append(R); R = pm[R]
    porb_l2[Q] = min(o)
reps2 = sorted(set(porb_l2.values())); assert len(reps2) == 2
def line_through(P, Q): return next(l for l in G.lines_on_pt[P] if Q in G.lines[l])
pairs = [(P, j) for P in L1 for j in range(2)]
pair_line = {}
for P in L1:
    for Q in L2:
        pair_line.setdefault((P, reps2.index(porb_l2[Q])), line_through(P, Q))
assert all(len({lrep[line_through(P, Q)] for Q in L2 if reps2.index(porb_l2[Q]) == j}) == 1 for P in L1 for j in range(2))
# normaliser generators
w = next(a for a in range(1, 9) if F.order(a) == 8)
I2 = [[1, 0], [0, 1]]
gens = [blockdiag([[w, 0], [0, 1]], I2), blockdiag([[1, 1], [0, 1]], I2), blockdiag([[0, 1], [1, 0]], I2)]
E = Ext(F, 2)
c = next(v for v in ([a, b] for a in range(9) for b in range(9)) if any(v) and all(E.pw(v, 80 // r) != [1, 0] for r in (2, 5)))
gens.append(blockdiag(I2, E.matrix(c)))
cols = []
for i in range(2):
    e = [0, 0]; e[i] = 1; cols.append(E.pw(e, 9))
gens.append(blockdiag(I2, [[cols[j][i] for j in range(2)] for i in range(2)]))
idx = {p: i for i, p in enumerate(pairs)}
perms = []
for M in gens:
    pmM, _ = G.action(M)
    perm = []
    for (P, j) in pairs:
        Q = next(Q for Q in L2 if reps2.index(porb_l2[Q]) == j)
        perm.append(idx[(pmM[P], reps2.index(porb_l2[pmM[Q]]))])
    # sanity: M normalises <g> on these orbits (image of an orbit is an orbit)
    perms.append(perm)
def apply(perm, mask):
    out = 0
    for i in range(20):
        if mask >> i & 1: out |= 1 << perm[i]
    return out
def cube_reps(k):
    seen = set(); reps = []
    for S in itertools.combinations(range(20), k):
        mask = sum(1 << i for i in S)
        if mask in seen: continue
        reps.append(mask); stack = [mask]; seen.add(mask)
        while stack:
            m = stack.pop()
            for p in perms:
                n = apply(p, m)
                if n not in seen: seen.add(n); stack.append(n)
    return reps

if __name__ == '__main__':
    x, secs = int(sys.argv[1]), float(sys.argv[2])
    k = {36: 9, 37: 11}[x]; chis = [(1, 0), (0, 1)] if x == 36 else [(1, 1)]
    cr = cube_reps(k); cubes = [(ch, m) for ch in chis for m in cr]
    print(f'x={x}: {len(cr)} transversal patterns up to the normaliser, {len(cubes)} cubes', flush=True)
    only = os.environ.get('CUBES', '')
    a, z = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, len(cubes))
    todo = [int(t) for t in only.split(',') if t] if only else range(a, min(z, len(cubes)))
    fc = bool(int(os.environ.get('FLAGCUTS', '0')))
    for ci in todo:
        (c1, c2), mask = cubes[ci]
        fix = {('l', l1): c1, ('l', l2): c2}
        for i, pr in enumerate(pairs): fix[('l', pair_line[pr])] = mask >> i & 1
        if os.environ.get('NH'): fix[('nh', 0)] = int(os.environ['NH'])
        t0 = time.time(); st, sol, no = strong_model(G, A, x, secs, fix=fix, flagcuts=fc, moments=bool(int(os.environ.get('MOM', '0'))), params={'random_seed': int(os.environ.get('SEED', '0'))})
        print(f'cube {ci}: {st} {time.time() - t0:.1f}s', flush=True)
        if sol: print('!!! FEASIBLE', ci, flush=True)
