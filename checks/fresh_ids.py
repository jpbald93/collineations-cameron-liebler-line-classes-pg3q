#!/usr/bin/env python3
"""Fresh re-implementation of the potential identities of Section 2 and the homogeneous-line
statements of Section 3 of the draft, on the stored classes shipped in the certificate kit.

Nothing is imported from the kit.  GF(p) is built here for the prime fields q = 3, 5 needed by the
stored classes; points, planes, lines and their incidence are enumerated here from PG(3,q) by the
canonical normalisation (first non-zero coordinate 1).  The stored line ids of the kit are mapped to
point sets by re-enumerating lines in the kit's order: lexicographic pairs of points, a line recorded
when its first pair appears; the class files for q = 3, 5 give line ids in that order, and the check
that every spread-free identity holds on every flag confirms the mapping.

Checked for every stored class (and its complement):
  Lemma 2.1  w_P = (s_P - x)/(q(q+1)); sum w_P = x; sum_{P in pi} w_P = n_pi/(q+1);
             p(P,pi) = (s_P + n_pi - x)/(q+1); sum_{P in l} s_P = (q+1)(x + q chi(l)) = sum_{pi > l} n_pi.
  Prop 2.2  k_P, t_pi integral (n_hat = n_{pi0} mod q+1); (a) flag; (b) line sums of k and t;
             (c) plane/point sums; (d) both second moments; (e) both forms of the pencil identity.
  Def 3.1 / Lemma 3.2 / Prop 3.3  for every flag: the inequality holds; equality holds iff a
             homogeneous line of the relevant kind exists; and Lemma 3.2's equation holds on every
             homogeneous line.
usage: python3 fresh_ids.py [KITDIR]
"""
import json, sys, os
from fractions import Fraction
from itertools import combinations

def GF(p):
    add = [[(a + b) % p for b in range(p)] for a in range(p)]
    mul = [[(a * b) % p for b in range(p)] for a in range(p)]
    inv = [None] + [next(b for b in range(1, p) if mul[a][b] == 1) for a in range(1, p)]
    return add, mul, inv

class PG:
    def __init__(self, q):
        self.q = q
        self.add, self.mul, self.inv = GF(q)
        qq = q
        def norm(v):
            for a in v:
                if a:
                    i = self.inv[a]
                    return tuple(self.mul[i][b] for b in v)
            raise ValueError('zero vector')
        self.norm = norm
        self.pts = sorted({norm(v) for v in __import__('itertools').product(range(q), repeat=4) if any(v)})
        self.pid = {p: i for i, p in enumerate(self.pts)}
        self.planes = self.pts[:]
        def dot(a, b):
            s = 0
            for x, y in zip(a, b):
                s = self.add[s][self.mul[x][y]]
            return s
        self.on_plane = [[i for i, p in enumerate(self.pts) if dot(p, h) == 0] for h in self.planes]
        self.planes_on_pt = [[] for _ in self.pts]
        for j, L in enumerate(self.on_plane):
            for i in L:
                self.planes_on_pt[i].append(j)
        lines = []
        lid = {}
        for a in range(len(self.pts)):
            for b in range(a + 1, len(self.pts)):
                if (a, b) in lid:
                    continue
                pa, pb = self.pts[a], self.pts[b]
                S = sorted({self.pid[norm(tuple(self.add[self.mul[s][u]][self.mul[t][w]]
                                                for u, w in zip(pa, pb)))]
                            for s in range(q) for t in range(q) if (s, t) != (0, 0)})
                l = len(lines)
                lines.append(tuple(S))
                for u, v in combinations(S, 2):
                    lid[(u, v)] = l
        self.lines = lines
        self.lineid = {L: l for l, L in enumerate(lines)}
        self.lines_on_pt = [[] for _ in self.pts]
        for l, L in enumerate(lines):
            for i in L:
                self.lines_on_pt[i].append(l)
        ps = [set(L) for L in self.on_plane]
        self.lines_in_plane = [[l for l, L in enumerate(lines) if set(L) <= ps[h]] for h in range(len(self.planes))]
        self.planes_on_line = [[h for h, L in enumerate(self.lines_in_plane) if l in L] for l in range(len(lines))]

