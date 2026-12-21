"""Type (2,2), f_u in {0,q}, alpha two-valued: symbolic finish.  y_u = 2(q+1)alpha_u + lambda.
Plane equations: y_u^2 = Delta for all u.  Pencil on the fixed line through u in Pi_u:
(y-m)^2 = D0 if f_u=0 (m = q+1-n), (y+n)^2 = D1 if f_u=q.  Sum of alpha = nh - chi0."""
import sympy as sp
q, nh, A, n, chi0 = sp.symbols('q nh A n chi0')
def per_u(c, al, x, nh, ch):
    a, b = x - nh, nh
    f = q * c
    be = (x - f - ch) / q - al
    kU = nh - q * al; tP = a - q * be
    return kU, tP
for ch in (0, 1):
    nn = (q + 1) / 2
    x = q * nn - (q - 1) * ch
    for nhv, lab in ((ch, 'nh=chi0'), (ch + (q + 1) / 2, 'nh=chi0+(q+1)/2')):
        B = 2 * (nhv - ch) / (q + 1) - A
        a, b = x - nhv, nhv
        R = a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * ch
        k0, t0 = per_u(0, A, x, nhv, ch); k1, t1 = per_u(1, B, x, nhv, ch)
        # per-u pencil, f=0 and f=q
        P0 = sp.expand((q + 1) * (t0**2 + q * (x / q - ch / q - A - A)**2 * 0 + 0))  # placeholder, recomputed below
        def pen(c, al, k, t):
            be = (x - q * c - ch) / q - al
            return sp.expand((q + 1) * (t**2 + q * (be + c)**2 + k**2 + q * (al + c)**2) - (a*(a+q) + b*(b+q) + q*(q+1)**2*c))
        E0 = pen(0, A, k0, t0); E1 = pen(1, B, k1, t1)
        El = sp.expand((q + 1) * (nn * (t0**2 + k0**2) + nn * (t1**2 + k1**2)) - R)
        print(f'chi0={ch}, {lab}:')
        print('   f=0 pencil :', sp.factor(E0))
        print('   f=q pencil :', sp.factor(E1))
        print('   l0 pencil  :', sp.factor(El))
        print('   l0 - (n)(f0 pencil) combos:', sp.factor(sp.expand(El - nn * E0)))

print('--- general nh, n=(q+1)/2, B = 2(nh-chi0)/(q+1) - A ---')
for ch in (0, 1):
    nn = (q + 1) / 2; x = q * nn - (q - 1) * ch
    B = 2 * (nh - ch) / (q + 1) - A
    a, b = x - nh, nh
    R = a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * ch
    def kt(c, al):
        be = (x - q * c - ch) / q - al
        return nh - q * al, a - q * be, be
    def pen(c, al):
        k, t, be = kt(c, al)
        return sp.expand((q + 1) * (t**2 + q * (be + c)**2 + k**2 + q * (al + c)**2) - (a*(a+q) + b*(b+q) + q*(q+1)**2*c))
    k0, t0, _ = kt(0, A); k1, t1, _ = kt(1, B)
    E0 = pen(0, A); E1 = pen(1, B)
    El = sp.expand((q + 1) * nn * (t0**2 + k0**2 + t1**2 + k1**2) - R)
    print(f'chi0={ch}: E0-E1 =', sp.factor(sp.expand(E0 - E1)), '; El - q*E0 =', sp.factor(sp.expand(El - q * E0)))
print('--- y0 = q+1 branch (A = (nh-chi0+n)/(q+1), B = A-1), general n ---')
for ch in (0, 1):
    x = q * n - (q - 1) * ch
    Av = (nh - ch + n) / (q + 1); Bv = Av - 1
    a, b = x - nh, nh
    def pen(c, al):
        be = (x - q * c - ch) / q - al
        k, t = nh - q * al, a - q * be
        return sp.expand((q + 1) * (t**2 + q * (be + c)**2 + k**2 + q * (al + c)**2) - (a*(a+q) + b*(b+q) + q*(q+1)**2*c))
    print(f'chi0={ch}: f=0 pencil:', sp.factor(pen(0, Av)), '; f=q pencil:', sp.factor(pen(1, Bv)))
