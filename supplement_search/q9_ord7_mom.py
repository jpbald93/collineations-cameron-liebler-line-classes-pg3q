"""Second pass for undecided order-7 cubes in PG(3,9): the two-sided cube with all known values fixed (EXTRA), the flag
cuts, and the redundant plane/point moment identities (strong_model(..., moments=True)); MSET=1 adds the multiset
tables of q9_ord7_mset.py.  usage: CUBES=i,j,... [MSET=1] [FLAGCUTS=0|1] python3 q9_ord7_mom.py X S0 N0 SECONDS"""
import sys, os, time
sys.argv, args = sys.argv[:1] + sys.argv[1:5], sys.argv
exec(open('q9_ord7_mset.py').read().split("def run(ci):")[0])
from ortools.sat.python import cp_model
def run2(ci):
    S, T, Aq, B, sQ, nm, nh, FK, FT = data(ci)
    if any(not v[1] for v in FK.values()) or any(not v[1] for v in FT.values()): return 'INFEASIBLE (no multiset)', 0
    fix = {('nh', 0): nh}
    for i in thru: fix[('l', lorb[i][0])] = int(i in S)
    for i in inH: fix[('l', lorb[i][0])] = int(i in T)
    for Q in HP: fix[('s', Q)] = sQ[Q]
    for m in HL: fix[('n', plane_of[m])] = nm[m]
    fc = bool(int(os.environ.get('FLAGCUTS', '1')))
    mdl, y, lo, kv, tv, prep, hrep, nhv = strong_model(G, A, x, secs, fix=fix, flagcuts=fc, build_only=2, moments=bool(int(os.environ.get('MOM', '1'))))
    if int(os.environ.get('MSET', '0')):
        ind = {}
        def indicator(var, key, v):
            if (key, v) not in ind:
                e = mdl.NewBoolVar(''); mdl.Add(var == v).OnlyEnforceIf(e); mdl.Add(var != v).OnlyEnforceIf(e.Not()); ind[(key, v)] = e
            return ind[(key, v)]
        dk = set()
        for Q in HP:
            lq = line_P0[Q]
            if lrep[lq] in dk: continue
            dk.add(lrep[lq]); vals, ms = FK[Q]; Rs = [R for R in G.lines[lq] if R not in (P0, Q)]
            cnt = []
            for v in vals:
                cv = mdl.NewIntVar(0, 8, ''); mdl.Add(cv == sum(indicator(kv[prep[R]], ('k', prep[R]), v) for R in Rs)); cnt.append(cv)
            for R in Rs: mdl.AddLinearConstraint(kv[prep[R]], vals[0], vals[-1])
            mdl.AddAllowedAssignments(cnt, [tuple(Counter(mm)[v] for v in vals) for mm in ms])
        dt = set()
        for m in HL:
            if lrep[m] in dt: continue
            dt.add(lrep[m]); vals, ms = FT[m]
            hs = [h for h in G.planes_on_pt[G.lines[m][0]] if m in G.lines_in_plane[h] and h != H0 and h != plane_of[m]]
            cnt = []
            for v in vals:
                cv = mdl.NewIntVar(0, 8, ''); mdl.Add(cv == sum(indicator(tv[hrep[h]], ('t', hrep[h]), v) for h in hs)); cnt.append(cv)
            for h in hs: mdl.AddLinearConstraint(tv[hrep[h]], vals[0], vals[-1])
            mdl.AddAllowedAssignments(cnt, [tuple(Counter(mm)[v] for v in vals) for mm in ms])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = int(os.environ.get('WORKERS', '1'))
    if os.environ.get('LIN'): sv.parameters.linearization_level = int(os.environ['LIN'])
    if os.environ.get('SEED'): sv.parameters.random_seed = int(os.environ['SEED'])
    t0 = time.time(); st = sv.Solve(mdl)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print('!!! FEASIBLE', ci, flush=True)
    return sv.StatusName(st), time.time() - t0
if __name__ == '__main__':
    for ci in [int(c) for c in os.environ['CUBES'].split(',') if c]:
        st, ts = run2(ci)
        print(f'cube {ci}: {st} {ts:.1f}s', flush=True)
