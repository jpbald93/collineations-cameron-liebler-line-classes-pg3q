import sys
from pg3 import PG3
from elements import invariant_class
q = int(sys.argv[1]); G = PG3(q)
A = eval(sys.argv[2]); xs = [int(v) for v in sys.argv[3].split(',')]
for x in xs:
    st, L = invariant_class(G, A, x, float(sys.argv[4])); print(f'q={q} A={A} x={x}: {st}', flush=True)
