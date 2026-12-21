"""Unipotent J2+J2, q prime: per point u of the fixed line l0, alpha=(n^-k_u)/q, beta=(a-t_{Pi_u})/q, f_u = class
fixed lines through u in Pi_u other than l0.  Plane second moment of a plane W (not through l0) on u0 = W ∩ l0 with
c = chi(M(W)) gives E(u0,c).  Globals: A2 = sum alpha^2, AF = sum alpha f; A1 = n^ - chi0, F = x + (q-1) chi0."""
import sympy as sp
q, x, nh, chi0, al, be, f, c, A2, AF = sp.symbols('q x nh chi0 al be f c A2 AF')
a = x - nh
A1 = nh - chi0; F = x + (q - 1) * chi0
kU = nh - q * al
def E(c):
    t = be + c
    lhs = ((kU + t)**2 + q * (al + c + t)**2 + q * (A2 + 2 * t * A1 + (q + 1) * t**2) + 2 * AF + (2 * t + 1) * F
           - q * (al + t)**2 - f * (2 * al + 2 * t + 1))
    nW = nh + (q + 1) * t
    return sp.expand(lhs - nW * (nW + q))
E0, E1 = E(0), E(1)
print('E1 - E0 =', sp.factor(E1 - E0))
# use e = f + chi0 and al + be = (x - e)/q  ->  be = (x - f - chi0)/q - al
sub = {be: (x - f - chi0) / q - al}
D = sp.factor(sp.expand((E1 - E0).subs(sub)))
print('E1 - E0 with beta eliminated =', D)
print('E0 with beta eliminated =', sp.collect(sp.expand(E0.subs(sub)), [al, f]))