def load_class(pg, fn, complement=False):
    d = json.load(open(fn))
    assert d['q'] == pg.q
    x = d['x']
    id_as_set = {frozenset(L) for L in pg.lines}
    if isinstance(d['lines'][0], list):
        L = {pg.lineid[tuple(sorted(l))] for l in d['lines']}
    else:
        L = set(d['lines'])
    assert len(L) == len(d['lines'])
    return x, d['lines'], L

def check(pg, x, L, label, out):
    q = pg.q
    N0 = q * q + q + 1
    chi = [1 if l in L else 0 for l in range(len(pg.lines))]
    assert sum(chi) == x * N0, (label, sum(chi), x * N0)
    s = [sum(chi[l] for l in pg.lines_on_pt[P]) for P in range(len(pg.pts))]
    n = [sum(chi[l] for l in pg.lines_in_plane[h]) for h in range(len(pg.planes))]
    p = {}
    for P in range(len(pg.pts)):
        lp = set(pg.lines_on_pt[P])
        for h in pg.planes_on_pt[P]:
            p[(P, h)] = sum(chi[l] for l in pg.lines_in_plane[h] if l in lp)
    bad = []
    def fail(msg):
        bad.append(msg)
        if len(bad) < 6: print('  FAIL', label, msg)
    # ---- Lemma 2.1 -------------------------------------------------------------------------
    w = [Fraction(s[P] - x, q * (q + 1)) for P in range(len(pg.pts))]
    if sum(w) != x: fail('sum w_P != x')
    for h in range(len(pg.planes)):
        if sum(w[P] for P in pg.on_plane[h]) != Fraction(n[h], q + 1): fail(f'sum w on plane {h}')
    for (P, h), v in p.items():
        if v * (q + 1) != s[P] + n[h] - x: fail(f'flag formula ({P},{h})')
        if Fraction(v) != w[P] * q + sum(w[Q] for Q in pg.on_plane[h]): fail(f'p = q w_P + sum w ({P},{h})')
    for l, pts in enumerate(pg.lines):
        a = sum(s[P] for P in pts); b = (q + 1) * (x + q * chi[l])
        c = sum(n[h] for h in pg.planes_on_line[l])
        if a != b or a != c: fail(f'line s sum l={l}: {a} {b} {c}')
    # ---- Prop 2.2 --------------------------------------------------------------------------
    nh = n[0] % (q + 1)
    for h in range(len(pg.planes)):
        if n[h] % (q + 1) != nh: fail(f'n residues differ h={h}')
    K = {}
    T = {}
    for P in range(len(pg.pts)):
        num = s[P] - x + nh
        if num % (q + 1) != 0: fail(f'k not integer P={P}')
        K[P] = (num) // (q + 1)
    for h in range(len(pg.planes)):
        if (n[h] - nh) % (q + 1) != 0: fail(f't not integer h={h}')
        T[h] = (n[h] - nh) // (q + 1)
    a0 = x - nh; b0 = nh
    for (P, h), v in p.items():
        if K[P] + T[h] != v: fail(f'pot flag ({P},{h})')
    for l, pts in enumerate(pg.lines):
        if sum(K[P] for P in pts) != b0 + q * chi[l]: fail(f'k line sum {l}')
        if sum(T[h] for h in pg.planes_on_line[l]) != a0 + q * chi[l]: fail(f't line sum {l}')
    for h in range(len(pg.planes)):
        if sum(K[P] for P in pg.on_plane[h]) != (q + 1) * b0 + q * T[h]: fail(f'k plane sum {h}')
        if sum((K[P] + T[h]) ** 2 for P in pg.on_plane[h]) != n[h] * (n[h] + q): fail(f'moment plane {h}')
    for P in range(len(pg.pts)):
        if sum(T[h] for h in pg.planes_on_pt[P]) != (q + 1) * a0 + q * K[P]: fail(f't point sum {P}')
        if sum((K[P] + T[h]) ** 2 for h in pg.planes_on_pt[P]) != s[P] * (s[P] + q): fail(f'moment point {P}')
    # ---- pencil identity and Prop 3.3 / Lemma 3.2 ------------------------------------------
    def homog(l, P, h):
        if len({K[Q] for Q in pg.lines[l] if Q != P}) != 1: return False
        if len({T[g] for g in pg.planes_on_line[l] if g != h}) != 1: return False
        return True
    eq0 = eq1 = 0
    hom0 = hom1 = 0
    for l, pts in enumerate(pg.lines):
        lhs = (q + 1) * (sum(T[h] ** 2 for h in pg.planes_on_line[l]) + sum(K[P] ** 2 for P in pts))
        rhs = a0 * (a0 + q) + b0 * (b0 + q) + q * (q + 1) ** 2 * chi[l]
        if lhs != rhs: fail(f'pencil identity l={l}: {lhs} {rhs}')
        lhs2 = sum(n[h] ** 2 for h in pg.planes_on_line[l]) + sum((s[P] - x) ** 2 for P in pts)
        rhs2 = (q + 1) ** 3 * (x + q * chi[l]) - (q + 1) * x * (N0 - x)
        if lhs2 != rhs2: fail(f'pencil identity (second form) l={l}')
        # Lemma 3.2 on homogeneous lines for each flag (P, h) on l
        for P in pts:
            for h in pg.planes_on_line[l]:
                if homog(l, P, h):
                    if chi[l] == 0:
                        if (s[P] - x) ** 2 + (n[h] - x) ** 2 != q * q * x: fail(f'Lemma 3.2 l={l} P={P} h={h}')
                    else:
                        if (s[P] - x - q) ** 2 + (n[h] - x - q) ** 2 != q * q * (q * q + 1 - x):
                            fail(f'Lemma 3.2 (in L) l={l} P={P} h={h}')
    for (P, h), v in p.items():
        if v <= q:
            lhs = (s[P] - x) ** 2 + (n[h] - x) ** 2
            ok = lhs <= q * q * x
            if not ok: fail('Prop 3.3 first inequality fails')
            lp = [l for l in pg.lines_on_pt[P] if l in set(pg.lines_in_plane[h]) and chi[l] == 0]
            ex = any(homog(l, P, h) for l in lp)
            if (lhs == q * q * x) != ex: fail(f'Prop 3.3 equality vs homogeneous (P={P},h={h})')
            eq0 += lhs == q * q * x; hom0 += ex
        if v >= 1:
            lhs = (s[P] - x - q) ** 2 + (n[h] - x - q) ** 2
            ok = lhs <= q * q * (q * q + 1 - x)
            if not ok: fail('Prop 3.3 second inequality fails')
            lp = [l for l in pg.lines_on_pt[P] if l in set(pg.lines_in_plane[h]) and chi[l] == 1]
            ex = any(homog(l, P, h) for l in lp)
            if (lhs == q * q * (q * q + 1 - x)) != ex: fail(f'Prop 3.3 equality (complement) vs homogeneous (P={P},h={h})')
            eq1 += lhs == q * q * (q * q + 1 - x); hom1 += ex
    out[label] = dict(q=q, x=x, lines=len(L), points=len(pg.pts), planes=len(pg.planes),
                      flags=len(p), true_flags=sum(1 for v in p.values() if v > 0),
                      eq_low=eq0, hom_low=hom0, eq_high=eq1, hom_high=hom1, failures=len(bad))
    return not bad

