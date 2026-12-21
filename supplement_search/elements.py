"""Representatives of prime-order collineations of PG(3,q), q prime, and CP-SAT tests for invariant
Cameron-Liebler classes (flag equations + y_l = y_{g(l)})."""
import itertools, sys
from pg3 import PG3, norm

def polymulmod(a, b, f, q):                       # polynomials as coefficient lists, low degree first; f monic
    d = len(f) - 1; r = [0] * (2 * d)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % q
    for i in range(len(r) - 1, d - 1, -1):
        c = r[i]
        if c:
            for j in range(d + 1): r[i - d + j] = (r[i - d + j] - c * f[j]) % q
    return r[:d]

def irreducible(d, q):
    for coeffs in itertools.product(range(q), repeat=d):
        f = list(coeffs) + [1]
        if f[0] == 0: continue
        # irreducible iff x^(q^d) = x mod f and gcd conditions: test no root in GF(q^k), k<d, by brute order check
        x = [0, 1] + [0] * (d - 2) if d > 1 else [0]
        def powx(e):
            res = [1] + [0] * (d - 1); base = x[:]
            while e:
                if e & 1: res = polymulmod(res, base, f, q)
                base = polymulmod(base, base, f, q); e >>= 1
            return res
        if powx(q ** d) != x: continue
        if all(powx(q ** k) != x for k in range(1, d) if d % k == 0): return f
    raise ValueError

