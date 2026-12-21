"""PG(3,9), element g of order 7 (fixes point P0 and plane H0): split the cases of Theorem B into cubes by which
<g>-orbits of lines through P0 (13 orbits of 7) and of lines in H0 (13 orbits of 7) are class lines, up to the
normaliser N = <1+M(omega), 1+Frobenius> (omega primitive in GF(729)), which permutes these orbits.
usage: [SIDE=both|P|H] [CUBES=i,j,...] python3 q9_ord7_cubes.py X S0 N0 SECONDS [first last]   -> one line per cube"""
import sys, time, itertools
from pg3q import PG3q, strong_model, orbits
from elementsq import Ext, blockdiag

G = PG3q(9); F = G.F
E = Ext(F, 3)
b = E.element_of_order(7)
I1 = [[1]]
A = blockdiag(I1, E.matrix(b))
one = [1, 0, 0]
def order_ok(w):
    return all(E.pw(w, 728 // p) != one for p in (2, 7, 13))
import random
random.seed(5)
while True:
    w = [random.randrange(9) for _ in range(3)]
    if any(w) and order_ok(w): break
N1 = blockdiag(I1, E.matrix(w))
# Frobenius z -> z^9 (GF(9)-linear on GF(729)): columns are images of basis t^i
cols = []
for i in range(3):
    e = [0, 0, 0]; e[i] = 1; cols.append(E.pw(e, 9))
Phi = [[cols[j][i] for j in range(3)] for i in range(3)]
N2 = blockdiag(I1, Phi)

pm, lm = G.action(A); lorb, lrep = orbits(lm)
P0 = next(P for P in range(len(G.pts)) if pm[P] == P)
hid = {tuple(sorted(L)): h for h, L in enumerate(G.pts_on_plane)}
H0 = next(h for h in range(len(G.planes)) if hid[tuple(sorted(pm[i] for i in G.pts_on_plane[h]))] == h)
thru = sorted({lrep[l] for l in G.lines_on_pt[P0]}); inH = sorted({lrep[l] for l in G.lines_in_plane[H0]})
assert len(thru) == 13 and len(inH) == 13
gens = []
for M in (N1, N2):
    _, lmM = G.action(M)
    # normalises <g>: image of each <g>-orbit is a <g>-orbit
    for o in lorb:
        img = {lrep[lmM[l]] for l in o}; assert len(img) == 1
    gens.append({i: lrep[lmM[lorb[i][0]]] for i in thru + inH})
def closure(gens):
    idt = {i: i for i in thru + inH}; grp = {tuple(sorted(idt.items()))}; frontier = [idt]
    while frontier:
        new = []
        for p in frontier:
            for g_ in gens:
                c = {i: g_[p[i]] for i in p}; key = tuple(sorted(c.items()))
                if key not in grp: grp.add(key); new.append(c)
        frontier = new
    return [dict(k) for k in grp]
GRP = closure(gens)

def cubes(s_orb, n_orb, side='both'):
    """canonical (set of P0-orbits, set of H0-orbits) up to GRP; side='P' or 'H' fixes only one side (other = None)"""
    seen = set(); out = []
    Ss = itertools.combinations(thru, s_orb) if side in ('both', 'P') else [None]
    for S in Ss:
        Ts = itertools.combinations(inH, n_orb) if side in ('both', 'H') else [None]
        for T in Ts:
            key = min((tuple(sorted(g_[i] for i in S)) if S else (), tuple(sorted(g_[i] for i in T)) if T else ()) for g_ in GRP)
            if key in seen: continue
            seen.add(key); out.append(key)
    return out

if __name__ == '__main__':
    x, s0, n0, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    side = __import__('os').environ.get('SIDE', 'both'); cs = cubes(s0 // 7, n0 // 7, side)
    print(f'group of order {len(GRP)} on the orbits; x={x} (s0,n0)=({s0},{n0}): {len(cs)} cubes', flush=True)
    a, z = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (0, len(cs))
    only = __import__('os').environ.get('CUBES', '')        # e.g. CUBES=3,17,40 for a second pass
    todo = [int(c) for c in only.split(',') if c] if only else range(a, min(z, len(cs)))
    for ci in todo:
        S, T = cs[ci]
        fix = {}
        if S:
            for i in thru: fix[('l', lorb[i][0])] = int(i in S)
        if T:
            for i in inH: fix[('l', lorb[i][0])] = int(i in T)
        if not S: fix[('s', P0)] = s0
        if not T: fix[('n', H0)] = n0
        if S and T and __import__('os').environ.get('EXTRA'):
            # chi is known on all lines through P0 and in H0: fix s_Q (Q in H0), n_pi (pi through P0) and n-hat
            HL = G.lines_in_plane[H0]; Hp = set(G.pts_on_plane[H0])
            B = {l for l in HL if lrep[l] in T}
            A_ = {next(Q for Q in G.lines[l] if Q in Hp) for l in G.lines_on_pt[P0] if lrep[l] in S}
            for Q in Hp:
                fix[('s', Q)] = 10 * sum(1 for l in G.lines_on_pt[Q] if l in B) - n0 + x
            for h in G.planes_on_pt[P0]:
                m_ = next(l for l in HL if l in G.lines_in_plane[h])
                fix[('n', h)] = 10 * sum(1 for Q in G.lines[m_] if Q in A_) - s0 + x
            fix[('nh', 0)] = n0 % 10
        t0 = time.time(); st, sol, no = strong_model(G, A, x, secs, fix=fix, flagcuts=bool(int(__import__('os').environ.get('FLAGCUTS', '0'))))
        print(f'cube {ci}: {st} {time.time() - t0:.1f}s', flush=True)
        if sol: print('!!! FEASIBLE', S, T, flush=True)
