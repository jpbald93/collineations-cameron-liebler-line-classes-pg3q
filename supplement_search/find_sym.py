import json, sys
from pg3 import PG3
from elements import representatives, invariant_class
q = int(sys.argv[1]); G = PG3(q); reps = representatives(q)
for x, key in [(int(a), b) for a, b in (s.split(':') for s in sys.argv[2:])]:
    name = next(n for n in reps if n.startswith(key))
    st, L = invariant_class(G, reps[name], x, 120)
    print(x, name, st, flush=True)
    if L: json.dump({'q': q, 'x': x, 'lines': L, 'sym': name}, open(f'class_q{q}_x{x}.json', 'w'))
