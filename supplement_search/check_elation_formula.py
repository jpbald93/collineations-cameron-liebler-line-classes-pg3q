"""Check the per-line formula sum_{Q in m} d_Q^2 = F(chi(m)) of the elation proof on trivial classes invariant under
an elation (centre C, axis H) in PG(3,5) and PG(3,7)."""
from fractions import Fraction as Fr
from pg3 import PG3
from elements import action
from elation import F
for q in (5, 7):
    G = PG3(q)
    A = [[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]          # elation: fixes vectors with x2 = 0 ... check below
    ptmap, linemap = action(G, A)
    fixedpts = [P for P in range(len(G.pts)) if ptmap[P] == P]
    H = next(h for h in range(len(G.planes)) if set(G.pts_on_plane[h]) == set(fixedpts))
    # centre: the point fixed by every plane through it... the image of A - I
    C = G.pid[(1, 0, 0, 0)]
    assert C in G.pts_on_plane[H]
    lip = [set(G.lines_in_plane[h]) for h in range(len(G.planes))]
    P = next(P for P in fixedpts if P != C)
    pi = next(h for h in G.planes_on_pt[C] if P not in G.pts_on_plane[h])
    classes = {'star(C)': G.lines_on_pt[C], 'line(H)': G.lines_in_plane[H], 'star(P), P in H': G.lines_on_pt[P],
               'line(pi), pi through C': G.lines_in_plane[pi],
               'star(P) + line(pi)': sorted(set(G.lines_on_pt[P]) | set(G.lines_in_plane[pi]))}
    for name, L in classes.items():
        Ls = set(L); assert all(linemap[l] in Ls for l in L)
        x = 2 if '+' in name else 1
        chi = lambda l: 1 if l in Ls else 0
        nH = sum(chi(l) for l in G.lines_in_plane[H])
        dQ = {Q: sum(chi(l) for l in G.lines_on_pt[Q] if l in lip[H]) for Q in G.pts_on_plane[H]}
        d = dQ[C]
        ok = True
        for m in G.lines_in_plane[H]:
            if C in G.lines[m]: continue
            if sum(dQ[Q] ** 2 for Q in G.lines[m]) != F(q, x, nH, d, chi(m)): ok = False
        print(f'q={q} {name}: x={x} n_H={nH} d_C={d}: per-line formula {"holds" if ok else "FAILS"}')
