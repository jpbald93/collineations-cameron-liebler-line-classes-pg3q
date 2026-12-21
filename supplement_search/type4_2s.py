"""Two-sided split for type (4) with fast pencil-identity prechecks (any prime q).
Fix TA (which <g>-orbits of lines through P0 outside pi0 are class orbits; from env TA, or all choices) and TB (which
orbits of lines of pi0 not through P0 are class orbits).  Then chi is known on all lines through P0 and in pi0, so
n_pi (pi through P0), s_Q (Q in pi0), n-hat, k_P0, t_pi, k_Q are known.  Checks, per orbit representative:
  V: for each line l through P0, the pencil identity gives sum of k^2 over the q points of l other than P0, with known
     sum; Cauchy-Schwarz, parity and range must allow it;
  W: for each line m of pi0 not through P0, the pencil identity gives sum of t^2 over the q planes through m other than
     pi0, with known sum; same tests.
Survivors are passed to CP-SAT with all known values fixed (and the tight-flag propagation of q13_cubes4_2s.py).
v0.8 (SHARP=1, the default): the range of k on l is sharpened by the flags (R, h), h through l, where
k_R + t_h = p(R,h) lies in [chi(l), q + chi(l)], and dually for t on the planes through m by the flags (Q', sigma),
Q' on m; and the sum and sum of squares must be those of q integers in that range (exact dynamic programming).
usage: Q=17 TA=0,1,... python3 type4_2s.py X S Nn SECONDS     (DRY=1: checks only)"""
import sys, os, time, itertools, json
from pg3q import PG3q, strong_model, orbits
from pg3group import jordan4_exp
x, S, Nn, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
q = int(os.environ.get('Q', '13')); N0 = q * q + q + 1
G = PG3q(q); F = G.F; g = jordan4_exp(F)
P0 = G.pid[(0, 0, 0, 1)]; R0 = G.pid[(0, 0, 1, 0)]
pl = {p: h for h, p in enumerate(G.planes)}; pi0 = pl[(1, 0, 0, 0)]; sigma = pl[(0, 1, 0, 0)]
ell = next(l for l in G.lines_on_pt[P0] if R0 in G.lines[l])
pm, lm = G.action(g); lorb, lrep = orbits(lm); porb, prep = orbits(pm)
hid = {tuple(sorted(L)): h for h, L in enumerate(G.pts_on_plane)}
hm = [hid[tuple(sorted(pm[i] for i in G.pts_on_plane[h]))] for h in range(len(G.planes))]
horb, hrep = orbits(hm)
Lpi0 = set(G.lines_in_plane[pi0])
outA = [l for l in G.lines_on_pt[P0] if l not in Lpi0]; inB = [l for l in G.lines_in_plane[pi0] if P0 not in G.lines[l]]
orbA = sorted({lrep[l] for l in outA}); orbB = sorted({lrep[l] for l in inB})
mA, mB = (S - q) // q, (Nn - q) // q
def cat_line(l):
    """category of a line through P0 or in pi0: ('ell'), ('one') for class lines through P0 in pi0, ('A', i), ('B', j)"""
    if l == ell: return ('ell',)
    if P0 in G.lines[l] and l in Lpi0: return ('one',)
    if lrep[l] in orbA: return ('A', orbA.index(lrep[l]))
    return ('B', orbB.index(lrep[l]))
