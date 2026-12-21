"""PG(3,13), type (4): split the search of q13_fix4.py by which <g>-orbits of lines through P0 outside pi0 are class
lines.  With g = exp(N), these 169 lines form 13 orbits; s_P0 = 13 + 13 m, so m orbits are in L.  The centraliser of g
and the torus act on the 13 orbits; cubes are the orbit choices up to that action.
usage: [FLAGCUTS=1] [CUBES=i,j] python3 q13_cubes4.py X S Nn SECONDS [first last]"""
import sys, os, time, itertools, json
from pg3q import PG3q, strong_model, orbits
from pg3group import jordan4_exp, torus
x, S, Nn, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
q = int(os.environ.get('Q', '13')); G = PG3q(q); F = G.F; g = jordan4_exp(F)
P0 = G.pid[(0, 0, 0, 1)]; R = G.pid[(0, 0, 1, 0)]
pl = {p: h for h, p in enumerate(G.planes)}; pi0 = pl[(1, 0, 0, 0)]; sigma = pl[(0, 1, 0, 0)]
ell = next(l for l in G.lines_on_pt[P0] if R in G.lines[l])
other = next(l for l in G.lines_on_pt[P0] if l in G.lines_in_plane[pi0] and l != ell)
pm, lm = G.action(g); lorb, lrep = orbits(lm)
out_lines = [l for l in G.lines_on_pt[P0] if l not in G.lines_in_plane[pi0]]
orbs = sorted({lrep[l] for l in out_lines}); assert len(orbs) == q
rep_line = {o: next(l for l in out_lines if lrep[l] == o) for o in orbs}
# normaliser elements: torus and centraliser I + bN + cN^2 + dN^3 (as matrices with N e_i = e_{i+1})
def mat_poly(b, c, d):
    co = {0: 1, 1: b, 2: c, 3: d}
    return [[co[i - j] if i >= j else 0 for j in range(4)] for i in range(4)]
w = next(a for a in range(1, q) if F.order(a) == q - 1)
gens = [torus(F, w), mat_poly(0, 1, 0), mat_poly(1, 0, 0), mat_poly(0, 0, 1)]
perms = []
for M in gens:
    pM, lM = G.action(M)
    perm = {}
    for o in orbs:
        img = lrep[lM[rep_line[o]]]; assert img in orbs, 'not normalising'
        perm[o] = img
    perms.append([orbs.index(perm[o]) for o in orbs])
m = (S - q) // q
seen, reps = set(), []
for T in itertools.combinations(range(q), m):
    T = frozenset(T)
    if T in seen: continue
    reps.append(sorted(T)); st = [T]; seen.add(T)
    while st:
        U = st.pop()
        for p in perms:
            V = frozenset(p[i] for i in U)
            if V not in seen: seen.add(V); st.append(V)
