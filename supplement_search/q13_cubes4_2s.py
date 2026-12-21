"""PG(3,13), type (4), two-sided split: fix which <g>-orbits of lines through P0 outside pi0 AND which orbits of lines
in pi0 not through P0 are class lines (13 + 13 orbits), up to the normaliser.  Then chi is known on every line through
P0 and every line in pi0, so p(P0,pi) and p(Q,pi0) are determined for all planes pi through P0 and points Q of pi0;
where a flag inequality is tight, the corresponding pencil lines are homogeneous, which fixes s and n on their other
points and planes (or shows the cube infeasible).  Remaining cubes go to CP-SAT.
usage: [CUBES=...] python3 q13_cubes4_2s.py X S Nn SECONDS [first last]"""
import sys, os, time, itertools, json
from pg3q import PG3q, strong_model, orbits
from pg3group import jordan4_exp, torus
x, S, Nn, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
q = 13; G = PG3q(q); F = G.F; g = jordan4_exp(F)
P0 = G.pid[(0, 0, 0, 1)]; R = G.pid[(0, 0, 1, 0)]
pl = {p: h for h, p in enumerate(G.planes)}; pi0 = pl[(1, 0, 0, 0)]; sigma = pl[(0, 1, 0, 0)]
ell = next(l for l in G.lines_on_pt[P0] if R in G.lines[l])
pm, lm = G.action(g); lorb, lrep = orbits(lm)
L_in_pi0 = set(G.lines_in_plane[pi0])
outA = [l for l in G.lines_on_pt[P0] if l not in L_in_pi0]
inB = [l for l in G.lines_in_plane[pi0] if P0 not in G.lines[l]]
orbA = sorted({lrep[l] for l in outA}); orbB = sorted({lrep[l] for l in inB}); assert len(orbA) == len(orbB) == q
def mat_poly(b, c, d):
    co = {0: 1, 1: b, 2: c, 3: d}
    return [[co[i - j] if i >= j else 0 for j in range(4)] for i in range(4)]
w = next(a for a in range(1, q) if F.order(a) == q - 1)
gens = [torus(F, w), mat_poly(0, 1, 0), mat_poly(1, 0, 0), mat_poly(0, 0, 1)]
repA = {o: next(l for l in outA if lrep[l] == o) for o in orbA}; repB = {o: next(l for l in inB if lrep[l] == o) for o in orbB}
perms = []
for M in gens:
    _, lM = G.action(M)
    pa = [orbA.index(lrep[lM[repA[o]]]) for o in orbA]; pb = [orbB.index(lrep[lM[repB[o]]]) for o in orbB]
    perms.append((pa, pb))
mA, mB = (S - q) // q, (Nn - q) // q
seen, reps = set(), []
for TA in itertools.combinations(range(q), mA):
    for TB in itertools.combinations(range(q), mB):
        key = (frozenset(TA), frozenset(TB))
        if key in seen: continue
        reps.append((sorted(TA), sorted(TB))); st = [key]; seen.add(key)
        while st:
            a, b = st.pop()
            for pa, pb in perms:
                k2 = (frozenset(pa[i] for i in a), frozenset(pb[i] for i in b))
                if k2 not in seen: seen.add(k2); st.append(k2)
print(f'q=13 x={x} (s,n)=({S},{Nn}): {mA}+{mB} orbits; {len(reps)} two-sided cubes', flush=True)
base = {('s', P0): S, ('n', pi0): Nn, ('l', ell): 0, ('s', R): x - (S - x) // q, ('n', sigma): x - (Nn - x) // q}
def tight(sv, nv, c):
    return (sv - x - q * c) ** 2 + (nv - x - q * c) ** 2 == q * q * (x if c == 0 else q * q + 1 - x)
def propagate(chi, fix):
    """apply tight flags at (P0, pi) for planes pi through P0 and at (Q, pi0) for points Q of pi0"""
    def setv(key, val):
        if key in fix and fix[key] != val: return False
        fix[key] = val; return True
    for h in G.planes_on_pt[P0]:
        pen = [l for l in G.lines_on_pt[P0] if l in G.lines_in_plane[h]]
        pp = sum(chi[l] for l in pen); nn = (q + 1) * pp - S + x
        if not 0 <= nn <= q * q + q + 1: return False
        if not setv(('n', h), nn): return False
        for c in (0, 1):
            if not tight(S, nn, c) or not any(chi[l] == c for l in pen): continue
            if (S - x) % q or (nn - x) % q: return False
            sR = x - (S - x) // q if c == 0 else x + q + (q + x - S) // q
            nS = x - (nn - x) // q if c == 0 else x + q + (q + x - nn) // q
            for l in pen:
                if chi[l] != c: continue
                for Rp in G.lines[l]:
                    if Rp != P0 and not setv(('s', Rp), sR): return False
                for h2 in G.planes_on_pt[P0]:
                    if h2 != h and l in G.lines_in_plane[h2] and not setv(('n', h2), nS): return False
    for Q in G.pts_on_plane[pi0]:
        if Q == P0: continue
        pen = [l for l in G.lines_on_pt[Q] if l in L_in_pi0]
        pp = sum(chi[l] for l in pen); sv = (q + 1) * pp - Nn + x
        if not 0 <= sv <= q * q + q + 1: return False
        if not setv(('s', Q), sv): return False
        for c in (0, 1):
            if not tight(sv, Nn, c) or not any(chi[l] == c for l in pen): continue
            if (sv - x) % q or (Nn - x) % q: return False
            sR = x - (sv - x) // q if c == 0 else x + q + (q + x - sv) // q
            nS = x - (Nn - x) // q if c == 0 else x + q + (q + x - Nn) // q
            for l in pen:
                if chi[l] != c: continue
                for Rp in G.lines[l]:
                    if Rp != Q and not setv(('s', Rp), sR): return False
                for h2 in G.planes_on_pt[Q]:
                    if h2 != pi0 and l in G.lines_in_plane[h2] and not setv(('n', h2), nS): return False
    return True
only = os.environ.get('CUBES', '')
a0, z0 = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, len(reps))
todo = [int(t) for t in only.split(',') if t] if only else range(a0, min(z0, len(reps)))
stats = {'prop': 0, 'INFEASIBLE': 0, 'UNKNOWN': 0, 'FEASIBLE': 0}
for ci in todo:
    TA, TB = reps[ci]
    chi = {}
    for l in G.lines_on_pt[P0]:
        chi[l] = (0 if l == ell else 1) if l in L_in_pi0 else int(orbA.index(lrep[l]) in TA)
    for l in inB: chi[l] = int(orbB.index(lrep[l]) in TB)
    fix = dict(base)
    for l, v in chi.items(): fix[('l', l)] = v
    if not propagate(chi, fix):
        stats['prop'] += 1; print(f'cube {ci}: INFEASIBLE by propagation', flush=True); continue
    if os.environ.get('DRY'): print(f'cube {ci}: {len(fix)} fixings', flush=True); continue
    t0 = time.time(); st, L, no = strong_model(G, g, x, secs, fix=fix, flagcuts=True)
    stats['FEASIBLE' if L else st if st in stats else 'UNKNOWN'] += 1
    print(f'cube {ci}: {st} {time.time() - t0:.0f}s ({len(fix)} fixings)', flush=True)
    if L:
        print('!!! FEASIBLE', flush=True)
        json.dump({'q': q, 'x': x, 'lines': [list(G.lines[l]) for l in L]}, open(f'class_q13_x{x}_type4.json', 'w'))
print('summary', stats, flush=True)
