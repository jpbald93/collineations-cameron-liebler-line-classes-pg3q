"""Necessary conditions for a class invariant under the full homology group H(C,H) (order q-1):
I = sum_{Q in T} d_Q from the global identity; per line type (e,c): D2, X from the two plane second moments;
then an ILP over the numbers N_{e,c} of lines of each type."""
import sys
from fractions import Fraction as Fr
def I_of(q, x, nh, kC):
    num = ((q + 1) * kC * (q * (q + 1) - q * kC + 4 * nh - 2 * x) - 4 * nh * (nh - x)
           - x * (q**3 - q**2 - q - 1) + (q - 1) * x * x)
    return Fr(num, 2 * (q + 1))
def D2X(q, x, nh, kC, I, e, c):
    D2 = -Fr(-2*I + c*c*q*q - 2*c*e*q + 2*c*kC*q - 2*c*nh*q - c*q**3 + 2*c*q*x + c*q + e*e*q - 2*e*kC*q + 2*e*nh - 2*e*x
             + 2*kC*nh + kC*q*q + kC*q - nh*nh - q*q*x + q*x + x*x + x, q - 1)
    X = -Fr(-2*I + c*c*q*q - 2*c*e*q + 2*c*kC - 2*c*nh - c*q**3 + 2*c*q*x + c*q - e*e*q*q + 3*e*e*q - e*e + 2*e*kC*q*q
            - 4*e*kC*q - 2*e*nh*q + 4*e*nh + e*q**3 - 2*e*q*q - 2*e*x + e - kC*kC*q*q + kC*kC + 2*kC*nh*q - kC*q**3
            + 2*kC*q*q + 2*kC*q - kC - nh*nh + nh*q*q - 2*nh*q + nh - q*q*x + q*x + x*x + x, 2 * (q - 1))
    return D2, X
def type_ok(q, nh, e, c, D2, X):
    if D2.denominator != 1 or X.denominator != 1: return False
    S = nh + q * c                                  # sum of d_Q over m
    if S > (q + 1) * (q + 1) or D2 * (q + 1) < S * S or D2 > (q + 1) * S: return False
    if X < 0 or X > S or X > (q + 1) * e or X * X > e * D2: return False
    if c == 1 and e > q + 1: return False
    return True
def feasible(q, x, secs=10):
    from ortools.sat.python import cp_model
    NH = q * q + q + 1; out = []
    for nh in range(NH + 1):
        for kC in range(-NH, NH + 1):
            sC = x - nh + (q + 1) * kC
            if not (0 <= sC <= NH): continue
            I = I_of(q, x, nh, kC)
            if I.denominator != 1 or I < 0 or I > min(sC, nh) * (q + 1): continue
            types = [(e, c) for e in range(q + 2) for c in (0, 1) if type_ok(q, nh, e, c, *D2X(q, x, nh, kC, I, e, c))]
            if not types: continue
            m = cp_model.CpModel(); N = {t: m.NewIntVar(0, NH, '') for t in types}
            m.Add(sum(N.values()) == NH); m.Add(sum(N[t] for t in types if t[1]) == nh)
            m.Add(sum(t[0] * N[t] for t in types) == (q + 1) * sC)
            m.Add(sum(t[0] ** 2 * N[t] for t in types) == sC * (sC + q))
            m.Add(sum(t[0] * N[t] for t in types if t[1]) == int(I))
            # sum over lines of D2 and X
            m.Add(sum(int(D2X(q, x, nh, kC, I, *t)[0]) * N[t] for t in types) == (q + 1) * nh * (nh + q))
            m.Add(sum(int(D2X(q, x, nh, kC, I, *t)[1]) * N[t] for t in types) == (q + 1) * int(I))
            sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs
            st = sv.Solve(m)
            if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): out.append((nh, kC, sC, int(I)))
            elif st != cp_model.INFEASIBLE: raise RuntimeError(f'undecided ILP at q={q} x={x} nh={nh} kC={kC}')
    return out
if __name__ == '__main__':
    q = int(sys.argv[1])
    for x in [int(v) for v in sys.argv[2].split(',')]:
        f = feasible(q, x); print(f'q={q} x={x}: {len(f)} admissible (n_H, k_C, s_C, I): {f[:8]}{" ..." if len(f) > 8 else ""}', flush=True)
