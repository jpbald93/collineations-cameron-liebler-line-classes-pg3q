"""Prime-order elements of PGL(4,q) for prime powers q (via GF(q^d) as a GF(q)-space)."""
import itertools, random
from pg3q import GF

class Ext:
    """GF(q^d) = GF(q)[t]/(f), f monic irreducible of degree d over GF(q)."""
    def __init__(self, F, d):
        self.F, self.d = F, d; self.f = self._irr()
    def _pmul(self, a, b):
        F, d, f = self.F, self.d, self.f; r = [0] * (2 * d)
        for i, x in enumerate(a):
            if not x: continue
            for j, y in enumerate(b): r[i + j] = F.add[r[i + j]][F.mul[x][y]]
        for i in range(2 * d - 1, d - 1, -1):
            c = r[i]
            if c:
                for j in range(d + 1): r[i - d + j] = F.add[r[i - d + j]][F.neg[F.mul[c][f[j]]]]
        return r[:d]
    def _irr(self):
        F, d = self.F, self.d
        for coeffs in itertools.product(range(F.q), repeat=d):
            f = list(coeffs) + [1]
            if f[0] == 0: continue
            self.f = f
            # irreducible iff t^(q^d) = t and t^(q^k) != t for k | d, k < d  (d <= 4)
            t = [0, 1] + [0] * (d - 2)
            def frobk(k):
                v = t[:]
                for _ in range(k):
                    v = self.pw(v, F.q)
                return v
            if frobk(d) == t and all(frobk(k) != t for k in range(1, d) if d % k == 0): return f
        raise ValueError
    def pw(self, a, n):
        r = [1] + [0] * (self.d - 1); b = a[:]
        while n:
            if n & 1: r = self._pmul(r, b)
            b = self._pmul(b, b); n >>= 1
        return r
    def element_of_order(self, r):
        N = self.F.q ** self.d - 1; one = [1] + [0] * (self.d - 1)
        random.seed(r)
        while True:
            a = [random.randrange(self.F.q) for _ in range(self.d)]
            if not any(a): continue
            b = self.pw(a, N // r)
            if b != one: return b
    def matrix(self, b):
        cols = []
        for i in range(self.d):
            e = [0] * self.d; e[i] = 1; cols.append(self._pmul(b, e))
        return [[cols[j][i] for j in range(self.d)] for i in range(self.d)]

def blockdiag(*Ms):
    n = sum(len(M) for M in Ms); A = [[0] * n for _ in range(n)]; o = 0
    for M in Ms:
        for i in range(len(M)):
            for j in range(len(M)): A[o + i][o + j] = M[i][j]
        o += len(M)
    return A

def ordq(r, q):
    k, v = 1, q % r
    while v != 1: v = v * q % r; k += 1
    return k

def representatives(q):
    F = GF(q); reps = {}; I = lambda n: [[int(i == j) for j in range(n)] for i in range(n)]
    N = (q ** 4 - 1) * (q ** 3 - 1) * (q ** 2 - 1)
    primes = [r for r in range(2, max(q ** 2 + q + 2, q + 2)) if N % r == 0 and all(r % s for s in range(2, int(r ** .5) + 1))]
    for r in primes:
        if r == F.p: continue
        d = ordq(r, q)
        if d == 4:
            E = Ext(F, 4); reps[f'ord{r} d=4'] = E.matrix(E.element_of_order(r))
        elif d == 3:
            E = Ext(F, 3); reps[f'ord{r} d=3'] = blockdiag(I(1), E.matrix(E.element_of_order(r)))
        elif d == 2:
            E = Ext(F, 2); b = E.element_of_order(r); B = E.matrix(b)
            reps[f'ord{r} C1'] = blockdiag(I(2), B); reps[f'ord{r} C3'] = blockdiag(B, B)
            # C2: B and B^j with j not in {1, q} mod r
            for j in range(2, r):
                if j % r not in (1, q % r):
                    reps[f'ord{r} C2'] = blockdiag(B, E.matrix(E.pw(b, j))); break
        elif d == 1:
            mu = next(a for a in range(1, q) if a != 1 and F.order(a) == r)
            D = lambda *e: [[e[i] if i == j else 0 for j in range(4)] for i in range(4)]
            reps[f'ord{r} homology'] = D(mu, 1, 1, 1); reps[f'ord{r} biaxial'] = D(mu, mu, 1, 1)
            if r > 2: reps[f'ord{r} (2,1,1)'] = D(mu, F.mul[mu][mu], 1, 1)
            if r == 2:
                lam = next(a for a in range(1, q) if all(F.mul[b][b] != a for b in range(q)))
                C = [[0, lam], [1, 0]]; reps['ord2 fpf'] = blockdiag(C, C)
    J = lambda sizes: blockdiag(*[[[1 if i == j else (1 if j == i + 1 else 0) for j in range(s)] for i in range(s)] for s in sizes])
    reps[f'ord{F.p} elation'] = J([2, 1, 1]); reps[f'ord{F.p} unip(2,2)'] = J([2, 2]); reps[f'ord{F.p} unip(3,1)'] = J([3, 1])
    if F.p >= 5: reps[f'ord{F.p} unip(4)'] = J([4])
    return reps
