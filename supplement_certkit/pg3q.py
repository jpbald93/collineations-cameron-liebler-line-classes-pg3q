"""PG(3,q) for any prime power q (tables for GF(q)), elements of prime order, and orbit CP-SAT models for classes
invariant under a cyclic group.  Field elements are integers 0..q-1; GF(p^e) is built from a monic irreducible
polynomial of degree e over GF(p), element = coefficient vector read base p."""
import itertools, sys

class GF:
    def __init__(self, q):
        p = next(p for p in range(2, q + 1) if q % p == 0); e = 0; t = q
        while t > 1: t //= p; e += 1
        self.q, self.p, self.e = q, p, e
        if e == 1:
            self.add = [[(a + b) % p for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        else:
            f = self._irreducible(p, e)
            vec = lambda a: [(a // p ** i) % p for i in range(e)]
            num = lambda v: sum(c * p ** i for i, c in enumerate(v))
            def pm(a, b):
                r = [0] * (2 * e)
                for i, x in enumerate(a):
                    for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
                for i in range(2 * e - 1, e - 1, -1):
                    c = r[i]
                    if c:
                        for j in range(e + 1): r[i - e + j] = (r[i - e + j] - c * f[j]) % p
                return r[:e]
            self.add = [[num([(x + y) % p for x, y in zip(vec(a), vec(b))]) for b in range(q)] for a in range(q)]
            self.mul = [[num(pm(vec(a), vec(b))) for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(1, q) if self.mul[a][b] == 1) for a in range(1, q)]
        self.frob = [self.pw(a, p) for a in range(q)]
    @staticmethod
    def _irreducible(p, e):
        for coeffs in itertools.product(range(p), repeat=e):
            f = list(coeffs) + [1]
            if f[0] == 0: continue
            if all(sum(c * t ** i for i, c in enumerate(f)) % p for t in range(p)) or e > 3:
                if e <= 3: return f
                raise NotImplementedError
        raise ValueError
    def pw(self, a, n):
        r = 1
        for _ in range(n): r = self.mul[r][a]
        return r
    def order(self, a):
        k, v = 1, a
        while v != 1: v = self.mul[v][a]; k += 1
        return k

class PG3q:
    def __init__(self, q):
        F = GF(q); self.F = F; self.q = q
        def norm(v):
            for a in v:
                if a:
                    i = F.inv[a]; return tuple(F.mul[i][b] for b in v)
        self.norm = norm
        self.pts = sorted({norm(v) for v in itertools.product(range(q), repeat=4) if any(v)})
        self.pid = {p: i for i, p in enumerate(self.pts)}
        dot = lambda a, b: F.add[F.add[F.mul[a[0]][b[0]]][F.mul[a[1]][b[1]]]][F.add[F.mul[a[2]][b[2]]][F.mul[a[3]][b[3]]]]
        self.planes = self.pts[:]
        self.pts_on_plane = [[i for i, p in enumerate(self.pts) if dot(p, h) == 0] for h in self.planes]
        self.planes_on_pt = [[] for _ in self.pts]
        for j, L in enumerate(self.pts_on_plane):
            for i in L: self.planes_on_pt[i].append(j)
        lines = {}; lid = {}
        for a in range(len(self.pts)):
            for b in range(a + 1, len(self.pts)):
                if (a, b) in lid: continue
                pa, pb = self.pts[a], self.pts[b]
                S = sorted({self.pid[norm(tuple(F.add[F.mul[s][u]][F.mul[t][w]] for u, w in zip(pa, pb)))]
                            for s in range(q) for t in range(q) if (s, t) != (0, 0)})
                l = len(lines); lines[l] = tuple(S)
                for u, v in itertools.combinations(S, 2): lid[(u, v)] = l
        self.lines = [lines[l] for l in range(len(lines))]
        self.lineid = {L: l for l, L in enumerate(self.lines)}
        self.lines_on_pt = [[] for _ in self.pts]
        for l, L in enumerate(self.lines):
            for i in L: self.lines_on_pt[i].append(l)
        ps = [set(L) for L in self.pts_on_plane]
        self.lines_in_plane = [[] for _ in self.planes]
        for l, L in enumerate(self.lines):
            for j in self.planes_on_pt[L[0]]:
                if L[1] in ps[j] and L[2] in ps[j]: self.lines_in_plane[j].append(l)
    def apply(self, A, v, semi=0):
        F = self.F
        if semi: v = tuple(F.frob[a] for a in v)
        out = []
        for i in range(4):
            s = 0
            for j in range(4): s = F.add[s][F.mul[A[i][j]][v[j]]]
            out.append(s)
        return self.norm(tuple(out))
    def action(self, A, semi=0):
        ptmap = [self.pid[self.apply(A, p, semi)] for p in self.pts]
        linemap = [self.lineid[tuple(sorted(ptmap[i] for i in L))] for L in self.lines]
        return ptmap, linemap

def orbits(perm):
    seen = [False] * len(perm); orb = []; rep = [0] * len(perm)
    for i in range(len(perm)):
        if seen[i]: continue
        o = []; j = i
        while not seen[j]: seen[j] = True; o.append(j); rep[j] = len(orb); j = perm[j]
        orb.append(o)
    return orb, rep

def orbit_model(G, A, x, secs, semi=0, workers=1, hint=None, extra_eqs=None):
    """CP-SAT on line-orbit variables; flag equations for one flag per point orbit and plane through it."""
    from ortools.sat.python import cp_model
    q = G.q; ptmap, linemap = G.action(A, semi)
    lorb, lrep = orbits(linemap); porb, _ = orbits(ptmap)
    m = cp_model.CpModel(); y = [m.NewBoolVar('') for _ in lorb]
    lip = [set(G.lines_in_plane[h]) for h in range(len(G.planes))]
    for o in porb:
        P = o[0]
        sP = {}
        for l in G.lines_on_pt[P]: sP[lrep[l]] = sP.get(lrep[l], 0) + 1
        for H in G.planes_on_pt[P]:
            co = dict(sP)
            for l in G.lines_in_plane[H]: co[lrep[l]] = co.get(lrep[l], 0) + 1
            for l in G.lines_on_pt[P]:
                if l in lip[H]: co[lrep[l]] = co.get(lrep[l], 0) - (q + 1)
            m.Add(sum(c * y[v] for v, c in co.items() if c) == x)
    m.Add(sum(len(o) * y[i] for i, o in enumerate(lorb)) == x * (q * q + q + 1))
    if extra_eqs: extra_eqs(m, y, lorb, lrep)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(m)
    sol = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [l for i, o in enumerate(lorb) if sv.Value(y[i]) for l in o]
    return sv.StatusName(st), sol, len(lorb)

def strong_model(G, A, x, secs, semi=0, workers=1, fix=None, quadratic=True, params=None, build_only=False, flagcuts=False,
                 moments=False, symperms=None):
    """Line-orbit model plus the (implied) potentials: n^ in [0,q], k on point orbits, t on plane orbits with
    s_P = x - n^ + (q+1) k_P, n_H = n^ + (q+1) t_H, pencil = k_P + t_H, line identities, and (optionally)
    the pencil identity and plane second moments.  fix: dict of extra constraints {('s', P): v, ('n', H): v}."""
    from ortools.sat.python import cp_model
    q = G.q; N = q * q + q + 1; ptmap, linemap = G.action(A, semi)
    lorb, lrep = orbits(linemap); porb, prep = orbits(ptmap)
    # plane permutation
    hid = {tuple(sorted(L)): h for h, L in enumerate(G.pts_on_plane)}
    hmap = [hid[tuple(sorted(ptmap[i] for i in G.pts_on_plane[h]))] for h in range(len(G.planes))]
    horb, hrep = orbits(hmap)
    m = cp_model.CpModel(); y = [m.NewBoolVar('') for _ in lorb]
    nh = m.NewIntVar(0, q, 'nh')
    kv = [m.NewIntVar(-(x + q) // (q + 1) - 1, (N + q) // (q + 1) + 1, '') for _ in porb]
    tv = [m.NewIntVar(-(q) // (q + 1) - 1, (N) // (q + 1) + 1, '') for _ in horb]
    Y = lambda l: y[lrep[l]]
    lip = [set(G.lines_in_plane[h]) for h in range(len(G.planes))]
    for o in porb:
        P = o[0]; m.Add(sum(Y(l) for l in G.lines_on_pt[P]) == x - nh + (q + 1) * kv[prep[P]])
        for H in G.planes_on_pt[P]:
            m.Add(sum(Y(l) for l in G.lines_on_pt[P] if l in lip[H]) == kv[prep[P]] + tv[hrep[H]])
    for o in horb:
        H = o[0]; m.Add(sum(Y(l) for l in G.lines_in_plane[H]) == nh + (q + 1) * tv[hrep[H]])
    planes_on_line = {}
    for o in lorb:
        l = o[0]; L = G.lines[l]
        m.Add(sum(kv[prep[P]] for P in L) == nh + q * y[lrep[l]])
        Hs = [h for h in G.planes_on_pt[L[0]] if l in lip[h]]; planes_on_line[l] = Hs
        m.Add(sum(tv[hrep[h]] for h in Hs) == x - nh + q * y[lrep[l]])
    m.Add(sum(len(o) * y[i] for i, o in enumerate(lorb)) == x * N)
    if quadratic:
        ksq = [m.NewIntVar(0, 400, '') for _ in porb]; tsq = [m.NewIntVar(0, 400, '') for _ in horb]
        for i in range(len(porb)): m.AddMultiplicationEquality(ksq[i], [kv[i], kv[i]])
        for i in range(len(horb)): m.AddMultiplicationEquality(tsq[i], [tv[i], tv[i]])
        a2 = m.NewIntVar(0, 4 * N * N, ''); b2 = m.NewIntVar(0, 4 * N * N, '')
        av = m.NewIntVar(-N, N, ''); m.Add(av == x - nh)
        m.AddMultiplicationEquality(a2, [av, av]); m.AddMultiplicationEquality(b2, [nh, nh])
        for o in lorb:
            l = o[0]; L = G.lines[l]
            m.Add((q + 1) * (sum(tsq[hrep[h]] for h in planes_on_line[l]) + sum(ksq[prep[P]] for P in L))
                  == a2 + q * av + b2 + q * nh + q * (q + 1) ** 2 * y[lrep[l]])
    if moments:
        # redundant (implied) identities, v0.8: sum of k over a plane, sum of t over the planes through a point, and the
        # second moments  sum_{P in pi} p(P,pi)^2 = n(n+q),  sum_{pi on P} p(P,pi)^2 = s(s+q), written with n-hat:
        #   sum_{P in pi} k_P   = q t_pi + (q+1) nh
        #   sum_{pi on P} t_pi  = q k_P + (q+1) (x - nh)
        #   sum_{P in pi} k_P^2 = -q t_pi^2 + q (q+1) t_pi + nh^2 + q nh
        #   sum_{pi on P} t_pi^2 = -q k_P^2 + q (q+1) k_P + (x-nh)^2 + q (x-nh)
        assert quadratic
        for o in horb:
            H = o[0]; j = hrep[H]; Ps = G.pts_on_plane[H]
            m.Add(sum(kv[prep[P]] for P in Ps) == q * tv[j] + (q + 1) * nh)
            m.Add(sum(ksq[prep[P]] for P in Ps) == -q * tsq[j] + q * (q + 1) * tv[j] + b2 + q * nh)
        for o in porb:
            P = o[0]; i = prep[P]; Hs_ = G.planes_on_pt[P]
            m.Add(sum(tv[hrep[H]] for H in Hs_) == q * kv[i] + (q + 1) * av)
            m.Add(sum(tsq[hrep[H]] for H in Hs_) == -q * ksq[i] + q * (q + 1) * kv[i] + a2 + q * av)
    if flagcuts:
        # flag inequality (notes, Remark rem:flagineq): for every flag (P,H) with p(P,H) <= q,
        # (s_P-x)^2 + (n_H-x)^2 <= q^2 x; with p(P,H) >= 1, (s_P-x-q)^2 + (n_H-x-q)^2 <= q^2 (q^2+1-x)
        dv = [m.NewIntVar(-x, N - x, '') for _ in porb]; ev = [m.NewIntVar(-x, N - x, '') for _ in horb]
        S2 = [m.NewIntVar(0, N * N, '') for _ in porb]; N2 = [m.NewIntVar(0, N * N, '') for _ in horb]
        for i in range(len(porb)):
            m.Add(dv[i] == (q + 1) * kv[i] - nh); m.AddMultiplicationEquality(S2[i], [dv[i], dv[i]])
        for j in range(len(horb)):
            m.Add(ev[j] == nh + (q + 1) * tv[j] - x); m.AddMultiplicationEquality(N2[j], [ev[j], ev[j]])
        for o in porb:
            P = o[0]; i = prep[P]
            for H in G.planes_on_pt[P]:
                j = hrep[H]; pv = kv[i] + tv[j]
                le = m.NewBoolVar(''); ge = m.NewBoolVar('')
                m.Add(pv <= q).OnlyEnforceIf(le); m.Add(pv >= q + 1).OnlyEnforceIf(le.Not())
                m.Add(pv >= 1).OnlyEnforceIf(ge); m.Add(pv <= 0).OnlyEnforceIf(ge.Not())
                m.Add(S2[i] + N2[j] <= q * q * x).OnlyEnforceIf(le)
                m.Add(S2[i] + N2[j] - 2 * q * (dv[i] + ev[j]) + 2 * q * q <= q * q * (q * q + 1 - x)).OnlyEnforceIf(ge)
    if fix:
        for (kind, idx), v in fix.items():
            if kind == 's': m.Add(sum(Y(l) for l in G.lines_on_pt[idx]) == v)
            if kind == 'n': m.Add(sum(Y(l) for l in G.lines_in_plane[idx]) == v)
            if kind == 'l': m.Add(Y(idx) == v)
            if kind == 'nh': m.Add(nh == v)
            if kind == 'kpar':                       # k at point idx has parity v
                u = m.NewIntVar(-200, 200, ''); m.Add(kv[prep[idx]] == 2 * u + v)
    if symperms:
        # lex-leader symmetry breaking (v0.8): each lp is a permutation of the lines that commutes with A and maps the
        # set of solutions (with all the fixings above) to itself; we keep only y >=_lex y o pi, where pi is the induced
        # permutation of line orbits.  One-sided encoding: eq_i & (y_i == y'_i) -> eq_{i+1}, eq_i -> y_i >= y'_i; the
        # lex-largest member of each symmetry class (with exact eq values) satisfies it, so this is sound.
        oid = {l: i for i, o in enumerate(lorb) for l in o}; seen_pi = {tuple(range(len(lorb)))}
        for lp in symperms:
            pi = [oid[lp[lorb[i][0]]] for i in range(len(lorb))]
            if tuple(pi) in seen_pi: continue
            seen_pi.add(tuple(pi))
            eq = None
            for i in range(len(lorb)):
                j = pi[i]
                if j == i: continue
                if eq is None: m.Add(y[i] >= y[j])
                else: m.Add(y[i] >= y[j]).OnlyEnforceIf(eq)
                e2 = m.NewBoolVar(''); pre = [] if eq is None else [eq.Not()]
                m.AddBoolOr([e2] + pre + [y[i], y[j]]); m.AddBoolOr([e2] + pre + [y[i].Not(), y[j].Not()])
                eq = e2
    if build_only == 2: return m, y, lorb, kv, tv, prep, hrep, nh
    if build_only: return m, y, lorb
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    if params:
        for k_, v_ in params.items(): setattr(sv.parameters, k_, v_)
    st = sv.Solve(m)
    sol = [l for i, o in enumerate(lorb) if sv.Value(y[i]) for l in o] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return sv.StatusName(st), sol, len(lorb)
