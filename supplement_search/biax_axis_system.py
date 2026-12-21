"""Biaxial involution in PG(3,9), axes l1, l2, transversal pattern chi(PQ) = [P in A] xor [Q in B].
With n-hat fixed, the potentials on the axes satisfy a small system:
  t(pi_P) = p(P, pi_P) - k_P,  t(sigma_Q) = p(Q, sigma_Q) - k_Q   (pi_P = <P, l2>, sigma_Q = <l1, Q>; both pencils are
  transversals, so these p are known),
  sum_P k_P = b + 9 chi1,  sum_Q k_Q = b + 9 chi2,
  pencil identity on l1:  sum_P k_P^2 + sum_Q t(sigma_Q)^2 = R(chi1)/10,
  pencil identity on l2:  sum_Q k_Q^2 + sum_P t(pi_P)^2 = R(chi2)/10,
  flags (P, sigma_Q): 0 <= k_P + t(sigma_Q) <= 10, parity chi1 + chi(PQ); flags (Q, pi_P): 0 <= k_Q + t(pi_P) <= 10,
  parity chi2 + chi(PQ); and s_P, s_Q, n in [0, 91].
Enumerates all solutions (CP-SAT); each one fixes s and n on all 20 axis points and 20 fixed planes.
usage: python3 biax_axis_system.py X CONFIG NH E  (CONFIG index as in q9_biax2.py)"""
import sys
from ortools.sat.python import cp_model
q, N0 = 9, 91
def solve(x, c1, c2, Aset, Bset, nh, e, limit=100000):
    a, b = x - nh, nh
    R = lambda c: a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * c
    if R(c1) % 10 or R(c2) % 10: return []
    chi = [[int(i in Aset) ^ int(j in Bset) for j in range(10)] for i in range(10)]
    pP = [sum(chi[i]) for i in range(10)]                  # p(P_i, pi_P_i)
    pQ = [sum(chi[i][j] for i in range(10)) for j in range(10)]   # p(Q_j, sigma_Q_j)
    m = cp_model.CpModel()
    kmin, kmax = -(x - nh) // 10 - 1, (N0 - x + nh) // 10 + 1
    kP = [m.NewIntVar(kmin, kmax, f'kP{i}') for i in range(10)]
    kQ = [m.NewIntVar(kmin, kmax, f'kQ{j}') for j in range(10)]
    uP = [m.NewIntVar(-30, 30, '') for _ in range(10)]; uQ = [m.NewIntVar(-30, 30, '') for _ in range(10)]
    for i in range(10): m.Add(kP[i] == 2 * uP[i] + (int(i in Aset) + e) % 2)
    for j in range(10): m.Add(kQ[j] == 2 * uQ[j] + (int(j in Bset) + nh - e) % 2)
    m.Add(sum(kP) == b + q * c1); m.Add(sum(kQ) == b + q * c2)
    sq = lambda v: (lambda s: (m.AddMultiplicationEquality(s, [v, v]), s)[1])(m.NewIntVar(0, 2000, ''))
    tS = [pQ[j] - kQ[j] for j in range(10)]; tP = [pP[i] - kP[i] for i in range(10)]
    tSv = [m.NewIntVar(-50, 50, '') for _ in range(10)]; tPv = [m.NewIntVar(-50, 50, '') for _ in range(10)]
    for j in range(10): m.Add(tSv[j] == tS[j])
    for i in range(10): m.Add(tPv[i] == tP[i])
    m.Add(sum(sq(v) for v in kP) + sum(sq(v) for v in tSv) == R(c1) // 10)
    m.Add(sum(sq(v) for v in kQ) + sum(sq(v) for v in tPv) == R(c2) // 10)
    for i in range(10):
        m.Add(x - nh + 10 * kP[i] >= 0); m.Add(x - nh + 10 * kP[i] <= N0)       # s_P
        m.Add(nh + 10 * tPv[i] >= 0); m.Add(nh + 10 * tPv[i] <= N0)             # n(pi_P)
        for j in range(10):
            pv = kP[i] + tSv[j]; m.Add(pv >= 0); m.Add(pv <= 10)
            w = m.NewIntVar(-10, 10, ''); m.Add(pv == 2 * w + (c1 + chi[i][j]) % 2)
            pw = kQ[j] + tPv[i]; m.Add(pw >= 0); m.Add(pw <= 10)
            w2 = m.NewIntVar(-10, 10, ''); m.Add(pw == 2 * w2 + (c2 + chi[i][j]) % 2)
    for j in range(10):
        m.Add(x - nh + 10 * kQ[j] >= 0); m.Add(x - nh + 10 * kQ[j] <= N0)
        m.Add(nh + 10 * tSv[j] >= 0); m.Add(nh + 10 * tSv[j] <= N0)
    class CB(cp_model.CpSolverSolutionCallback):
        def __init__(s): super().__init__(); s.sols = []
        def on_solution_callback(s):
            s.sols.append(([s.Value(v) for v in kP], [s.Value(v) for v in kQ]))
            if len(s.sols) >= limit: s.StopSearch()
    sv = cp_model.CpSolver(); sv.parameters.enumerate_all_solutions = True; sv.parameters.max_time_in_seconds = 600
    cb = CB(); st = sv.Solve(m, cb)
    return cb.sols, sv.StatusName(st)
if __name__ == '__main__':
    import itertools
    x, ci, nh, e = map(int, sys.argv[1:5])
    sys.argv = ['q9_biax2.py']
    exec(open('q9_biax2.py').read().split("if __name__ == '__main__':")[0])
    cases = [((1, 1), 3, 6)] if x == 36 else [((1, 0), 4, 3), ((1, 0), 3, 4)]
    cubes = [((c1, c2), Ar, Br) for (c1, c2), al, be in cases for Ar in subset_reps(P1, al) for Br in subset_reps(P2, be)]
    (c1, c2), Ar, Br = cubes[ci]
    sols, st = solve(x, c1, c2, set(Ar), set(Br), nh, e)
    print(f'x={x} config {ci} (A={Ar}, B={Br}) nh={nh} e={e}: {len(sols)} axis solutions ({st})')
