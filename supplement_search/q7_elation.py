import sys
from pg3 import PG3
from elements import invariant_class
G = PG3(7); A = [[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
for x in [int(v) for v in sys.argv[1].split(',')]:
    st, L = invariant_class(G, A, x, float(sys.argv[2]))
    print(f'q=7 elation x={x}: {st}' + ('   <-- CONTRADICTS THEOREM' if st == 'FEASIBLE' else ''), flush=True)