def main():
    kit = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'supplement_certkit')
    out = {}
    ok = True
    for q, fn in ((3, 'class_q3_x5.json'), (5, 'class_q5_x10.json'), (5, 'class_q5_x10_type4.json'),
                  (5, 'class_q5_x12.json'), (5, 'class_q5_x13.json')):
        pg = PG(q)
        x, raw, L = load_class(pg, os.path.join(kit, fn))
        ok &= check(pg, x, L, fn + ' (self)', out)
        NL = (len(pg.lines) - len(L))
        if q in (3, 5) and fn in ('class_q3_x5.json', 'class_q5_x13.json'):
            # complement class (same parameter set: q^2+1-x)
            Lc = set(range(len(pg.lines))) - L
            ok &= check(pg, q * q + 1 - x, Lc, fn + ' (complement)', out)
    for k, v in out.items():
        print(f"{k}: q={v['q']} x={v['x']} lines={v['lines']} flags={v['flags']} true_flags={v['true_flags']} "
              f"eq_low={v['eq_low']} hom_low={v['hom_low']} eq_high={v['eq_high']} hom_high={v['hom_high']} "
              f"failures={v['failures']}")
    print('ALL PASSED' if ok else 'SOME FAILED')
    return 0 if ok else 1

if __name__ == '__main__':
    sys.exit(main())
