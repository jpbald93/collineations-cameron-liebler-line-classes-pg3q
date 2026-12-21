"""PG(3,9), order 7, x=37: second pass on undecided two-sided cubes with 'multiset' constraints.
In a cube, for each line P0Q the 8 values of k on P0Q minus {P0,Q} have known sum and sum of squares and lie in a range
fixed by the flags (R,<P0,m>) (q9_ord7_precheck3.py); so their multiset is one of a short list.  Here this list is
imposed as a table constraint on the counts of each value (with indicator variables k_R == v), and dually for t on the
8 planes through each line m of H0 other than H0 and <P0,m>.  All known values (s_Q, n_pi, n-hat) are fixed as well.
usage: [FLAGCUTS=1] CUBES=i,j,... python3 q9_ord7_mset.py X S0 N0 SECONDS"""
import sys, os, time
from itertools import combinations_with_replacement
from collections import Counter
from q9_ord7_cubes import G, A, P0, H0, lrep, lorb, cubes, thru, inH
from pg3q import strong_model
from ortools.sat.python import cp_model
x, s0, n0, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
q = 9; N = q * q + q + 1
cs = cubes(s0 // 7, n0 // 7, 'both')
HP = list(G.pts_on_plane[H0]); Hset = set(HP); HL = list(G.lines_in_plane[H0])
trace = {l: next(Q for Q in G.lines[l] if Q in Hset) for l in G.lines_on_pt[P0]}
line_P0 = {trace[l]: l for l in G.lines_on_pt[P0]}
lines_through = {Q: [l for l in HL if Q in G.lines[l]] for Q in HP}
plane_of = {}
for h in G.planes_on_pt[P0]:
    m_ = next(l for l in HL if l in G.lines_in_plane[h]); plane_of[m_] = h
_ms = {}
def msets(vals, sm, sq):
    key = (tuple(vals), sm, sq)
    if key not in _ms:
        _ms[key] = [c for c in combinations_with_replacement(vals, 8) if sum(c) == sm and sum(v * v for v in c) == sq]
    return _ms[key]
def data(ci):
    S, T = cs[ci]; S, T = set(S), set(T)
    Aq = {trace[l] for l in G.lines_on_pt[P0] if lrep[l] in S}; B = {l for l in HL if lrep[l] in T}
    sQ = {Q: (q + 1) * sum(1 for l in lines_through[Q] if l in B) - n0 + x for Q in HP}
    nm = {m: (q + 1) * sum(1 for Q in G.lines[m] if Q in Aq) - s0 + x for m in HL}
    nh = n0 % (q + 1); a, b = x - nh, nh
    R = lambda c: a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * c
    k0 = (s0 - x + nh) // (q + 1); tH = (n0 - nh) // (q + 1)
    kQ = {Q: (sQ[Q] - x + nh) // (q + 1) for Q in HP}; tm = {m: (nm[m] - nh) // (q + 1) for m in HL}
    klo, khi = -((x - nh) // (q + 1)) - 1, (N - x + nh) // (q + 1) + 1
    tlo, thi = -1, (N - nh) // (q + 1) + 1
    FK, FT = {}, {}
    for Q in HP:
        c = int(Q in Aq); sig = b + q * c - k0 - kQ[Q]
        V = R(c) // (q + 1) - sum(tm[m] ** 2 for m in lines_through[Q]) - k0 ** 2 - kQ[Q] ** 2
        ts = [tm[m] for m in lines_through[Q]]
        vals = [k for k in range(klo, khi + 1) if all(c <= k + t <= q + c for t in ts)]
        FK[Q] = (vals, msets(vals, sig, V))
    for m in HL:
        c = int(m in B); tau = a + q * c - tH - tm[m]
        W = R(c) // (q + 1) - tH ** 2 - tm[m] ** 2 - sum(kQ[Q] ** 2 for Q in G.lines[m])
        ks = [kQ[Q] for Q in G.lines[m]]
        vals = [t for t in range(tlo, thi + 1) if all(c <= k + t <= q + c for k in ks)]
        FT[m] = (vals, msets(vals, tau, W))
    return S, T, Aq, B, sQ, nm, nh, FK, FT
def run(ci):
    S, T, Aq, B, sQ, nm, nh, FK, FT = data(ci)
    if any(not v[1] for v in FK.values()) or any(not v[1] for v in FT.values()): return 'INFEASIBLE (no multiset)', 0
    fix = {('nh', 0): nh}
    for i in thru: fix[('l', lorb[i][0])] = int(i in S)
    for i in inH: fix[('l', lorb[i][0])] = int(i in T)
    for Q in HP: fix[('s', Q)] = sQ[Q]
    for m in HL: fix[('n', plane_of[m])] = nm[m]
    fc = bool(int(os.environ.get('FLAGCUTS', '1')))
    mdl, y, lo, kv, tv, prep, hrep, nhv = strong_model(G, A, x, secs, fix=fix, flagcuts=fc, build_only=2)
    done_k, done_t = set(), set()
    ind = {}
    def indicator(var, key, v):
        if (key, v) not in ind:
            e = mdl.NewBoolVar(''); mdl.Add(var == v).OnlyEnforceIf(e); mdl.Add(var != v).OnlyEnforceIf(e.Not()); ind[(key, v)] = e
        return ind[(key, v)]
    for Q in HP:
        lineQ = line_P0[Q]; key = frozenset(prep[R] for R in G.lines[lineQ] if R not in (P0, Q))
        if lrep[lineQ] in done_k: continue
        done_k.add(lrep[lineQ])
        vals, ms = FK[Q]; Rs = [R for R in G.lines[lineQ] if R not in (P0, Q)]
        for R in Rs: mdl.AddLinearConstraint(kv[prep[R]], vals[0], vals[-1])
        cnt = []
        for v in vals:
            cv = mdl.NewIntVar(0, 8, ''); mdl.Add(cv == sum(indicator(kv[prep[R]], ('k', prep[R]), v) for R in Rs)); cnt.append(cv)
        mdl.AddAllowedAssignments(cnt, [tuple(Counter(mm)[v] for v in vals) for mm in ms])
    for m in HL:
        if lrep[m] in done_t: continue
        done_t.add(lrep[m])
        vals, ms = FT[m]; hs = [h for h in G.planes_on_pt[G.lines[m][0]] if m in G.lines_in_plane[h] and h != H0 and h != plane_of[m]]
        assert len(hs) == 8
        for h in hs: mdl.AddLinearConstraint(tv[hrep[h]], vals[0], vals[-1])
        cnt = []
        for v in vals:
            cv = mdl.NewIntVar(0, 8, ''); mdl.Add(cv == sum(indicator(tv[hrep[h]], ('t', hrep[h]), v) for h in hs)); cnt.append(cv)
        mdl.AddAllowedAssignments(cnt, [tuple(Counter(mm)[v] for v in vals) for mm in ms])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 1
    t0 = time.time(); st = sv.Solve(mdl)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): print('!!! FEASIBLE', ci, flush=True)
    return sv.StatusName(st), time.time() - t0
if __name__ == '__main__':
    todo = [int(c) for c in os.environ['CUBES'].split(',') if c]
    for ci in todo:
        t0 = time.time(); st, ts = run(ci)
        nk = 0
        print(f'cube {ci}: {st} {ts:.1f}s (total {time.time() - t0:.1f}s)', flush=True)
