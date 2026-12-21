"""Generate the OPB instances behind every computer claim of the paper, one file per subproblem.
The case split of each claim is the paper's (it rests on hand-proved statements, named below); within a case the
subproblems are the same as in the CP-SAT searches.  All instances should be UNSATISFIABLE.

  family        claim (paper)                                       hand-proved input              instances
  q9_ord13      PG(3,9), order 13, x = 36, 37                       Thm B: (s,n) in the 4 cases      4
  q9_c2_x37     PG(3,9), order 5 type (C2), x = 37                   Thm C                            1
  q9_biax_x36   PG(3,9), biaxial involution, x = 36                  Thm biax, Lemma trans            2
  q9_ord7_x36   PG(3,9), order 7, x = 36, case (70,56)               Thm B, normaliser               9438
  q9_ord7_x37   PG(3,9), order 7, x = 37, case (56,21)               Thm B, normaliser               9438
  q13_x52       PG(3,13), type (4), x = 52, (s,n) = (130,104)        Thm u4, normaliser                13
  q13_torus     PG(3,13), x = 52, 65, <g> with a torus element of order 3, 4, 6, 12                        8
  q17_x85_1s    PG(3,17), type (4), x = 85, (s,n) = (204,187)        Thm u4, normaliser                98
  q17_x85_2s    the same, one-sided cube 12 split two-sided          Thm u4                         19448
  q17_x85_2s_solver   the 136 of q17_x85_2s that the pencil checks did not eliminate                  136

The dual cases ((s,n) swapped) follow by duality; the order-7 cases with n_H0 = 0 or s_P0 = 0 are affine (other paper).
For q17_x85, the 97 one-sided cubes other than cube 12 together with all of q17_x85_2s cover the claim; with
q17_x85_2s_solver instead, the claim also uses the pencil-identity checks (exact arithmetic, type4_2s.py).
For q9_ord7_*, certifying every instance makes the claim independent of the planar prechecks.

Instances use the extended model of pbmodel.py (with the identities of Proposition pot) unless CERT_MODEL=pure.
usage: python3 cert/instances.py list
       [CERT_MODEL=pure] python3 cert/instances.py write FAMILY OUTDIR [START END]
"""
import sys, os, itertools
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, '..')); sys.path.insert(0, here)
from pbmodel import PBModel as _PB
EXT = os.environ.get('CERT_MODEL', 'extended') != 'pure'
def PBModel(G, A, x, q):
    return _PB(G, A, x, q, extended=EXT)

def _fixed_pt_plane(G, A):
    pm, _ = G.action(A)
    P0 = [P for P in range(len(G.pts)) if pm[P] == P]
    hid = {tuple(sorted(L)): h for h, L in enumerate(G.pts_on_plane)}
    H0 = [h for h in range(len(G.planes)) if hid[tuple(sorted(pm[i] for i in G.pts_on_plane[h]))] == h]
    return P0, H0

def fam_q9_whole(key, cases):
    from pg3q import PG3q
    from elementsq import representatives
    G = PG3q(9); reps = representatives(9); name = next(n for n in reps if n.startswith(key)); A = reps[name]
    for x, sn in cases:
        M = PBModel(G, A, x, 9); card = []
        if sn:
            P0, H0 = _fixed_pt_plane(G, A); assert len(P0) == 1 and len(H0) == 1
            card = [(G.lines_on_pt[P0[0]], sn[0]), (G.lines_in_plane[H0[0]], sn[1])]
        tag = f'{key.replace(" ", "_")}_x{x}' + (f'_s{sn[0]}_n{sn[1]}' if sn else '')
        yield tag, M.opb(None, card, comment=f'PG(3,9), {name}, x={x}, (s_P0,n_H0)={sn}')