# P0 side: plane orbit reps through P0, their pencils at P0
planes_P0 = sorted({hrep[h] for h in G.planes_on_pt[P0]})
rep_plane = {o: next(h for h in G.planes_on_pt[P0] if hrep[h] == o) for o in planes_P0}
pen_P0 = {o: [cat_line(l) for l in G.lines_on_pt[P0] if l in G.lines_in_plane[rep_plane[o]]] for o in planes_P0}
lines_P0_reps = {}
for l in G.lines_on_pt[P0]: lines_P0_reps.setdefault(lrep[l], l)
planes_thru = {l: [hrep[h] for h in G.planes_on_pt[P0] if l in G.lines_in_plane[h]] for l in lines_P0_reps.values()}
# pi0 side: point orbit reps in pi0 (other than P0), their pencils in pi0
pts_pi0 = sorted({prep[Q] for Q in G.pts_on_plane[pi0] if Q != P0})
rep_pt = {o: next(Q for Q in G.pts_on_plane[pi0] if prep[Q] == o) for o in pts_pi0}
pen_pi0 = {o: [cat_line(l) for l in G.lines_on_pt[rep_pt[o]] if l in Lpi0] for o in pts_pi0}
linesB_reps = {j: next(l for l in inB if lrep[l] == orbB[j]) for j in range(q)}
pts_on_B = {j: [prep[Q] for Q in G.lines[linesB_reps[j]]] for j in range(q)}
def chi_of(cat, TA, TB):
    if cat[0] == 'ell': return 0
    if cat[0] == 'one': return 1
    return int(cat[1] in (TA if cat[0] == 'A' else TB))
def maxsq(n, total, lo, hi):
    best = None
    for j in range(n + 1):
        if j == n:
            if total == n * hi: best = max(best or 0, n * hi * hi)
            continue
        rest = total - j * hi - (n - j - 1) * lo
        if lo <= rest <= hi:
            v = j * hi * hi + (n - j - 1) * lo * lo + rest * rest; best = v if best is None else max(best, v)
    return best
SHARP = int(os.environ.get('SHARP', '1'))
_reach = {}
def reach(n, vals):
    key = (n, tuple(sorted(vals)))
    if key not in _reach:
        cur = {(0, 0)}
        for _ in range(n): cur = {(s_ + v, t_ + v * v) for s_, t_ in cur for v in key[1]}
        _reach[key] = cur
    return _reach[key]
def ok_values(n, total, sq, lo, hi):
    mx = maxsq(n, total, lo, hi)
    return mx is not None and n * sq >= total * total and (sq - total) % 2 == 0 and sq <= mx
