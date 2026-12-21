import time, sys, json
from pg3q import PG3q, strong_model
from elementsq import representatives
q = 9; G = PG3q(q); reps = representatives(q)
def fixed_pt_plane(A):
    pm, _ = G.action(A); P0 = [P for P in range(len(G.pts)) if pm[P] == P]
    hid = {tuple(sorted(L)): h for h, L in enumerate(G.pts_on_plane)}
    H0 = [h for h in range(len(G.planes)) if hid[tuple(sorted(pm[i] for i in G.pts_on_plane[h]))] == h]
    return P0, H0
for spec in sys.argv[1:]:
    key, x, secs = spec.split(':')[:3]; x = int(x); cube = spec.split(':')[3] if spec.count(':') > 2 else None
    name = next(n for n in reps if n.startswith(key)); A = reps[name]; fix = None
    if cube:
        P0, H0 = fixed_pt_plane(A); s0, n0 = map(int, cube.split(',')); fix = {('s', P0[0]): s0, ('n', H0[0]): n0}
    t0 = time.time(); st, sol, no = strong_model(G, A, x, float(secs), fix=fix, workers=int(__import__('os').environ.get('WORKERS','1')), flagcuts=bool(int(__import__('os').environ.get('FLAGCUTS','0'))), moments=bool(int(__import__('os').environ.get('MOM','0'))))
    print(f'{name} x={x} cube={cube}: {st} ({no} line orbits, {time.time()-t0:.1f}s)', flush=True)
    if sol: json.dump({'q': 9, 'x': x, 'lines': sol, 'sym': name}, open(f'class_q9_x{x}_{key.replace(" ","")}.json', 'w'))
