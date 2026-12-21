import sys
from unip22_check import survivors
q = int(sys.argv[1]); bad = []
for x in range(0, q * q + 2):
    s = survivors(q, x)
    if s and x not in (0, 1, q * q, q * q + 1): bad.append(x)
print(f'q={q}: x with survivors beyond {{0,1,q^2,q^2+1}}: {bad if bad else "none"}', flush=True)
