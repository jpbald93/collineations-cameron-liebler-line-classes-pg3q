import sys
from unip22_check import survivors
q = int(sys.argv[1]); bad = []
for x in range(0, q * q + 2):
    s = [t for t in survivors(q, x) if (x * (x - 1) // 2 + t[1] * (t[1] - x)) % (q + 1) == 0]
    if s and x not in (0, 1, q * q, q * q + 1): bad.append(x)
print(f'q={q}: with GM, x beyond {{0,1,q^2,q^2+1}}: {bad if bad else "none"}', flush=True)
