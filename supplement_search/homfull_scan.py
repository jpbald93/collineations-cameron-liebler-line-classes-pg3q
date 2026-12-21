import sys
from homology_full_check import feasible
q = int(sys.argv[1]); bad = []
for x in range(0, q * q + 2):
    f = feasible(q, x, secs=5)
    if f and x not in (0, 1, 2, q * q - 1, q * q, q * q + 1): bad.append((x, f[:3]))
print(f'q={q}: non-trivial x admitting the full homology group: {bad if bad else "none"}', flush=True)
