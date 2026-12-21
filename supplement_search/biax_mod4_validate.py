"""Find classes in PG(3,q) (q = 3, 5) invariant under the biaxial involution and check the transversal mod-4 condition:
for a transversal T = PQ with chi = chi(T), K = (b + q chi - k_P - k_Q)/2, T' = (a + q chi - t1 - t2)/2 (t1, t2 the two
fixed planes through T), M = R(chi)/(q+1) - (k_P^2 + k_Q^2 + t1^2 + t2^2): M is even and M/2 = K + T' (mod 2)."""
import sys, itertools
from pg3q import PG3q, strong_model
from elementsq import representatives
for q, xs in ((3, (5,)), (5, (10, 12, 13))):
    G = PG3q(q); A = representatives(q)['ord2 biaxial']; N = q * q + q + 1
    pm, _ = G.action(A)
    fixed = [P for P in range(len(G.pts)) if pm[P] == P]
    # axes: the two fixed lines all of whose points are fixed
    axes = [l for l in range(len(G.lines)) if all(pm[P] == P for P in G.lines[l])]
    l1, l2 = axes[:2]; assert len(axes) == 2
    for x in xs:
        for extra in ({}, {('l', l1): 1}, {('l', l1): 0}):
            st, sol, _ = strong_model(G, A, x, 120, fix=extra)
            if not sol: print(f'q={q} x={x} {extra}: {st}'); continue
            L = set(sol)
            s = [sum(1 for l in G.lines_on_pt[P] if l in L) for P in range(len(G.pts))]
            n = [sum(1 for l in G.lines_in_plane[h] if l in L) for h in range(len(G.planes))]
            nh = n[0] % (q + 1); a, b = x - nh, nh
            k = [(v - x + nh) // (q + 1) for v in s]; t = [(v - nh) // (q + 1) for v in n]
            R = lambda c: a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * c
            ok = True; cnt = 0
            for P in G.lines[l1]:
                for Q in G.lines[l2]:
                    T = next(l for l in G.lines_on_pt[P] if Q in G.lines[l]); c = int(T in L)
                    h1 = next(h for h in G.planes_on_pt[P] if all(R_ in G.pts_on_plane[h] for R_ in G.lines[l2]))
                    h2 = next(h for h in G.planes_on_pt[Q] if all(R_ in G.pts_on_plane[h] for R_ in G.lines[l1]))
                    t1, t2 = t[h1], t[h2]
                    K = b + q * c - k[P] - k[Q]; Tp = a + q * c - t1 - t2
                    M = R(c) // (q + 1) - (k[P] ** 2 + k[Q] ** 2 + t1 ** 2 + t2 ** 2)
                    good = K % 2 == 0 and Tp % 2 == 0 and M % 2 == 0 and (M // 2 - K // 2 - Tp // 2) % 2 == 0
                    ok &= good; cnt += 1
            print(f'q={q} x={x} {extra}: class found, chi(l1)={int(l1 in L)} chi(l2)={int(l2 in L)}; mod-4 condition on all {cnt} transversals: {ok}', flush=True)
