"""PG(3,9): classes with x = 36 or 37 fixed by the biaxial involution g = diag(-1,-1,1,1), axes l1 = <e1,e2>,
l2 = <e3,e4>.  Every transversal PQ (P in l1, Q in l2) is fixed, and chi(PQ) = [P in A] xor [Q in B] for sets
A in l1, B in l2 with |A| = alpha, |B| = beta (proof of Theorem biax(b)), where
  (q+1-2alpha)(q+1-2beta) = (q+1)^2 - 2x - 2q(chi(l1) + chi(l2)).
For q = 9 this forces: x = 36: chi(l1) = chi(l2) = 1 and {alpha, beta} = {3, 6} up to complementing both sets;
x = 37: exactly one axis in L and (alpha, beta) in {(4,3), (3,4)} up to complementing both.
Up to the normaliser (GL(2,9) on each axis, and the swap of the axes) A and B are taken from orbit representatives of
subsets of PG(1,9) under PGL(2,9); each cube fixes all 100 transversals and both axes.
usage: [FLAGCUTS=1] python3 q9_biax2.py X SECONDS"""
import sys, os, time, itertools, json
from pg3q import PG3q, strong_model
from elementsq import representatives, blockdiag

G = PG3q(9); F = G.F; A = representatives(9)['ord2 biaxial']
def line_of(vecs): return G.lineid[tuple(sorted({G.pid[G.norm(v)] for v in vecs}))]
l1 = line_of([(a, b, 0, 0) for a in range(9) for b in range(9) if (a, b) != (0, 0)])
l2 = line_of([(0, 0, a, b) for a in range(9) for b in range(9) if (a, b) != (0, 0)])
L1, L2 = list(G.lines[l1]), list(G.lines[l2])
w = next(a for a in range(1, 9) if F.order(a) == 8); I2 = [[1, 0], [0, 1]]
gl2 = [[[w, 0], [0, 1]], [[1, 1], [0, 1]], [[0, 1], [1, 0]]]
def perms_on(Lpts, side):
    out = []
    for M in gl2:
        B = blockdiag(M, I2) if side == 1 else blockdiag(I2, M)
        pm, _ = G.action(B); idx = {P: i for i, P in enumerate(Lpts)}
        out.append([idx[pm[P]] for P in Lpts])
    return out
def subset_reps(perms, k):
    seen, reps = set(), []
    for S in itertools.combinations(range(10), k):
        S = frozenset(S)
        if S in seen: continue
        reps.append(sorted(S)); stack = [S]; seen.add(S)
        while stack:
            T = stack.pop()
            for p in perms:
                U = frozenset(p[i] for i in T)
                if U not in seen: seen.add(U); stack.append(U)
    return reps
P1, P2 = perms_on(L1, 1), perms_on(L2, 2)
def transversal(P, Q): return next(l for l in G.lines_on_pt[P] if Q in G.lines[l])

def axis_stab(Lpts, side, S, fixpt=None):
    """2x2 matrices (mod scalars) acting on the axis that preserve the index set S (and fix point index fixpt)"""
    idx = {P: i for i, P in enumerate(Lpts)}; out = []
    for a, b, c, d in itertools.product(range(9), repeat=4):
        if F.add[F.mul[a][d]][F.neg[F.mul[b][c]]] == 0: continue
        M = [[a, b], [c, d]]
        # normalise mod scalars: first nonzero entry 1
        first = next(v for v in (a, b, c, d) if v)
        if first != 1: continue
        img = []
        for P in Lpts:
            v = G.pts[P]; u = v[0:2] if side == 1 else v[2:4]
            w_ = [F.add[F.mul[M[r][0]][u[0]]][F.mul[M[r][1]][u[1]]] for r in range(2)]
            full = (w_[0], w_[1], 0, 0) if side == 1 else (0, 0, w_[0], w_[1])
            img.append(idx[G.pid[G.norm(full)]])
        if {img[i] for i in S} == set(S) and (fixpt is None or img[fixpt] == fixpt): out.append(M)
    return out
