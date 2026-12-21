"""PG(3,q), q prime: search for a class fixed by g = exp(N), N of type (4), using the values forced by Theorem thm:u4
and the homogeneous-line lemma: chi(l) = 0, the q lines through P0 in pi0 other than l are class lines,
s_P0 = S, n_pi0 = Nn, s_R = x - (S - x)/q on l minus P0, n_sigma = x - (Nn - x)/q on the planes through l other than pi0.
usage: python3 q13_fix4.py q X S Nn SECONDS [quadratic 0/1] [lambda: add diag(1,l,l^2,l^3)]; a class found is saved to class_q<q>_x<X>_type4.json"""
import sys, time, json
from pg3q import PG3q, strong_model
from pg3group import jordan4_exp, torus, group_model
q, x, S, Nn, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
quad = bool(int(sys.argv[6])) if len(sys.argv) > 6 else True
lam = int(sys.argv[7]) if len(sys.argv) > 7 else 1
assert (S - x) % q == 0 and (Nn - x) % q == 0
G = PG3q(q); F = G.F; g = jordan4_exp(F)
P0 = G.pid[(0, 0, 0, 1)]; R = G.pid[(0, 0, 1, 0)]
pl = {p: h for h, p in enumerate(G.planes)}
pi0 = pl[(1, 0, 0, 0)]; sigma = pl[(0, 1, 0, 0)]
ell = next(l for l in G.lines_on_pt[P0] if R in G.lines[l])
other = next(l for l in G.lines_on_pt[P0] if l in G.lines_in_plane[pi0] and l != ell)
assert P0 in G.pts_on_plane[pi0] and R in G.pts_on_plane[pi0] and set(G.lines[ell]) <= set(G.pts_on_plane[sigma])
fix = {('s', P0): S, ('n', pi0): Nn, ('l', ell): 0, ('l', other): 1,
       ('s', R): x - (S - x) // q, ('n', sigma): x - (Nn - x) // q}
t0 = time.time()
fc = bool(int(__import__('os').environ.get('FLAGCUTS', '1')))
if lam == 1: st, L, no = strong_model(G, g, x, secs, fix=fix, quadratic=quad, flagcuts=fc)
else: st, L, no = group_model(G, [g, torus(F, lam)], x, secs, fix=fix, quadratic=quad, flagcuts=fc)
print(f'q={q} x={x} (s_P0,n_pi0)=({S},{Nn}) quadratic={quad} torus elt {lam}: {st} ({no} orbits, {time.time()-t0:.0f}s)', flush=True)
if L:
    json.dump({'q': q, 'x': x, 'lines': [list(G.lines[l]) for l in L], 'points': [list(p) for p in G.pts]},
              open(f'class_q{q}_x{x}_type4.json', 'w'))
    print('saved', len(L), 'lines', flush=True)
