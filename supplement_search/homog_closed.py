"""Compare the per-type conditions of homog_scan2.py with the closed forms proved in the notes:
  type (3,1): only x = (q^2+1)/2;
  type (4):   q = 1 (mod 4) and x = q(q+1-w) or its complement, for 2 <= w <= q with (w+q)^2 + D^2 = q(3q+2), |D| <= w.
Fast version of the search (n is solved for from the lemma)."""
import sys
from math import isqrt
from homog_scan2 import type31 as _t31, type4 as _t4

def sols(q, x):
    N = q * q + q + 1; out = set()
    for s in range(N + 1):
        for c in (0, 1):
            rhs = q * q * x if c == 0 else q * q * (q * q + 1 - x)
            R = rhs - (s - x - q * c) ** 2
            if R < 0: continue
            r = isqrt(R)
            if r * r != R: continue
            for n in {x + q * c + r, x + q * c - r}:
                if 0 <= n <= N and (s + n - x) % (q + 1) == 0 and 0 <= (s + n - x) // (q + 1) <= q + 1:
                    out.add((s, n))
    res = []
    for s, n in sorted(out):
        u = (s + n - x) // (q + 1)
        e0 = (s - x) ** 2 + (n - x) ** 2 == q * q * x
        e1 = (s - x - q) ** 2 + (n - x - q) ** 2 == q * q * (q * q + 1 - x)
        res.append((s, n, u, e0, e1))
    return res

def type31(q, x):
    return [(s, n, u) for s, n, u, e0, e1 in sols(q, x) if s % q == u % q and n % q == u % q and
            ((e0 and u <= 2) or (e1 and u >= q - 1) or (e0 and e1 and 1 <= u <= q))]

def type4(q, x):
    return [(s, n, u) for s, n, u, e0, e1 in sols(q, x) for c, e in ((0, e0), (1, e1))
            if e and s % q == c and n % q == c and u in (c, c + q)]

def closed4(q):
    xs = set()
    if q % 4 == 1:
        for w in range(2, q + 1):
            R = q * (3 * q + 2) - (w + q) ** 2
            if R >= 0 and isqrt(R) ** 2 == R and isqrt(R) <= w:
                xs |= {q * (q + 1 - w), q * q + 1 - q * (q + 1 - w)}
    return sorted(xs)

if __name__ == '__main__':
    assert all(type31(q, x) == _t31(q, x) and type4(q, x) == _t4(q, x) for q in (5, 7) for x in range(q * q + 2))
    for q in map(int, sys.argv[1:]):
        t31 = [x for x in range(3, q * q - 1) if type31(q, x)]
        t4 = [x for x in range(3, q * q - 1) if type4(q, x)]
        ok31 = t31 == [(q * q + 1) // 2]; ok4 = t4 == closed4(q)
        print(f'q={q}: (3,1) {t31} {"= closed form" if ok31 else "MISMATCH"};  (4) {t4} {"= closed form" if ok4 else "MISMATCH " + str(closed4(q))}', flush=True)
