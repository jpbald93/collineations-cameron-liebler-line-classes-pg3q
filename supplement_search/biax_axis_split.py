"""Split a hard biaxial (n-hat, e) case of PG(3,9) by the solutions of the axis system (biax_axis_system.py), up to the
stabiliser of (A, B) in PGL(2,9) x PGL(2,9); each solution fixes s on the 20 axis points and n on the 20 fixed planes.
usage: [FLAGCUTS=1] python3 biax_axis_split.py X CONFIG NH E SECONDS [first last]"""
import sys, os, time, json
x, ci, nh, e, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
rng = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else None
sys.argv = ['q9_biax2.py']
exec(open('q9_biax2.py').read().split("if __name__ == '__main__':")[0])
from biax_axis_system import solve
cases = [((1, 1), 3, 6)] if x == 36 else [((1, 0), 4, 3), ((1, 0), 3, 4)]
cubes = [((c1, c2), Ar, Br) for (c1, c2), al, be in cases for Ar in subset_reps(P1, al) for Br in subset_reps(P2, be)]
(c1, c2), Ar, Br = cubes[ci]; Aset, Bset = set(Ar), set(Br)
def group(perms):
    idt = tuple(range(10)); grp = {idt}; fr = [idt]
    while fr:
        nw = []
        for p in fr:
            for g_ in perms:
                c = tuple(g_[p[i]] for i in range(10))
                if c not in grp: grp.add(c); nw.append(c)
        fr = nw
    return grp
G1, G2 = group(P1), group(P2)
S1 = [p for p in G1 if {p[i] for i in Aset} == Aset]; S2 = [p for p in G2 if {p[j] for j in Bset} == Bset]
sols, st = solve(x, c1, c2, Aset, Bset, nh, e)
# canonical form of a solution (kP, kQ) under S1 x S2: permuting points carries k-values along
seen, reps = set(), []
for kP, kQ in sols:
    key = min((tuple(kP[p.index(i)] for i in range(10)), tuple(kQ[r.index(j)] for j in range(10))) for p in S1 for r in S2)
    if key not in seen: seen.add(key); reps.append((kP, kQ))
print(f'x={x} config {ci} nh={nh} e={e}: {len(sols)} axis solutions, {len(reps)} up to |S1|*|S2|={len(S1)*len(S2)}', flush=True)
fc = bool(int(os.environ.get('FLAGCUTS', '1')))
As, Bs = {L1[i] for i in Aset}, {L2[j] for j in Bset}
base = {('l', l1): c1, ('l', l2): c2, ('nh', 0): nh}
for P in L1:
    for Q in L2: base[('l', transversal(P, Q))] = int(P in As) ^ int(Q in Bs)
pl_P = {P: next(h for h in G.planes_on_pt[P] if l2 in G.lines_in_plane[h]) for P in L1}
pl_Q = {Q: next(h for h in G.planes_on_pt[Q] if l1 in G.lines_in_plane[h]) for Q in L2}
chi = [[int(i in Aset) ^ int(j in Bset) for j in range(10)] for i in range(10)]
todo = range(len(reps)) if rng is None else range(rng[0], min(rng[1], len(reps)))
stats = {}
for si in todo:
    kP, kQ = reps[si]; fix = dict(base)
    for i, P in enumerate(L1):
        fix[('s', P)] = x - nh + 10 * kP[i]
        fix[('n', pl_P[P])] = nh + 10 * (sum(chi[i]) - kP[i])
    for j, Q in enumerate(L2):
        fix[('s', Q)] = x - nh + 10 * kQ[j]
        fix[('n', pl_Q[Q])] = nh + 10 * (sum(chi[i][j] for i in range(10)) - kQ[j])
    t0 = time.time(); st, sol, no = strong_model(G, A, x, secs, fix=fix, flagcuts=fc, moments=bool(int(os.environ.get('MOM', '0'))))
    stats[st] = stats.get(st, 0) + 1
    print(f'sol {si}: {st} {time.time() - t0:.1f}s', flush=True)
    if sol:
        print('!!! FEASIBLE', flush=True)
        json.dump({'q': 9, 'x': x, 'lines': [list(G.lines[l]) for l in sol]}, open(f'class_q9_x{x}_biax.json', 'w')); break
print('summary', stats, flush=True)
