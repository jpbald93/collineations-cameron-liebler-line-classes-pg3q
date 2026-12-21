import sympy as sp
q, x, nh, kC, e, c, I = sp.symbols('q x nh kC e c I')
D2 = -(-2*I + c**2*q**2 - 2*c*e*q + 2*c*kC*q - 2*c*nh*q - c*q**3 + 2*c*q*x + c*q + e**2*q - 2*e*kC*q + 2*e*nh - 2*e*x + 2*kC*nh + kC*q**2 + kC*q - nh**2 - q**2*x + q*x + x**2 + x)/(q - 1)
X = -(-2*I + c**2*q**2 - 2*c*e*q + 2*c*kC - 2*c*nh - c*q**3 + 2*c*q*x + c*q - e**2*q**2 + 3*e**2*q - e**2 + 2*e*kC*q**2 - 4*e*kC*q - 2*e*nh*q + 4*e*nh + e*q**3 - 2*e*q**2 - 2*e*x + e - kC**2*q**2 + kC**2 + 2*kC*nh*q - kC*q**3 + 2*kC*q**2 + 2*kC*q - kC - nh**2 + nh*q**2 - 2*nh*q + nh - q**2*x + q*x + x**2 + x)/(2*(q - 1))
S = nh + q*c
# T-part and complement part: Y = sum over Q in m \ T of d_Q = S - X;  sum over T∩m of d_Q^2 = W (unknown), D2 - W for the rest.
# Differences between types: D2(e,1)-D2(e,0), X(e,1)-X(e,0)
for c0 in (0, 1):
    print('c =', c0)
    print('  D2 =', sp.collect(sp.expand(D2.subs(c, c0) * (q - 1)), e))
    print('  2X(q-1) =', sp.collect(sp.expand(X.subs(c, c0) * 2 * (q - 1)), e))
# relation: X - D2 ?
print('2(q-1)(X - D2) =', sp.factor(sp.expand(2*(q-1)*(X - D2))))