def check(TA, TB):
    nv = {o: (q + 1) * sum(chi_of(c, TA, TB) for c in pen_P0[o]) - S + x for o in planes_P0}
    sv = {o: (q + 1) * sum(chi_of(c, TA, TB) for c in pen_pi0[o]) - Nn + x for o in pts_pi0}
    if any(not 0 <= v <= N0 for v in nv.values()) or any(not 0 <= v <= N0 for v in sv.values()): return 'range'
    nhs = {v % (q + 1) for v in nv.values()} | {(x - v) % (q + 1) for v in sv.values()} | {Nn % (q + 1)}
    if len(nhs) != 1: return 'nhat'
    nh = nhs.pop(); a, b = x - nh, nh
    Rf = lambda c: a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * c
    k0 = (S - x + nh) // (q + 1); tpi0 = (Nn - nh) // (q + 1)
    klo, khi = -((x - nh) // (q + 1)) - 1, (N0 - x + nh) // (q + 1) + 1
    tlo, thi = -1, (N0 - nh) // (q + 1) + 1
    for o, l in lines_P0_reps.items():
        c = chi_of(cat_line(l), TA, TB)
        if Rf(c) % (q + 1): return 'V'
        V = Rf(c) // (q + 1) - sum(((nv[h] - nh) // (q + 1)) ** 2 for h in planes_thru[l]) - k0 ** 2
        if SHARP:
            ts = [(nv[h] - nh) // (q + 1) for h in planes_thru[l]]
            vals = range(max(klo, c - min(ts)), min(khi, q + c - max(ts)) + 1)
            if (b + q * c - k0, V) not in reach(q, vals): return 'V'
        elif not ok_values(q, b + q * c - k0, V, klo, khi): return 'V'
    for j in range(q):
        c = int(j in TB)
        if Rf(c) % (q + 1): return 'W'
        kq = [(sv[o] - x + nh) // (q + 1) for o in pts_on_B[j]]
        W = Rf(c) // (q + 1) - tpi0 ** 2 - sum(k * k for k in kq)
        if SHARP:
            vals = range(max(tlo, c - min(kq)), min(thi, q + c - max(kq)) + 1)
            if (a + q * c - tpi0, W) not in reach(q, vals): return 'W'
        elif not ok_values(q, a + q * c - tpi0, W, tlo, thi): return 'W'
    return None

if __name__ == '__main__':
    TA = set(int(v) for v in os.environ['TA'].split(','))
    t0 = time.time(); reasons = {}; surv = []
    for TB in itertools.combinations(range(q), mB):
        TBs = set(TB); r = check(TA, TBs)
        if r: reasons[r] = reasons.get(r, 0) + 1
        else: surv.append(TB)
    print(f'q={q} x={x} (S,N)=({S},{Nn}) TA={sorted(TA)}: {len(surv)} of {sum(reasons.values()) + len(surv)} TB survive '
          f'the checks ({time.time() - t0:.0f}s); pruned {reasons}', flush=True)
    if os.environ.get('DRY'): print('SURV', surv); sys.exit()
    base = {('s', P0): S, ('n', pi0): Nn, ('l', ell): 0, ('s', R0): x - (S - x) // q, ('n', sigma): x - (Nn - x) // q}
    def tight(sv, nv, c):
        return (sv - x - q * c) ** 2 + (nv - x - q * c) ** 2 == q * q * (x if c == 0 else q * q + 1 - x)
    def propagate(chi, fix):
        def setv(key, val):
            if key in fix and fix[key] != val: return False
            fix[key] = val; return True
        for h in G.planes_on_pt[P0]:
            pen = [l for l in G.lines_on_pt[P0] if l in G.lines_in_plane[h]]
            pp = sum(chi[l] for l in pen); nn = (q + 1) * pp - S + x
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
        for Qp in G.pts_on_plane[pi0]:
            if Qp == P0: continue
            pen = [l for l in G.lines_on_pt[Qp] if l in Lpi0]
            pp = sum(chi[l] for l in pen); sv_ = (q + 1) * pp - Nn + x
            if not setv(('s', Qp), sv_): return False
            for c in (0, 1):
                if not tight(sv_, Nn, c) or not any(chi[l] == c for l in pen): continue
                if (sv_ - x) % q or (Nn - x) % q: return False
                sR = x - (sv_ - x) // q if c == 0 else x + q + (q + x - sv_) // q
                nS = x - (Nn - x) // q if c == 0 else x + q + (q + x - Nn) // q
                for l in pen:
                    if chi[l] != c: continue
                    for Rp in G.lines[l]:
                        if Rp != Qp and not setv(('s', Rp), sR): return False
                    for h2 in G.planes_on_pt[Qp]:
                        if h2 != pi0 and l in G.lines_in_plane[h2] and not setv(('n', h2), nS): return False
        return True
    stats = {}
    only = [int(v) for v in os.environ.get('SUBS', '').split(',') if v]
    for i, TB in enumerate(surv):
        if only and i not in only: continue
        TBs = set(TB); chi = {}
        for l in set(G.lines_on_pt[P0]) | Lpi0: chi[l] = chi_of(cat_line(l), TA, TBs)
        fix = dict(base)
        for l, v in chi.items(): fix[('l', l)] = v
        if not propagate(chi, fix):
            st = 'INFEASIBLE(prop)'; sec = 0.0
        else:
            mom = bool(int(os.environ.get('MOM', '0')))
            if mom: fix[('nh', 0)] = Nn % (q + 1)
            t1 = time.time(); st, L, no = strong_model(G, g, x, secs, fix=fix, flagcuts=bool(int(os.environ.get('FC', '1'))), moments=mom,
                                                       params={'random_seed': int(os.environ.get('SEED', '0'))}); sec = time.time() - t1
            if L:
                print('!!! FEASIBLE', flush=True)
                json.dump({'q': q, 'x': x, 'lines': [list(G.lines[l]) for l in L]}, open(f'class_q{q}_x{x}_type4.json', 'w'))
        stats[st] = stats.get(st, 0) + 1
        print(f'sub {i} TB={list(TB)}: {st} {sec:.0f}s', flush=True)
        if st in ('OPTIMAL', 'FEASIBLE'): break
    print('summary', stats, flush=True)
