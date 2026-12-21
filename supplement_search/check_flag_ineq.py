"""Check the flag inequality (remark after the homogeneous-line lemma) on actual classes and their complements:
for every flag (P, pi) and every line l through P in pi,
  l not in L:  (s_P - x)^2 + (n_pi - x)^2 <= q^2 x,
  l in L:      (s_P - x - q)^2 + (n_pi - x - q)^2 <= q^2 (q^2 + 1 - x),
with equality exactly when k is constant on l minus P and t is constant on the planes through l other than pi."""
import sys, json
from pg3 import PG3
for fn in sys.argv[1:]:
    d = json.load(open(fn)); G = PG3(d['q']); q = G.q
    for comp in (False, True):
        L = set(d['lines']); x = d['x']
        if comp: L = set(range(len(G.lines))) - L; x = q * q + 1 - x
        s = [sum(l in L for l in G.lines_on_pt[P]) for P in range(len(G.pts))]
        n = [sum(l in L for l in G.lines_in_plane[h]) for h in range(len(G.planes))]
        nh = n[0] % (q + 1)
        k = [(s[P] - x + nh) // (q + 1) for P in range(len(G.pts))]; t = [(n[h] - nh) // (q + 1) for h in range(len(G.planes))]
        bad = eq = eq_ok = tot = 0
        for l in range(len(G.lines)):
            c = int(l in L); pts = G.lines[l]; pls = [h for h in G.planes_on_pt[pts[0]] if l in G.lines_in_plane[h]]
            for P in pts:
                for h in pls:
                    tot += 1
                    lhs = (s[P] - x - q * c) ** 2 + (n[h] - x - q * c) ** 2
                    rhs = q * q * (x if c == 0 else q * q + 1 - x)
                    if lhs > rhs: bad += 1
                    homog = len({k[R] for R in pts if R != P}) == 1 and len({t[g] for g in pls if g != h}) == 1
                    if lhs == rhs: eq += 1; eq_ok += homog
                    elif homog: bad += 1
        print(f'{fn}{" (complement)" if comp else ""}: {tot} (P,l,pi) checked, {bad} failures, {eq} equalities (all homogeneous: {eq == eq_ok})', flush=True)
