#!/usr/bin/env python3
"""Independent arithmetic spot-checks of Section 7 and of the type-(4) value list (Theorems 1.1, 4.5).

Everything is integer arithmetic written from the statements of the paper:
  A. Theorem 1.1(b)/4.5: primes 5 <= q <= 53, w in [2,q], q(3q+2)-(q+w)^2 = D^2 with |D| <= w,
     q = 1 (mod 4); the values x = q(q+1-w) and their complements q^2+1-x.
  B. The prime orders in PGL(4,7) and PGL(4,9) (prime divisors of |PGL(4,q)|).
  C. Section 7.1 (q = 7): every hand exclusion, from the candidate list {18,21,24,25, 50-x}.
  D. Section 7.2 (q = 9): order 41; order 5 C1/C2/C3 congruences; biaxial involution equation
     (q+1-2a)(q+1-2b) = (q+1)^2 - 2x - 2q(chi1+chi2); orders 13 and 7 (Theorem 6.3 system).
"""
import itertools, math

def is_prime(n):
    if n < 2: return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))

def primes_upto(n): return [p for p in range(2, n + 1) if is_prime(p)]

def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def pgl_order_primes(q):
    # |PGL(4,q)| = |GL(4,q)|/(q-1); |GL(4,q)| = prod_{i=0}^{3} (q^4 - q^i)
    n = 1
    for i in range(4): n *= q ** 4 - q ** i
    n //= (q - 1)
    return sorted(factor(n))

def ord_mod(a, r):
    k, v = 1, a % r
    while v != 1:
        v = v * a % r; k += 1
    return k

def C2(n): return n * (n - 1) // 2

out = []

# A. type (4) values
lines = []
for q in [p for p in primes_upto(53) if p >= 5]:
    vals = []
    for w in range(2, q + 1):
        D2 = q * (3 * q + 2) - (q + w) ** 2
        if D2 >= 0 and math.isqrt(D2) ** 2 == D2 and math.isqrt(D2) <= w and q % 4 == 1:
            x = q * (q + 1 - w)
            vals.append((w, math.isqrt(D2), x, q * q + 1 - x))
    lines.append((q, vals))
print('A. Theorem 1.1(b)/4.5 type-(4) values (w, D, x, q^2+1-x):')
for q, vals in lines:
    print(f'   q={q}: ' + (', '.join(f'w={w} D={D} x={x} (comp {c})' for w, D, x, c in vals) if vals else 'none'))
    out.append((q, vals))

# B. prime orders
p7 = pgl_order_primes(7); p9 = pgl_order_primes(9)
print('B. prime orders PGL(4,7):', p7, ' PGL(4,9):', p9)
print('   ord_5(7)=', ord_mod(7, 5), 'ord_7(7) n/a', 'ord_19(7)=', ord_mod(7, 19),
      'ord_41(9)=', ord_mod(9, 41), 'ord_5(9)=', ord_mod(9, 5), 'ord_13(9)=', ord_mod(9, 13), 'ord_7(9)=', ord_mod(9, 7))

# C. q = 7
q = 7; N0 = q * q + q + 1
cand7 = sorted({y for x in (18, 21, 24, 25) for y in (x, q * q + 1 - x)})
print('C. q=7 candidate parameters (closed under complement):', cand7, 'N0 =', N0)
print('   order 5 (ord=4, so 5 | x):', [x for x in cand7 if x % 5 == 0])
print('   order 7: q = 3 mod 4 -> x = 25 only (Theorem 1.1)')
sol19 = []
for x in cand7:
    for s in range(0, N0 + 1, 19):
        for n in range(0, N0 + 1, 19):
            if (s + n) % (q + 1) == x % (q + 1) and (C2(x) + n * (n - x)) % (q + 1) == 0:
                sol19.append((x, s, n))
print('   order 19 (s,n multiples of 19; s+n = x mod 8; C(x,2)+n(n-x) = 0 mod 8):', sol19)
print('   order 2 fpf: Cor 6.6 excludes x not in {0, 50}: none of', cand7, 'is in {0,50}')
biax3 = [x for x in cand7 if x % (q + 1) not in (0, 1, 2)]
print('   order 3 biaxial (x = chi1+chi2 mod 8 -> residue in {0,1,2}): excluded', biax3)

# D. q = 9
q = 9; N0 = q * q + q + 1
cand9 = [36, 37]
print('D. q=9, N0 =', N0)
print('   order 41 (ord=4 -> 41 | x): 41 divides none of', cand9, '-> excluded')
print('   order 5 (ord=2): x mod 5 =', [x % 5 for x in cand9], '-> C1 needs chi1+chi2 = x mod 5:',
      {x: x % 5 for x in cand9}, 'C3 (x in {0,82}) excluded')
for x in cand9:
    sols = []
    for chi1 in (0, 1):
        for chi2 in (0, 1):
            rhs = (q + 1) ** 2 - 2 * x - 2 * q * (chi1 + chi2)
            for a in range(0, q + 2):
                for b in range(0, q + 2):
                    if (q + 1 - 2 * a) * (q + 1 - 2 * b) == rhs:
                        sols.append((chi1, chi2, a, b))
    # collect (chi1, chi2, sorted(a,b))
    pairs = sorted({(c1, c2, tuple(sorted((a, b)))) for c1, c2, a, b in sols})
    print(f'   biaxial involution x={x}: (chi1,chi2,a,b) solutions:', pairs)
print('   order 3: elation group E(C,H) and U have order 9 -> x = (81+1)/2 = 41 by Thm 1.1/Rem 4.4; not 36,37')
for r in (13, 7):
    print(f'   order {r} (ord_{r}(9)={ord_mod(9, r)}): Theorem 6.3 solutions x in {36,37}, s,n multiples of {r},'
          f' s+n = x mod 10, C(x,2)+n(n-x) = 0 mod 10:')
    for x in cand9:
        sol = [(s, n) for s in range(0, N0 + 1, r) for n in range(0, N0 + 1, r)
               if (s + n) % (q + 1) == x % (q + 1) and (C2(x) + n * (n - x)) % (q + 1) == 0]
        print(f'      x={x}: {sol}')
