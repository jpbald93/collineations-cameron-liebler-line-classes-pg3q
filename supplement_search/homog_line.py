"""Homogeneous-line lemma.  Line l with a point P and a plane pi through it such that k is constant on the q points of
l other than P and t is constant on the q planes through l other than pi.  Then the pencil identity on l reads
  (s_P - x)^2 + (n_pi - x)^2 = q^2 x                     if l is not a class line,
  (s_P - x - q)^2 + (n_pi - x - q)^2 = q^2 (q^2 + 1 - x)  if l is a class line."""
import sympy as sp
q, x, nh, s, n = sp.symbols('q x nh s n')
a, b = x - nh, nh
k0 = (s - x + nh) / (q + 1); t0 = (n - nh) / (q + 1)
for c in (0, 1):
    kap = (b + q * c - k0) / q; tau = (a + q * c - t0) / q
    pencil = (q + 1) * (t0**2 + q * tau**2 + k0**2 + q * kap**2) - (a * (a + q) + b * (b + q) + q * (q + 1)**2 * c)
    target = (s - x)**2 + (n - x)**2 - q**2 * x if c == 0 else (s - x - q)**2 + (n - x - q)**2 - q**2 * (q**2 + 1 - x)
    print(f'chi(l)={c}: pencil identity = ', sp.factor(sp.simplify(pencil / target)), '* [lemma]')
