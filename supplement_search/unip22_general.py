import sympy as sp
q, nh, chi0, A2, nq, al = sp.symbols('q nh chi0 A2 nq al')
def consts(x):
    L = 2*chi0 - 2*nh*q + q**2 + q - 2*x
    M = 2*chi0/q + q - 2*x/q
    C0 = chi0**2/q + 2*chi0*q - 2*chi0*x/q - nh*q - q*x + x**2/q
    Dl = 2*x - q**2 - q - 2*chi0
    return L, M, C0, Dl
# Branch A: all f_u = f* (x not = chi0 mod q): x = 2 chi0 + (q^2-1)/2, f* = (q-1)/2 + chi0
x = 2*chi0 + (q**2 - 1)/2; fs = (q - 1)/2 + chi0
L, M, C0, Dl = consts(x); A1 = nh - chi0
eqsum = 2*q*(q+1)*A2 + (L + 2*(q+1)*fs)*A1 + (q+1)*(fs**2/q + M*fs + C0)
A2sol = sp.solve(eqsum, A2)[0]
print('Branch A: A2 =', sp.factor(A2sol))
print('  A2 - A1^2/(q+1) =', sp.factor(sp.simplify(A2sol - A1**2/(q+1))))
for c0 in (0, 1):
    print('  chi0 =', c0, ': A2 - A1^2/(q+1) =', sp.factor(sp.simplify((A2sol - A1**2/(q+1)).subs(chi0, c0))))
# Branch B: f in {0,q}, nq points with f=q: x = q nq - (q-1) chi0; per-u eq: g(al,f)+Dl[f=q] + q A2 + 2 AF + C0 = 0, AF = q * (sum of alpha over f=q points)
