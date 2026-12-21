"""Check the homogeneous-line lemma on classes of PG(3,5) fixed by unipotent elements of type (3,1) (x=13) and (4)
(x=10,16): find P0 (fixed point on every fixed plane), pi0 (fixed plane through every fixed point) and the fixed lines
through P0 in pi0 with only one fixed point and only one fixed plane, and compare both sides of the lemma."""
from pg3q import PG3q, strong_model
from elementsq import representatives
q = 5; G = PG3q(q); reps = representatives(q)
for key, xs in (('ord5 unip(3,1)', [13]), ('ord5 unip(4)', [10, 16])):
    A = reps[key]; pm, lm = G.action(A)
    hid = {tuple(sorted(L)): h for h, L in enumerate(G.pts_on_plane)}
    hm = [hid[tuple(sorted(pm[i] for i in G.pts_on_plane[h]))] for h in range(len(G.planes))]
    fp = [P for P in range(len(G.pts)) if pm[P] == P]; fh = [h for h in range(len(G.planes)) if hm[h] == h]
    P0 = next(P for P in fp if all(P in G.pts_on_plane[h] for h in fh))
    pi0 = next(h for h in fh if all(P in G.pts_on_plane[h] for P in fp))
    homog = [l for l in G.lines_on_pt[P0] if l in G.lines_in_plane[pi0] and lm[l] == l
             and sum(pm[P] == P for P in G.lines[l]) == 1 and sum(hm[h] == h for h in G.planes_on_pt[P0] if l in G.lines_in_plane[h]) == 1]
    for x in xs:
        st, L, _ = strong_model(G, A, x, 120)
        if not L: print(key, x, st); continue
        Ls = set(L); s = sum(l in Ls for l in G.lines_on_pt[P0]); n = sum(l in Ls for l in G.lines_in_plane[pi0])
        res = []
        for l in homog:
            c = int(l in Ls)
            lhs = (s - x - q * c) ** 2 + (n - x - q * c) ** 2; rhs = q * q * (x if c == 0 else q * q + 1 - x)
            res.append((c, lhs == rhs))
        print(f'{key} x={x}: s_P0={s} n_pi0={n}; {len(homog)} homogeneous lines, (chi, lemma holds): {res}', flush=True)