class Field:
    def __init__(self, d, q):
        self.d, self.q, self.f = d, q, irreducible(d, q)
        self.N = q ** d - 1
        for c in itertools.product(range(q), repeat=d):
            e = list(c)
            if not any(e): continue
            if self.order(e) == self.N: self.prim = e; break
    def mul(self, a, b): return polymulmod(a, b, self.f, self.q)
    def pow(self, a, e):
        res = [1] + [0] * (self.d - 1); base = a[:]
        while e:
            if e & 1: res = self.mul(res, base)
            base = self.mul(base, base); e >>= 1
        return res
    def order(self, a):
        one = [1] + [0] * (self.d - 1); N = self.q ** self.d - 1
        ps = [p for p in range(2, N + 1) if N % p == 0 and all(p % r for r in range(2, int(p ** .5) + 1))]
        o = N
        for p in ps:
            while o % p == 0 and self.pow(a, o // p) == one: o //= p
        return o
    def element_of_order(self, r, k=1): return self.pow(self.prim, k * self.N // r)
    def matrix(self, b):                        # matrix of multiplication by b on basis 1, x, ..., x^{d-1}
        cols = []
        for i in range(self.d):
            e = [0] * self.d; e[i] = 1; cols.append(self.mul(b, e))
        return [[cols[j][i] for j in range(self.d)] for i in range(self.d)]

def blockdiag(*Ms):
    n = sum(len(M) for M in Ms); A = [[0] * n for _ in range(n)]; o = 0
    for M in Ms:
        for i in range(len(M)):
            for j in range(len(M)): A[o + i][o + j] = M[i][j]
        o += len(M)
    return A

def matorder(A, q):
    n = len(A); M = [row[:] for row in A]
    for k in range(1, 10 ** 6):
        # projective order: smallest k with A^k scalar
        s = M[0][0]
        if all(M[i][j] == (s if i == j else 0) for i in range(n) for j in range(n)) and s: return k
        M = [[sum(M[i][t] * A[t][j] for t in range(n)) % q for j in range(n)] for i in range(n)]

def action(G, A):
    q = G.q
    app = lambda v: norm(tuple(sum(A[i][j] * v[j] for j in range(4)) % q for i in range(4)), q)
    ptmap = [G.pid[app(p)] for p in G.pts]
    lid = {L: l for l, L in enumerate(G.lines)}
    linemap = [lid[tuple(sorted(ptmap[i] for i in L))] for L in G.lines]
    return ptmap, linemap

def invariant_class(G, A, x, secs=60):
    from ortools.sat.python import cp_model
    q = G.q; ptmap, linemap = action(G, A)
    m = cp_model.CpModel(); y = [m.NewBoolVar('') for _ in G.lines]
    for l in range(len(G.lines)): m.Add(y[l] == y[linemap[l]])
    lip = [set(G.lines_in_plane[H]) for H in range(len(G.planes))]
    for P in range(len(G.pts)):
        sP = sum(y[l] for l in G.lines_on_pt[P])
        for H in G.planes_on_pt[P]:
            pen = [l for l in G.lines_on_pt[P] if l in lip[H]]
            m.Add(sP + sum(y[l] for l in G.lines_in_plane[H]) == x + (q + 1) * sum(y[l] for l in pen))
    m.Add(sum(y) == x * (q * q + q + 1))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 1
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): return 'FEASIBLE', [l for l in range(len(G.lines)) if sv.Value(y[l])]
    return sv.StatusName(st), None

def representatives(q):
    """name -> matrix, for prime q."""
    reps = {}
    I = lambda n: [[int(i == j) for j in range(n)] for i in range(n)]
    for d in (2, 3, 4):
        F = Field(d, q); N = F.N
        for r in sorted({r for r in range(3, N + 1) if N % r == 0 and all(r % s for s in range(2, int(r ** .5) + 1))}):
            if any((q ** e - 1) % r == 0 for e in range(1, d)): continue   # ord_r(q) = d exactly
            b = F.element_of_order(r)
            if d == 4: reps[f'ord{r} (ord_r(q)=4, no fixed subspace)'] = F.matrix(b)
            if d == 3: reps[f'ord{r} (ord_r(q)=3, fixes point+plane)'] = blockdiag(I(1), F.matrix(b))
            if d == 2:
                reps[f'ord{r} C1 diag(I2,B)'] = blockdiag(I(2), F.matrix(b))
                reps[f'ord{r} C3 diag(B,B) (GF(q^2)-scalar)'] = blockdiag(F.matrix(b), F.matrix(b))
                for j in range(2, r):
                    if j % r not in (1, q % r):
                        reps[f'ord{r} C2 diag(B,B^{j})'] = blockdiag(F.matrix(b), F.matrix(F.pow(b, j))); break
    # r | q-1: homologies; r = 2 included (q odd)
    for r in [r for r in range(2, q) if (q - 1) % r == 0 and all(r % s for s in range(2, int(r ** .5) + 1))]:
        mu = next(a for a in range(2, q) if pow(a, r, q) == 1)
        D = lambda *e: [[e[i] if i == j else 0 for j in range(4)] for i in range(4)]
        reps[f'ord{r} homology (3,1)'] = D(mu, 1, 1, 1)
        reps[f'ord{r} biaxial (2,2)'] = D(mu, mu, 1, 1)
        if r > 2: reps[f'ord{r} (2,1,1) mu,mu^-1? diag(mu,mu^2,1,1)'] = D(mu, pow(mu, 2, q), 1, 1)
        if r == 2:
            lam = next(a for a in range(2, q) if pow(a, (q - 1) // 2, q) == q - 1)
            C = [[0, lam], [1, 0]]; reps['ord2 fixed-point-free (GF(q^2)-scalar)'] = blockdiag(C, C)
    J = lambda sizes: blockdiag(*[[[1 if i == j else (1 if j == i + 1 else 0) for j in range(s)] for i in range(s)] for s in sizes])
    reps[f'ord{q} elation (2,1,1)'] = J([2, 1, 1]); reps[f'ord{q} unipotent (2,2)'] = J([2, 2])
    reps[f'ord{q} unipotent (3,1)'] = J([3, 1])
    if q >= 5: reps[f'ord{q} unipotent (4)'] = J([4])
    return reps

if __name__ == '__main__':
    q = int(sys.argv[1]); xs = [int(v) for v in sys.argv[2].split(',')]; secs = float(sys.argv[3])
    G = PG3(q)
    for name, A in representatives(q).items():
        o = matorder(A, q)
        res = []
        for x in xs:
            st, L = invariant_class(G, A, x, secs); res.append(f'x={x}:{st}')
        print(f'{name} [order {o}]: ' + ', '.join(res), flush=True)
