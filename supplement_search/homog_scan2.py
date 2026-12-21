"""Corollary cor:unip(c), by type.  For prime q and non-trivial x, find (s, n, u) = (s_P0, n_pi0, p(P0,pi0)) with
u = (s + n - x)/(q+1) and the equations of the homogeneous-line lemma,
  E0: (s-x)^2 + (n-x)^2 = q^2 x          (homogeneous line not in L)
  E1: (s-x-q)^2 + (n-x-q)^2 = q^2 (q^2+1-x)   (homogeneous line in L),
plus the orbit conditions:
  type (4):   s = n = c (mod q), u in {c, c+q}, E_c, where c = chi(l);
  type (3,1): s = n = u (mod q) and either E0 with u in {0,1,2}, or E1 with u in {q-1,q,q+1}, or E0 and E1 with
              1 <= u <= q (the q-1 generic lines are mixed; then x = u + q(q-1)/2)."""
import sys

def sols(q, x):
    N = q * q + q + 1; out = []
    for s in range(N + 1):
        for n in range(N + 1):
            if (s + n - x) % (q + 1): continue
            u = (s + n - x) // (q + 1)
            if not 0 <= u <= q + 1: continue
            e0 = (s - x) ** 2 + (n - x) ** 2 == q * q * x
            e1 = (s - x - q) ** 2 + (n - x - q) ** 2 == q * q * (q * q + 1 - x)
            if e0 or e1: out.append((s, n, u, e0, e1))
    return out

def type4(q, x):
    return [(s, n, u) for s, n, u, e0, e1 in sols(q, x)
            for c, e in ((0, e0), (1, e1)) if e and s % q == c % q and n % q == c % q and u in (c, c + q)]

def type31(q, x):
    out = []
    for s, n, u, e0, e1 in sols(q, x):
        if s % q != u % q or n % q != u % q: continue
        if (e0 and u <= 2) or (e1 and u >= q - 1) or (e0 and e1 and 1 <= u <= q): out.append((s, n, u))
    return out

if __name__ == '__main__':
    for q in map(int, sys.argv[1:]):
        t31 = [x for x in range(3, q * q - 1) if type31(q, x)]
        t4 = [x for x in range(3, q * q - 1) if type4(q, x)] if q >= 5 else []
        print(f'q={q}: type (3,1): {t31}', flush=True)
        print(f'      type (4):   {t4}', flush=True)
        if q == 7: print('   q=7, x=25: (3,1)', type31(7, 25), ' (4)', type4(7, 25))
        if q == 5:
            for x in (10, 13, 16): print(f'   q=5, x={x}: (3,1) {type31(5, x)}  (4) {type4(5, x)}')