def symmetry_perms(Ar, Br, fix_first):
    """line permutations of blockdiag(lambda*M1, M2): M1 preserves A (and fixes L1[0] if fix_first), M2 preserves B,
    lambda in GF(9)* (the torus); all commute with g and preserve the cube's fixings"""
    S1 = axis_stab(L1, 1, Ar, 0 if fix_first else None); S2 = axis_stab(L2, 2, Br)
    trip = [(M1, M2, lam) for M1 in S1 for M2 in S2 for lam in range(1, 9)]
    cap = int(os.environ.get('SYMCAP', '0'))
    if cap and len(trip) > 2 * cap:      # any subset of the group gives sound lex-leader constraints
        import random; random.Random(1).shuffle(trip); trip = trip[:2 * cap]
    perms, seen = [], set()
    for M1, M2, lam in trip:
        M1l = [[F.mul[lam][v] for v in row] for row in M1]
        _, lm = G.action(blockdiag(M1l, M2)); key = tuple(lm)
        if key not in seen: seen.add(key); perms.append(lm)
    return perms, len(S1), len(S2)
if __name__ == '__main__':
    x, secs = int(sys.argv[1]), float(sys.argv[2])
    cases = [((1, 1), 3, 6)] if x == 36 else [((1, 0), 4, 3), ((1, 0), 3, 4)]
    cubes = []
    for (c1, c2), al, be in cases:
        for Ar in subset_reps(P1, al):
            for Br in subset_reps(P2, be):
                cubes.append(((c1, c2), Ar, Br))
    print(f'x={x}: {len(cubes)} cubes', flush=True)
    fc = bool(int(os.environ.get('FLAGCUTS', '0')))
    only = [int(t) for t in os.environ.get('CUBES', '').split(',') if t]
    for ci, ((c1, c2), Ar, Br) in enumerate(cubes):
        if only and ci not in only: continue
        As, Bs = {L1[i] for i in Ar}, {L2[i] for i in Br}
        fix = {('l', l1): c1, ('l', l2): c2}
        for P in L1:
            for Q in L2:
                fix[('l', transversal(P, Q))] = int(P in As) ^ int(Q in Bs)
        subs = [(None, None)]
        if os.environ.get('SUB'):            # split by n-hat and the parity offset e: k_P = [P in A] + e, k_Q = [Q in B] + nh - e (mod 2)
            subs = [(nh, e) for nh in range(10) for e in (0, 1)]
            if ':' in os.environ['SUB']:     # e.g. SUB=1:1,3:0 runs only these (nh, e)
                subs = [tuple(int(v) for v in t.split(':')) for t in os.environ['SUB'].split(',')]
        sts = []; T0 = time.time()
        symp = None
        if os.environ.get('SYMB'):
            symp, n1, n2 = symmetry_perms(Ar, Br, bool(os.environ.get('SPLITS')))
            print(f'   symmetry breaking: |stab A| = {n1}, |stab B| = {n2} (mod scalars), {len(symp)} line permutations', flush=True)
        for nh, e in subs:
            fx = dict(fix)
            if nh is not None:
                fx[('nh', 0)] = nh
                for P in L1: fx[('kpar', P)] = (int(P in As) + e) % 2
                for Q in L2: fx[('kpar', Q)] = (int(Q in Bs) + nh - e) % 2
            svals = [None]
            if os.environ.get('SPLITS') and nh is not None:   # also split on s at the first point of l1
                P1 = L1[0]; par = (int(P1 in As) + e) % 2
                svals = [x - nh + 10 * k for k in range(-10, 12) if k % 2 == par and 0 <= x - nh + 10 * k <= 91]
                if os.environ.get('SVALS'): svals = [v for v in svals if v in {int(t) for t in os.environ['SVALS'].split(',')}]
            for sv in svals:
                fy = dict(fx)
                if sv is not None: fy[('s', L1[0])] = sv
                t0 = time.time(); st, sol, no = strong_model(G, A, x, secs, fix=fy, flagcuts=fc, moments=bool(int(os.environ.get('MOM', '0'))), symperms=symp,
                                                    params=dict({'random_seed': int(os.environ.get('SEED', '0'))}, **({'symmetry_level': int(os.environ['SYM'])} if os.environ.get('SYM') else {}))); sts.append(st)
                if nh is not None: print(f'   sub nh={nh} e={e}' + (f' s={sv}' if sv is not None else '') + f': {st} {time.time() - t0:.1f}s', flush=True)
                if sol: break
            if sol: break
        st = 'INFEASIBLE' if all(v == 'INFEASIBLE' for v in sts) else ('FEASIBLE' if sol else 'UNKNOWN')
        print(f'cube {ci} (chi={c1}{c2}, A={Ar}, B={Br}): {st} {time.time() - T0:.1f}s ({no} orbits)', flush=True)
        if sol:
            print('!!! FEASIBLE', ci, flush=True)
            json.dump({'q': 9, 'x': x, 'lines': [list(G.lines[l]) for l in sol]}, open(f'class_q9_x{x}_biax.json', 'w'))
