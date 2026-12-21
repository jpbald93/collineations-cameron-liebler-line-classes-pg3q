"""Exact MIP (HiGHS) of the strong orbit model, for hard q=9 cases."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pg3q import PG3q, strong_model
from elementsq import representatives
from mip3d import to_mip
from ortools.sat import cp_model_pb2
G = PG3q(9); reps = representatives(9)
def fixed_pt_plane(A):
    pm, _ = G.action(A); P0 = [P for P in range(len(G.pts)) if pm[P] == P]
    hid = {tuple(sorted(L)): h for h, L in enumerate(G.pts_on_plane)}
    H0 = [h for h in range(len(G.planes)) if hid[tuple(sorted(pm[i] for i in G.pts_on_plane[h]))] == h]
    return P0, H0
for spec in sys.argv[1:]:
    key, x, secs, cube = spec.split(':'); x = int(x); name = next(n for n in reps if n.startswith(key)); A = reps[name]
    P0, H0 = fixed_pt_plane(A); s0, n0 = map(int, cube.split(','))
    m, y, lorb = strong_model(G, A, x, 0, fix={('s', P0[0]): s0, ('n', H0[0]): n0}, build_only=True)
    pf = f'/tmp/q9mip_{os.getpid()}.pb'; m.ExportToFile(pf); pr = cp_model_pb2.CpModelProto(); pr.ParseFromString(open(pf, 'rb').read())
    t0 = time.time(); h, ncol = to_mip(pr, float(secs)); h.run()
    st = h.modelStatusToString(h.getModelStatus()); info = h.getInfo()
    print(f'{name} x={x} cube={cube}: MIP {st}, cols {ncol}, rows {h.getNumRow()}, nodes {info.mip_node_count}, {time.time()-t0:.1f}s', flush=True)
