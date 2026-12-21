"""Check the flag relation a(Q)+b(m) = K + (q-1) z(Q,m) and the point/line relations for classes fixed by the full
homology group (centre C=(1,0,0,0), axis H: x0=0), on q=3 (x=5) and trivial classes for q=5."""
import itertools
from pg3q import PG3q, strong_model
for q, xs in ((3, [5, 1, 2]), (5, [1, 2])):
    G = PG3q(q); F = G.F
    mu = next(a for a in range(2, q) if F.order(a) == q - 1)
    A = [[mu, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    C = G.pid[(1, 0, 0, 0)]
    H = next(h for h in range(len(G.planes)) if G.planes[h] == (1, 0, 0, 0))
    Hpts = set(G.pts_on_plane[H]); lip = [set(G.lines_in_plane[h]) for h in range(len(G.planes))]
    for x in xs:
        st, L, _ = strong_model(G, A, x, 60)
        if not L: print(q, x, st); continue
        Ls = set(L); chi = lambda l: int(l in Ls)
        nH = sum(chi(l) for l in G.lines_in_plane[H]); sC = sum(chi(l) for l in G.lines_on_pt[C])
        K = (sC - x + nH) // (q + 1)
        line = lambda P, Q: G.lineid[tuple(sorted(set(G.lines[next(l for l in G.lines_on_pt[P] if Q in G.lines[l])])))]
        T = {Q for Q in Hpts if chi(line(C, Q))}
        ok = True; zvals = {}
        for m in G.lines_in_plane[H]:
            pi = next(h for h in G.planes_on_pt[C] if m in lip[h])
            S_m = chi(m); e_m = sum(1 for Q in G.lines[m] if Q in T)
            for Q in G.lines[m]:
                gen = [l for l in G.lines_on_pt[Q] if l in lip[pi] and l != m and C not in G.lines[l]]
                vals = {chi(l) for l in gen}
                if len(vals) != 1: ok = False
                z = vals.pop(); zvals[(Q, m)] = z
                dQ = sum(chi(l) for l in G.lines_on_pt[Q] if l in lip[H])
                if (dQ - (Q in T)) + (e_m - S_m) != K + (q - 1) * z: ok = False
        print(f'q={q} x={x}: n_H={nH} s_C={sC} K={K}: flag relation {"holds" if ok else "FAILS"}')