def fam_biax_x36():
    ns = {}; argv = sys.argv; sys.argv = ['q9_biax2.py']
    cwd = os.getcwd(); os.chdir(os.path.join(here, '..'))
    exec(open('q9_biax2.py').read().split("if __name__ == '__main__':")[0], ns)
    os.chdir(cwd); sys.argv = argv
    G, A, L1, L2, l1, l2 = ns['G'], ns['A'], ns['L1'], ns['L2'], ns['l1'], ns['l2']
    M = PBModel(G, A, 36, 9)
    cubes = [((1, 1), Ar, Br) for Ar in ns['subset_reps'](ns['P1'], 3) for Br in ns['subset_reps'](ns['P2'], 6)]
    for ci, ((c1, c2), Ar, Br) in enumerate(cubes):
        fix = {l1: c1, l2: c2}
        for i, P in enumerate(L1):
            for j, Q in enumerate(L2): fix[ns['transversal'](P, Q)] = int(i in Ar) ^ int(j in Br)
        yield f'biax_x36_conf{ci}', M.opb(fix, comment=f'PG(3,9), biaxial involution, x=36, A={Ar}, B={Br}')

def fam_ord7(x, s0, n0):
    cwd = os.getcwd(); os.chdir(os.path.join(here, '..'))
    import q9_ord7_cubes as m7
    os.chdir(cwd)
    M = PBModel(m7.G, m7.A, x, 9)
    star, plane = m7.G.lines_on_pt[m7.P0], m7.G.lines_in_plane[m7.H0]
    for ci, (S, T) in enumerate(m7.cubes(s0 // 7, n0 // 7, 'both')):
        S, T = set(S), set(T); fix = {}
        for i in m7.thru: fix[m7.lorb[i][0]] = int(i in S)
        for i in m7.inH: fix[m7.lorb[i][0]] = int(i in T)
        yield f'ord7_x{x}_cube{ci:04d}', M.opb(fix, [(star, s0), (plane, n0)],
                                              comment=f'PG(3,9), order 7, x={x}, (s,n)=({s0},{n0}), cube {ci}')

def type4_setup(q, x, S, Nn):
    """the same objects, in the same order, as q13_cubes4.py and type4_2s.py"""
    from pg3q import PG3q, orbits
    from pg3group import jordan4_exp, torus
    G = PG3q(q); F = G.F; g = jordan4_exp(F)
    P0 = G.pid[(0, 0, 0, 1)]; R = G.pid[(0, 0, 1, 0)]
    pl = {p: h for h, p in enumerate(G.planes)}; pi0 = pl[(1, 0, 0, 0)]; sigma = pl[(0, 1, 0, 0)]
    ell = next(l for l in G.lines_on_pt[P0] if R in G.lines[l])
    pm, lm = G.action(g); lorb, lrep = orbits(lm)
    Lpi0 = set(G.lines_in_plane[pi0])
    out_lines = [l for l in G.lines_on_pt[P0] if l not in Lpi0]
    orbs = sorted({lrep[l] for l in out_lines}); assert len(orbs) == q
    inB = [l for l in G.lines_in_plane[pi0] if P0 not in G.lines[l]]; orbB = sorted({lrep[l] for l in inB})
    rep_line = {o: next(l for l in out_lines if lrep[l] == o) for o in orbs}
    def mat_poly(b, c, d):
        co = {0: 1, 1: b, 2: c, 3: d}
        return [[co[i - j] if i >= j else 0 for j in range(4)] for i in range(4)]
    w = next(a for a in range(1, q) if F.order(a) == q - 1)
    perms = []
    for Mx in [torus(F, w), mat_poly(0, 1, 0), mat_poly(1, 0, 0), mat_poly(0, 0, 1)]:
        _, lM = G.action(Mx)
        perms.append([orbs.index(lrep[lM[rep_line[o]]]) for o in orbs])
    m = (S - q) // q; seen, reps = set(), []
    for T in itertools.combinations(range(q), m):
        T = frozenset(T)
        if T in seen: continue
        reps.append(sorted(T)); st = [T]; seen.add(T)
        while st:
            U = st.pop()
            for p in perms:
                V = frozenset(p[i] for i in U)
                if V not in seen: seen.add(V); st.append(V)
    # hand-proved input (Theorem u4 after complementation): chi(ell) = 0, the other q lines through P0 in pi0 are in L,
    # (s_P0, n_pi0) = (S, Nn); and, as ell is homogeneous, s_R = x - (S-x)/q, n_sigma = x - (Nn-x)/q (Prop. pot(b))
    base_fix = {ell: 0}
    for l in G.lines_on_pt[P0]:
        if l in Lpi0 and l != ell: base_fix[l] = 1
    card = [(G.lines_on_pt[P0], S), (G.lines_in_plane[pi0], Nn),
            (G.lines_on_pt[R], x - (S - x) // q), (G.lines_in_plane[sigma], x - (Nn - x) // q)]
    return dict(G=G, g=g, lrep=lrep, orbs=orbs, orbB=orbB, out_lines=out_lines, inB=inB, reps=reps,
                base_fix=base_fix, card=card, mB=(Nn - q) // q)

def fam_type4_1s(q, x, S, Nn):
    d = type4_setup(q, x, S, Nn); M = PBModel(d['G'], d['g'], x, q)
    for ci, TA in enumerate(d['reps']):
        fix = dict(d['base_fix'])
        for l in d['out_lines']: fix[l] = int(d['orbs'].index(d['lrep'][l]) in TA)
        yield f'type4_q{q}_x{x}_cube{ci:03d}', M.opb(fix, d['card'], comment=f'PG(3,{q}), type (4), x={x}, (s,n)=({S},{Nn}), TA={TA}')

def fam_type4_2s(q, x, S, Nn, cube, only=None):
    d = type4_setup(q, x, S, Nn); M = PBModel(d['G'], d['g'], x, q); TA = d['reps'][cube]
    for i, TB in enumerate(itertools.combinations(range(q), d['mB'])):
        if only is not None and list(TB) not in only: continue
        fix = dict(d['base_fix'])
        for l in d['out_lines']: fix[l] = int(d['orbs'].index(d['lrep'][l]) in TA)
        for l in d['inB']: fix[l] = int(d['orbB'].index(d['lrep'][l]) in TB)
        yield f'type4_q{q}_x{x}_cube{cube}_TB{i:05d}', M.opb(fix, d['card'], comment=f'PG(3,{q}), type (4), x={x}, TA={TA}, TB={list(TB)}')

def fam_q13_torus():
    from pg3q import PG3q
    from pg3group import jordan4_exp, torus
    G = PG3q(13); F = G.F; g = jordan4_exp(F)
    for d in (3, 4, 6, 12):
        lam = next(a for a in range(1, 13) if F.order(a) == d)
        for x in (52, 65):
            M = PBModel(G, [g, torus(F, lam)], x, 13)
            yield f'type4_q13_x{x}_torus{d}', M.opb(comment=f'PG(3,13), <exp(N), diag(1,l,l^2,l^3)>, l of order {d}, x={x}')

def survivors_x85():
    import ast
    out = []
    for l in open(os.path.join(here, '..', 'q17_x85_2s.log')):
        if l.startswith('sub '): out.append(ast.literal_eval(l.split('TB=')[1].split(']')[0] + ']'))
    return out

FAMILIES = {
    'q9_ord13': (4, lambda: fam_q9_whole('ord13', [(36, (26, 0)), (36, (0, 26)), (37, (91, 26)), (37, (26, 91))])),
    'q9_c2_x37': (1, lambda: fam_q9_whole('ord5 C2', [(37, None)])),
    'q9_biax_x36': (2, fam_biax_x36),
    'q9_ord7_x36': (9438, lambda: fam_ord7(36, 70, 56)),
    'q9_ord7_x37': (9438, lambda: fam_ord7(37, 56, 21)),
    'q13_x52': (13, lambda: fam_type4_1s(13, 52, 130, 104)),
    'q13_torus': (8, fam_q13_torus),
    'q17_x85_1s': (98, lambda: fam_type4_1s(17, 85, 204, 187)),
    'q17_x85_2s': (19448, lambda: fam_type4_2s(17, 85, 204, 187, 12)),
    'q17_x85_2s_solver': (136, lambda: fam_type4_2s(17, 85, 204, 187, 12, survivors_x85())),
}
def family(name):
    return FAMILIES[name][1]()

if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] == 'list':
        for k, (n, _) in FAMILIES.items(): print(f'{k:20s} {n}')
        sys.exit()
    _, cmd, fam, outdir = sys.argv[:4]
    a, z = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 10 ** 9)
    os.makedirs(outdir, exist_ok=True); k = 0
    for i, (name, text) in enumerate(family(fam)):
        if i < a: continue
        if i >= z: break
        open(os.path.join(outdir, name + '.opb'), 'w').write(text); k += 1
    print(f'wrote {k} instances of {fam} to {outdir}')
