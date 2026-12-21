"""Baer involution of PG(3,9): constraints mod 2 on the 130 Baer lines (the lines of the subgeometry PG(3,3)).
For a class L with parameter x fixed by the Baer involution, with f(P) = k_P mod 2 (P in B), g(pi) = t_pi mod 2
(Baer planes) and c(l) = chi(l) on Baer lines:
  (1) c(l) = b + sum_{P in l} f(P),  (2) c(l) = a + sum_{pi > l} g(pi),  (3) f(P) + g(pi) = sum_{P in l in pi} c(l)
over GF(2), with a + b = x, and (4) for skew Baer lines l1, l2: sum over their 16 Baer transversals of c = x + c(l1) + c(l2).
Computes the dimension of the solution space of the homogeneous parts and the affine solution sets for x = 36, 37."""
import itertools, sys
import numpy as np
from pg3 import PG3
G = PG3(3)
nP, nL, nH = len(G.pts), len(G.lines), len(G.planes)
def rank_gf2(rows, ncols):
    M = np.array(rows, dtype=np.uint8) % 2; r = 0; piv = []
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i, c]), None)
        if p is None: continue
        M[[r, p]] = M[[p, r]]
        for i in range(len(M)):
            if i != r and M[i, c]: M[i] ^= M[r]
        piv.append(c); r += 1
    return r, M[:r], piv
# variable order: f (nP), g (nH), c (nL), then constant column
N = nP + nH + nL
def row(): return [0] * (N + 1)
rows = []
for l in range(nL):
    r = row(); r[nP + nH + l] = 1
    for P in G.lines[l]: r[P] = 1
    r[N] = 'b'; rows.append(r)
    r = row(); r[nP + nH + l] = 1
    for h in range(nH):
        if l in G.lines_in_plane[h]: r[nP + h] = 1
    r[N] = 'a'; rows.append(r)
for P in range(nP):
    for h in G.planes_on_pt[P]:
        r = row(); r[P] = 1; r[nP + h] = 1
        for l in G.lines_on_pt[P]:
            if l in G.lines_in_plane[h]: r[nP + nH + l] = 1
        r[N] = 0; rows.append(r)
skew = []
for l1, l2 in itertools.combinations(range(nL), 2):
    if set(G.lines[l1]) & set(G.lines[l2]): continue
    tr = [l for l in range(nL) if set(G.lines[l]) & set(G.lines[l1]) and set(G.lines[l]) & set(G.lines[l2]) and l not in (l1, l2)]
    r = row(); r[nP + nH + l1] ^= 1; r[nP + nH + l2] ^= 1
    for t in tr: r[nP + nH + t] ^= 1
    r[N] = 'x'; rows.append(r)
print('variables', N, 'equations', len(rows), flush=True)
for x in (36, 37):
    for b in (0, 1):
        a = (x - b) % 2
        R = [[v for v in r[:N]] + [{'a': a, 'b': b, 'x': x % 2, 0: 0}[r[N]]] for r in rows]
        rk, M, piv = rank_gf2(R, N + 1)
        incons = N in piv
        rkA, MA, pivA = rank_gf2([r[:N] for r in R], N)
        # dimension of the projection onto c
        cdim = None
        if not incons:
            # solution space dim = N - rkA; projection onto c: compute rank of kernel restricted
            pass
        print(f'x={x} b={b}: rank {rkA}, consistent {not incons}, solution-space dimension {N - rkA}', flush=True)
