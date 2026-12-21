"""PG(3,13): look for a CL class fixed by a unipotent element of type (4) (order 13) with x = 52 or 65, the values
allowed by the type-(4) theorem.  usage: python3 q13_unip4.py X SECONDS; a class found is saved to class_q13_x<X>.json"""
import sys, time, json
from pg3q import PG3q, strong_model
from elementsq import representatives
x, secs = int(sys.argv[1]), float(sys.argv[2])
t0 = time.time(); G = PG3q(13); reps = representatives(13)
name = next(n for n in reps if 'unip(4)' in n)
print(f'PG(3,13) built in {time.time()-t0:.0f}s; element {name}', flush=True)
t0 = time.time(); st, L, no = strong_model(G, reps[name], x, secs)
print(f'q=13 {name} x={x}: {st} ({no} orbits, {time.time()-t0:.0f}s)', flush=True)
if L:
    json.dump({'q': 13, 'x': x, 'lines': [list(G.lines[l]) for l in L], 'points': [list(p) for p in G.pts]},
              open(f'class_q13_x{x}.json', 'w'))
    print('saved', len(L), 'lines', flush=True)
