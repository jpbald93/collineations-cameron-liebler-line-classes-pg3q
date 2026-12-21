"""Tests of the OPB model (pbmodel.py): stored classes satisfy every constraint, perturbed line sets do not, and CP-SAT
(as an independent sanity check, without certificates) finds the OPB instances feasible or infeasible as expected.
usage: python3 cert/validate.py [quick|full]"""
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from pg3q import PG3q
from pg3group import jordan4_exp
from pbmodel import PBModel, check_assignment, solve_with_cpsat
here = os.path.join(os.path.dirname(__file__), '..')
ok = True
def report(name, cond):
    global ok
    ok &= cond; print(f"{'PASS' if cond else 'FAIL'}  {name}", flush=True)
def load(fn, G):
    d = json.load(open(os.path.join(here, fn)))
    lid = {tuple(sorted(l)): i for i, l in enumerate(G.lines)}
    return d['x'], [l if isinstance(l, int) else lid[tuple(sorted(l))] for l in d['lines']]
# 1. trivial group: every stored class satisfies the flag model; a perturbed set does not
for ext in (False, True):
  for q, fn in ((3, 'class_q3_x5.json'), (5, 'class_q5_x10.json'), (5, 'class_q5_x12.json'), (5, 'class_q5_x13.json')):
    G = PG3q(q); I = [[int(i == j) for j in range(4)] for i in range(4)]
    x, L = load(fn, G); M = PBModel(G, I, x, q, extended=ext); text = M.opb()
    report(f'{fn} ({"extended" if ext else "pure"}): all constraints hold', check_assignment(text, M.assignment(L)) == 0)
    if not ext:
        report(f'{fn} minus one line: some constraint fails', check_assignment(text, M.assignment(L[1:])) > 0)
# 2. PG(3,5), element of type (4): the class with x = 10 satisfies the model with the fixings of its subproblem
G5 = PG3q(5); g5 = jordan4_exp(G5.F); x, L = load('class_q5_x10_type4.json', G5)
M5 = PBModel(G5, g5, x, 5, extended=True); val = M5.assignment(L)
P0 = G5.pid[(0, 0, 0, 1)]; pi0 = {p: h for h, p in enumerate(G5.planes)}[(1, 0, 0, 0)]
fix = {l: int(l in set(L)) for l in set(G5.lines_on_pt[P0]) | set(G5.lines_in_plane[pi0])}
text5 = M5.opb(fix, [(G5.lines_on_pt[P0], sum(1 for l in G5.lines_on_pt[P0] if l in set(L))),
                     (G5.lines_in_plane[pi0], sum(1 for l in G5.lines_in_plane[pi0] if l in set(L)))])
report('PG(3,5) type (4) class x=10 satisfies its subproblem', check_assignment(text5, val) == 0)
fix_bad = dict(fix); l1 = next(l for l in G5.lines_on_pt[P0] if l not in G5.lines_in_plane[pi0]); fix_bad[l1] = 1 - fix[l1]
report('... and violates a subproblem with one orbit flipped', check_assignment(M5.opb(fix_bad), val) > 0)
t0 = time.time(); st = solve_with_cpsat(text5, 120)
report(f'CP-SAT on that OPB instance: {st} ({time.time() - t0:.1f}s)', st in ('OPTIMAL', 'FEASIBLE'))
# 3. PG(3,9), order 7: trivial classes satisfy the model; a wrong parameter fails
from q9_ord7_cubes import G as G9, A as A7, P0 as P9, H0 as H9
for xx, L, name in ((1, G9.lines_on_pt[P9], 'star(P0)'), (2, list(G9.lines_on_pt[P9]) + list(G9.lines_in_plane[H9]), 'star(P0)+line(H0)')):
    M = PBModel(G9, A7, xx, 9, extended=True)
    report(f'PG(3,9) order 7: {name} with x={xx} satisfies the extended model', check_assignment(M.opb(), M.assignment(L)) == 0)
    M = PBModel(G9, A7, xx + 1, 9)
    report(f'PG(3,9) order 7: {name} with x={xx + 1} violates it', check_assignment(M.opb(), M.assignment(L)) > 0)
# 3b. several generators: PG(3,5), <g, torus>: the OPB model agrees with CP-SAT's own orbit model (group_model)
from pg3group import group_model, torus
for lam in (2, 4):
    for xx in (10, 13):
        M = PBModel(G5, [g5, torus(G5.F, lam)], xx, 5, extended=True)
        st_opb = solve_with_cpsat(M.opb(), 120); st_ref = group_model(G5, [g5, torus(G5.F, lam)], xx, 120)[0]
        feas = lambda s: s in ('OPTIMAL', 'FEASIBLE')
        report(f'PG(3,5) <g, torus(order {G5.F.order(lam)})>, x={xx}: OPB {st_opb}, reference model {st_ref}',
               st_opb != 'UNKNOWN' and st_ref != 'UNKNOWN' and feas(st_opb) == feas(st_ref))
if len(sys.argv) > 1 and sys.argv[1] == 'full':
    # 4. known-infeasible instances should come out infeasible (CP-SAT here; certificates need RoundingSat + VeriPB)
    sys.argv = ['instances.py']
    from instances import family
    for fam, idx in (('q9_ord13', 0), ('q9_c2_x37', 0), ('q9_ord7_x37', 0)):
        os.environ['CERT_MODEL'] = 'extended'
        name, text = next((n, t) for i, (n, t) in enumerate(family(fam)) if i == idx)
        t0 = time.time(); st = solve_with_cpsat(text, 600)
        report(f'{name}: CP-SAT {st} ({time.time() - t0:.0f}s)', st == 'INFEASIBLE')
print('ALL PASSED' if ok else 'SOME TESTS FAILED')
