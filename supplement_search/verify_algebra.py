"""Symbolic checks of the identities used in the notes."""
import sympy as sp
q, x, n, d, u, v, c = sp.symbols('q x n d u v c')
# Elation: F(c) and the summed constraint G
def F(c):
    nh = n; tH = 0; kC = d; sC = x - nh + (q + 1) * kC; sigma = sC - d
    k0 = (nh - kC) / q; t0 = (x - nh - tH) / q; t = t0 + c
    return ((nh + (q + 1) * t) * (nh + (q + 1) * t + q) - q**2 * (k0 + t)**2 - (2 * k0 + 2 * t + 1) * sigma
            - 2 * (t - tH) * (n + q * c) - (q + 1) * (t - tH)**2)
N1 = n - d
G = sp.expand((q**2 - N1) * F(0) + N1 * F(1) - q * (n * (n + q) - d**2))
# completed square: with u = n - d, v = s - d, u + v = x + (q-1) d
vv = x + (q - 1) * d - (n - d)
lhs = (q - 1) * ((n - d) - vv)**2 + (q + 1) * ((q - 1) * d - q**2 + x)**2
rhs = q**2 * (2 * x**2 - 2 * (q**2 + 1) * x + q**2 * (q + 1))
print('2(q-1)G == lhs - rhs :', sp.expand(2 * (q - 1) * G - (lhs - rhs)) == 0)
# roots of the right-hand side
r = sp.solve(sp.Eq(2 * x**2 - 2 * (q**2 + 1) * x + q**2 * (q + 1), 0), x); print('roots:', r)
for qq in (3, 5, 7, 11, 13, 101):
    neg = [xx for xx in range(0, qq * qq + 2) if 2 * xx**2 - 2 * (qq**2 + 1) * xx + qq**2 * (qq + 1) < 0]
    print(f'q={qq}: RHS<0 exactly for x in [{min(neg)}, {max(neg)}]; predicted [{(qq + 3) // 2}, {qq * qq - (qq - 1) // 2}]')
# pencil identity (*) from (P) with n_pi = nh + (q+1) t, s_P = x - nh + (q+1) k
