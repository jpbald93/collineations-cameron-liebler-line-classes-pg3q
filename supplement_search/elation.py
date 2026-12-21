"""Elation (axis H, centre C in H), q = p prime.  With n^ := n_H (so t_H = 0) the class gives
  d_C = p(C,H) = k_C,  n_H = x (mod q),  d_C = x (mod q),  s_C = x - n_H + (q+1) d_C,
and for every line m of H not through C the plane second moment of any plane pi != H on m forces
  sum_{Q in m} d_Q^2 = F(chi(m))      (d_Q = class lines of H through Q),
where F depends only on (x, n_H, d_C).  Summing over the q^2 lines m with C not on m:
  (q^2 - N1) F(0) + N1 F(1) = q (n_H (n_H + q) - d_C^2),   N1 = n_H - d_C.
This script lists the (x, n_H, d_C) that survive, plus simple range checks on F."""
import sys
from fractions import Fraction as Fr

def F(q, x, nH, dC, c):
    nh = nH; tH = 0; kC = dC
    sC = x - nh + (q + 1) * kC; sigma = sC - dC
    k0 = Fr(nh - kC, q); t0 = Fr(x - nh - tH, q); t = t0 + c
    return ((nh + (q + 1) * t) * (nh + (q + 1) * t + q) - q * q * (k0 + t) ** 2 - (2 * k0 + 2 * t + 1) * sigma
            - 2 * (t - tH) * (nH + q * c) - (q + 1) * (t - tH) ** 2)

def survivors(q, x):
    out = []
    for nH in range(0, q * q + q + 2):
        if (nH - x) % q: continue
        for dC in range(0, q + 2):
            if (dC - x) % q or dC > nH: continue
            sC = x - nH + (q + 1) * dC
            if not (0 <= sC <= q * q + q + 1) or sC < dC: continue
            N1 = nH - dC
            if N1 > q * q: continue
            F0, F1 = F(q, x, nH, dC, 0), F(q, x, nH, dC, 1)
            if (q * q - N1) * F0 + N1 * F1 != q * (nH * (nH + q) - dC * dC): continue
            # range checks: a line m of H not through C carries q+1 points with degrees d_Q in [0, q+1],
            # sum d_Q = n_H + q chi(m); Cauchy-Schwarz lower bound and trivial upper bound for sum d_Q^2
            ok = True
            for c, Fc, cnt in ((0, F0, q * q - N1), (1, F1, N1)):
                if cnt == 0: continue
                S = nH + q * c
                if Fc.denominator != 1 or Fc < Fr(S * S, q + 1) or Fc > S * (q + 1): ok = False
            if ok: out.append((nH, dC, sC, int(F0), int(F1)))
    return out

if __name__ == '__main__':
    q = int(sys.argv[1])
    for x in [int(v) for v in sys.argv[2].split(',')]:
        s = survivors(q, x)
        print(f'q={q} x={x}: {len(s)} (n_H, d_C, s_C, F0, F1): {s[:12]}{" ..." if len(s) > 12 else ""}')
