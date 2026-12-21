import sys
from unip22_check import survivors
from unip22_pencil import pencil_ok
q = int(sys.argv[1]); bad = []
for x in range(0, q * q + 2):
    s = [t for t in survivors(q, x) if pencil_ok(q, x, t[0], t[1], t[2])]
    if s and x not in (0, 1, q * q, q * q + 1): bad.append(x)
print(f'q={q}: with pencil identities (no GM), x beyond {{0,1,q^2,q^2+1}}: {bad if bad else "none"}', flush=True)
