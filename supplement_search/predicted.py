"""For each (element type, x) that a theorem excludes, CP-SAT must not find an invariant class."""
import sys
from pg3 import PG3
from elements import representatives, invariant_class
q = int(sys.argv[1]); secs = float(sys.argv[2]); G = PG3(q); reps = representatives(q)
tests = {5: [('ord13 (', [10, 12, 14, 16], 'A: 13 does not divide x'), ('ord31 (', [10, 16], 'B'),
             ('ord3 C3', [10, 12, 13, 14, 16], 'C3'), ('ord2 fixed-point-free', [10, 12, 13, 14, 16], 'fpf involution'),
             ('ord5 elation', [10, 12, 13, 14, 16], 'E: elation')],
         3: [('ord13 (', [5], 'B'), ('ord2 fixed-point-free', [5], 'fpf'), ('ord3 elation', [5], 'E')]}[q]
for key, xs, why in tests:
    name = next(n for n in reps if n.startswith(key))
    for x in xs:
        st, L = invariant_class(G, reps[name], x, secs)
        print(f'{name} x={x} [{why}]: {st}' + ('   <-- CONTRADICTS THEOREM' if st == 'FEASIBLE' else ''), flush=True)
