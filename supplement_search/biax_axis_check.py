"""Biaxial involution g in PG(3,9), x = 37: exact check of the solutions of the axis system (biax_axis_system2.solve)
against the pencil identities on the 100 transversals together with the plane and point second moments
(Proposition pot (d)) at the 20 fixed planes and the 20 axis points.

Notation: P_i on l1, Q_j on l2, T_ij = P_iQ_j, pi_i = <P_i, l2>, sigma_j = <l1, Q_j>, c = chi(T_ij).
On T_ij the 8 points other than P_i, Q_j form 4 pairs {R, R^g}, and the 8 planes other than pi_i, sigma_j form 4 pairs;
k (resp. t) is constant on a pair.  With one representative per pair:
  sum of the 4 k's      = K_ij = (b + 9c - k_Pi - k_Qj)/2,
  sum of the 4 t's      = T_ij = (a + 9c - t_pi_i - t_sigma_j)/2,
  Vk_ij + Vt_ij         = H_ij = (R(c)/10 - k_Pi^2 - k_Qj^2 - t_pi_i^2 - t_sigma_j^2)/2   (pencil identity on T_ij),
where Vk, Vt are the sums of the 4 squares.  Every point of pi_i other than P_i and the points of l2 lies on exactly one
T_ij, so Prop. pot(d) at pi_i gives  sum_j (Vk_ij + 2 t_pi_i K_ij + 4 t_pi_i^2) = (n(n+9) - p_Pi^2 - sum_j p_Qj^2)/2
(the other p's are the p of the fixed points); likewise at sigma_j (sum over i), and dually at P_i and Q_j with Vt.
Ranges: a pair point R on T_ij has k_R + t_pi_i and k_R + t_sigma_j in [c, 9 + c] (flags) and s_R in [0, 91];
a pair plane on T_ij has t + k_Pi, t + k_Qj in [c, 9 + c] and n in [0, 91].
The 10 x 10 matrix Vk (entries in the sets allowed by the ranges) must have the row and column sums forced by the
moments at pi_i, P_i, sigma_j, Q_j; this is decided exactly with CP-SAT (100 small variables).
usage: python3 biax_axis_check.py X CONFIG NH E"""
import sys, os, itertools, time
from ortools.sat.python import cp_model
os.environ.setdefault('TRANS', '0')
from biax_axis_system2 import solve
q = 9; N0 = 91
_sq4 = {}
def sq4(s, lo, hi):
    key = (s, lo, hi)
    if key not in _sq4:
        _sq4[key] = {sum(v * v for v in c) for c in itertools.combinations_with_replacement(range(lo, hi + 1), 4) if sum(c) == s} if lo <= hi else set()
    return _sq4[key]
