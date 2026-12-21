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
v2 (biax_axis_system2.py): adds, for each of the 100 transversals T = P_iQ_j, the pencil identity on T with the
8 other points and 8 other planes in 4 + 4 pairs swapped by g (so k, t are equal within a pair):
  K = (b + 9 chi - k_P - k_Q)/2 and T' = (a + 9 chi - t1 - t2)/2 are integers (sums over 4 pair representatives),
  H = (R(chi)/10 - k_P^2 - k_Q^2 - t1^2 - t2^2)/2 is an integer, H = K + T' (mod 2) (since v^2 = v mod 2), and
  H >= m4(K) + m4(T'), where m4(s) is the least sum of squares of 4 integers with sum s.
usage: python3 biax_axis_system2.py X CONFIG NH E  (CONFIG index as in q9_biax2.py)"""
import sys, os
from ortools.sat.python import cp_model
TRANS = int(os.environ.get('TRANS', '1'))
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
    sqP = [sq(v) for v in kP]; sqQ = [sq(v) for v in kQ]; sqTP = [sq(v) for v in tPv]; sqTS = [sq(v) for v in tSv]
    def m4(v): u, r = divmod(v, 4); return (4 - r) * u * u + r * (u + 1) * (u + 1)
    OFF = 60; tab = [m4(v - OFF) for v in range(2 * OFF + 1)]
    if TRANS:
        for i in range(10):
            for j in range(10):
                c = chi[i][j]
                Kh = m.NewIntVar(-OFF, OFF, ''); Th = m.NewIntVar(-OFF, OFF, ''); H = m.NewIntVar(0, 4000, '')
                m.Add(2 * Kh == b + q * c - kP[i] - kQ[j]); m.Add(2 * Th == a + q * c - tPv[i] - tSv[j])
                m.Add(2 * H == R(c) // 10 - sqP[i] - sqQ[j] - sqTP[i] - sqTS[j])
                z = m.NewIntVar(-4000, 4000, ''); m.Add(H - Kh - Th == 2 * z)
                iK = m.NewIntVar(0, 2 * OFF, ''); iT = m.NewIntVar(0, 2 * OFF, ''); m.Add(iK == Kh + OFF); m.Add(iT == Th + OFF)
                mK = m.NewIntVar(0, 10 ** 5, ''); mT = m.NewIntVar(0, 10 ** 5, '')
                m.AddElement(iK, tab, mK); m.AddElement(iT, tab, mT); m.Add(H >= mK + mT)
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
