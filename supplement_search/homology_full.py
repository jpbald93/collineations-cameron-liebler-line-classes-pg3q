"""Full homology group (order q-1, centre C not in axis H): solve the two plane second moments per line m of H for
D2 = sum_{Q in m} d_Q^2 and X = sum_{Q in m, Q in T} d_Q, then sum over the lines of H."""
import sympy as sp
q, x, nh, kC, e, c, D2, X, I = sp.symbols('q x nh kC e c D2 X I')
sC = x - nh + (q + 1) * kC
NH = q**2 + q + 1
# globals over Q in H
S1, Schi, Sd, Sd2, Sdchi = NH, sC, (q + 1) * nh, nh * (nh + q), I
# per-line sums over Q in m
m1, mchi, md, md2, mdchi = q + 1, e, nh + q * c, D2, X
tmC = e - kC
tau = (x - nh + q * c - e + kC) / (q - 1)
def kap_sums(S1_, Schi_, Sd_, Sd2_, Sdchi_, shift):
    # sum over a set of Q of (kappa_Q + shift)^j, kappa_Q = (nh + q chi - kC - d)/(q-1); chi^2 = chi
    A0 = (nh - kC) / (q - 1)
    # kappa = A0 + (q chi - d)/(q-1)
    s1 = S1_ * (A0 + shift) + (q * Schi_ - Sd_) / (q - 1)
    s2 = (S1_ * (A0 + shift)**2 + 2 * (A0 + shift) * (q * Schi_ - Sd_) / (q - 1)
          + (q**2 * Schi_ - 2 * q * Sdchi_ + Sd2_) / (q - 1)**2)
    return s1, s2
# (I) orbit plane through m
_, all2 = kap_sums(S1, Schi, Sd, Sd2, Sdchi, tau)
_, m2 = kap_sums(m1, mchi, md, md2, mdchi, tau)
lhsI = (md2 + 2 * tau * md + m1 * tau**2) + (all2 - m2)
N = nh + (q + 1) * tau
eqI = sp.expand(lhsI - N * (N + q))
# (II) plane <m,C>
_, mm2 = kap_sums(m1, mchi, md, md2, mdchi, tmC)
lhsII = (kC + tmC)**2 + (md2 + 2 * tmC * md + m1 * tmC**2) + (q - 1) * mm2
N2 = nh + (q + 1) * tmC
eqII = sp.expand(lhsII - N2 * (N2 + q))
sol = sp.solve([eqI, eqII], [D2, X], dict=True)[0]
D2s, Xs = sp.factor(sol[D2]), sp.factor(sol[X])
print('D2(e,c) =', D2s); print('X(e,c) =', Xs)
# sum over lines m of H: need sums of 1, e, e^2, c, c^2=c, e*c
P1 = sp.Poly(sp.expand(sol[D2] * (q - 1)**4), e, c)
def linesum(expr):
    ex = sp.expand(expr); poly = sp.Poly(ex, e, c); tot = 0
    sums = {(0, 0): NH, (1, 0): (q + 1) * sC, (2, 0): sC * (sC + q), (0, 1): nh, (1, 1): I}
    for (i, j), co in poly.terms():
        jj = min(j, 1)
        if (i, jj) not in sums: raise ValueError(f'need sum of e^{i} c^{jj}')
        tot += co * sums[(i, jj)]
    return sp.expand(tot)
G1 = sp.factor(linesum(sol[D2]) - (q + 1) * nh * (nh + q))
G2 = sp.factor(linesum(sol[X]) - (q + 1) * I)
print('G1 =', G1); print('G2 =', G2)