print(f'q={q} x={x} (s,n)=({S},{Nn}): {m} of {q} orbits through P0 in L; {len(reps)} cubes', flush=True)
only = os.environ.get('CUBES', '')
a, z = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, len(reps))
todo = [int(t) for t in only.split(',') if t] if only else range(a, min(z, len(reps)))
fc = bool(int(os.environ.get('FLAGCUTS', '1')))
for ci in todo:
    fix = {('s', P0): S, ('n', pi0): Nn, ('l', ell): 0, ('l', other): 1,
           ('s', R): x - (S - x) // q, ('n', sigma): x - (Nn - x) // q}
    for i, o in enumerate(orbs): fix[('l', rep_line[o])] = int(i in reps[ci])
    # equality propagation: chi is now known on every line through P0; for a plane pi through P0 the pencil count
    # p(P0,pi), hence n_pi, is determined, and where the flag inequality is tight the lines of the pencil outside
    # (inside) L are homogeneous, which fixes s on their other points and n on their other planes
    chi = {}
    for l in G.lines_on_pt[P0]:
        if l in G.lines_in_plane[pi0]: chi[l] = 0 if l == ell else 1
        else: chi[l] = int(orbs.index(lrep[l]) in reps[ci])
    extra = 0
    for h in G.planes_on_pt[P0]:
        pen = [l for l in G.lines_on_pt[P0] if l in G.lines_in_plane[h]]
        pp = sum(chi[l] for l in pen); nn = (q + 1) * pp - S + x
        for c in (0, 1):
            lhs = (S - x - q * c) ** 2 + (nn - x - q * c) ** 2
            rhs = q * q * (x if c == 0 else q * q + 1 - x)
            if lhs != rhs or not any(chi[l] == c for l in pen): continue
            if (S - x) % q or (nn - x) % q: extra = -1; break      # homogeneity impossible: cube infeasible
            sR = x - (S - x) // q if c == 0 else x + q + (q + x - S) // q
            nS = x - (nn - x) // q if c == 0 else x + q + (q + x - nn) // q
            for l in pen:
                if chi[l] != c: continue
                for key, val in [(('s', Rp), sR) for Rp in G.lines[l] if Rp != P0] + \
                                [(('n', h2), nS) for h2 in G.planes_on_pt[P0] if h2 != h and l in G.lines_in_plane[h2]]:
                    if key in fix and fix[key] != val: extra = -1; break       # two tight flags disagree
                    if key not in fix: fix[key] = val; extra += 1
                if extra == -1: break
            if extra == -1: break
        if extra == -1: break
    if extra == -1:
        print(f'cube {ci} {reps[ci]}: INFEASIBLE (tight flag inequalities force inconsistent or non-integral values)', flush=True); continue
    # pencil-identity check on every line l through P0: all planes through l contain P0, so their t is known, and the
    # pencil identity gives V_l = sum of k^2 over the q points of l other than P0, whose sum sigma_l is known
    N0 = q * q + q + 1
    nvals = {}
    for h in G.planes_on_pt[P0]:
        pen = [l for l in G.lines_on_pt[P0] if l in G.lines_in_plane[h]]
        nvals[h] = (q + 1) * sum(chi[l] for l in pen) - S + x
    nhs = {v % (q + 1) for v in nvals.values()}
    vbad = len(nhs) != 1
    if not vbad:
        nh = nhs.pop(); a_, b_ = x - nh, nh; k0 = (S - x + nh) // (q + 1)
        klo, khi = -((x - nh) // (q + 1)) - 1, (N0 - x + nh) // (q + 1) + 1
        Rf = lambda c: a_ * (a_ + q) + b_ * (b_ + q) + q * (q + 1) ** 2 * c
        for l in G.lines_on_pt[P0]:
            c = chi[l]; sig = b_ + q * c - k0
            pls = [h for h in G.planes_on_pt[P0] if l in G.lines_in_plane[h]]
            if Rf(c) % (q + 1): vbad = True; break
            V = Rf(c) // (q + 1) - sum(((nvals[h] - nh) // (q + 1)) ** 2 for h in pls) - k0 ** 2
            # max sum of squares of q integers in [klo,khi] with sum sig
            best = None
            for j in range(q + 1):
                rest = sig - j * khi - (q - j - 1) * klo if j < q else None
                if j == q:
                    if sig == q * khi: best = max(best or 0, q * khi * khi)
                elif klo <= rest <= khi:
                    v = j * khi * khi + (q - j - 1) * klo * klo + rest * rest; best = v if best is None else max(best, v)
            if best is None or q * V < sig * sig or (V - sig) % 2 or V > best: vbad = True; break
    if vbad:
        print(f'cube {ci} {reps[ci]}: INFEASIBLE (pencil identity on a line through P0)', flush=True); continue
    if os.environ.get('DRY'): print(f'cube {ci} {reps[ci]}: {extra} propagated fixings', flush=True); continue
    t0 = time.time(); st, L, no = strong_model(G, g, x, secs, fix=fix, flagcuts=fc)
    print(f'cube {ci} {reps[ci]}: {st} {time.time() - t0:.0f}s ({extra} propagated fixings)', flush=True)
    if L:
        print('!!! FEASIBLE', flush=True)
        json.dump({'q': q, 'x': x, 'lines': [list(G.lines[l]) for l in L]}, open(f'class_q{q}_x{x}_type4.json', 'w'))