def check(x, chi, nh, kP, kQ):
    a, b = x - nh, nh
    R = lambda c: a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * c
    pP = [sum(chi[i]) for i in range(10)]; pQ = [sum(chi[i][j] for i in range(10)) for j in range(10)]
    tP = [pP[i] - kP[i] for i in range(10)]; tS = [pQ[j] - kQ[j] for j in range(10)]
    kmin = -((x - nh) // 10); kmax = (N0 - x + nh) // 10            # s in [0, 91]
    tmin = -(nh // 10); tmax = (N0 - nh) // 10                       # n in [0, 91]
    K = [[0] * 10 for _ in range(10)]; T = [[0] * 10 for _ in range(10)]; H = [[0] * 10 for _ in range(10)]
    F = [[None] * 10 for _ in range(10)]
    for i in range(10):
        for j in range(10):
            c = chi[i][j]
            k2, t2 = b + 9 * c - kP[i] - kQ[j], a + 9 * c - tP[i] - tS[j]
            h2 = R(c) // 10 - kP[i] ** 2 - kQ[j] ** 2 - tP[i] ** 2 - tS[j] ** 2
            if k2 % 2 or t2 % 2 or h2 % 2 or R(c) % 10: return 'parity'
            K[i][j], T[i][j], H[i][j] = k2 // 2, t2 // 2, h2 // 2
            klo, khi = max(kmin, c - tP[i], c - tS[j]), min(kmax, 9 + c - tP[i], 9 + c - tS[j])
            tlo, thi = max(tmin, c - kP[i], c - kQ[j]), min(tmax, 9 + c - kP[i], 9 + c - kQ[j])
            Vt = sq4(T[i][j], tlo, thi)
            F[i][j] = sorted(v for v in sq4(K[i][j], klo, khi) if H[i][j] - v in Vt)
            if not F[i][j]: return 'transversal'
    rows, cols = [], []
    for i in range(10):
        n = b + 10 * tP[i]; s2 = n * (n + 9) - pP[i] ** 2 - sum((kQ[j] + tP[i]) ** 2 for j in range(10))
        s = a + 10 * kP[i]; s2p = s * (s + 9) - pP[i] ** 2 - sum((kP[i] + tS[j]) ** 2 for j in range(10))
        if s2 % 2 or s2p % 2: return 'moment parity'
        A_ = s2 // 2 - sum(2 * tP[i] * K[i][j] + 4 * tP[i] ** 2 for j in range(10))
        B_ = s2p // 2 - sum(2 * kP[i] * T[i][j] + 4 * kP[i] ** 2 for j in range(10))
        if A_ != sum(H[i]) - B_: return 'row identity'
        rows.append(A_)
    for j in range(10):
        n = b + 10 * tS[j]; s2 = n * (n + 9) - pQ[j] ** 2 - sum((kP[i] + tS[j]) ** 2 for i in range(10))
        s = a + 10 * kQ[j]; s2p = s * (s + 9) - pQ[j] ** 2 - sum((kQ[j] + tP[i]) ** 2 for i in range(10))
        if s2 % 2 or s2p % 2: return 'moment parity'
        C_ = s2 // 2 - sum(2 * tS[j] * K[i][j] + 4 * tS[j] ** 2 for i in range(10))
        D_ = s2p // 2 - sum(2 * kQ[j] * T[i][j] + 4 * kQ[j] ** 2 for i in range(10))
        if C_ != sum(H[i][j] for i in range(10)) - D_: return 'column identity'
        cols.append(C_)
    m = cp_model.CpModel()
    V = [[m.NewIntVarFromDomain(cp_model.Domain.FromValues(F[i][j]), '') for j in range(10)] for i in range(10)]
    for i in range(10): m.Add(sum(V[i]) == rows[i])
    for j in range(10): m.Add(sum(V[i][j] for i in range(10)) == cols[j])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 60; sv.parameters.num_workers = 1
    st = sv.Solve(m)
    if st == cp_model.INFEASIBLE: return 'matrix'
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return 'unknown'
if __name__ == '__main__':
    x, ci, nh, e = map(int, sys.argv[1:5])
    sys.argv = ['q9_biax2.py']
    exec(open('q9_biax2.py').read().split("if __name__ == '__main__':")[0])
    cases = [((1, 1), 3, 6)] if x == 36 else [((1, 0), 4, 3), ((1, 0), 3, 4)]
    cubes = [((c1, c2), Ar, Br) for (c1, c2), al, be in cases for Ar in subset_reps(P1, al) for Br in subset_reps(P2, be)]
    (c1, c2), Ar, Br = cubes[ci]
    t0 = time.time(); sols, st = solve(x, c1, c2, set(Ar), set(Br), nh, e)
    print(f'x={x} config {ci} (A={Ar}, B={Br}) nh={nh} e={e}: {len(sols)} axis solutions ({st}, {time.time() - t0:.0f}s)', flush=True)
    chi = [[int(i in Ar) ^ int(j in Br) for j in range(10)] for i in range(10)]
    reasons, surv = {}, []
    for kP, kQ in sols:
        r = check(x, chi, nh, kP, kQ)
        if r: reasons[r] = reasons.get(r, 0) + 1
        else: surv.append((kP, kQ))
    print(f'  survivors {len(surv)}; eliminated {reasons}', flush=True)
    for kP, kQ in surv[:5]: print('  ', kP, kQ)
