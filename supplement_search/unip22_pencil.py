"""Add the pencil identities on the fixed lines (through u in Pi_u, and l0 itself) to the (2,2) survivors."""
import sys
from unip22_check import survivors
def pencil_ok(q, x, chi0, nh, pairs):
    a, b = x - nh, nh
    R = lambda c: a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * c
    ks, ts = [], []
    for f, al in pairs:
        num = x - f - chi0
        if num % q: return False
        be = num // q - al
        kU = nh - q * al; tP = a - q * be; ks.append(kU); ts.append(tP)
        c = 1 if f == q else 0
        if f not in (0, q): return False          # middle values do not occur (Prop. u22)
        kap, tau = al + c, be + c
        if (q + 1) * (tP ** 2 + q * tau ** 2 + kU ** 2 + q * kap ** 2) != R(c): return False
    return (q + 1) * (sum(t * t for t in ts) + sum(k * k for k in ks)) == R(chi0)
if __name__ == '__main__':
    q = int(sys.argv[1])
    for x in [int(v) for v in sys.argv[2].split(',')]:
        s = [t for t in survivors(q, x) if (x * (x - 1) // 2 + t[1] * (t[1] - x)) % (q + 1) == 0]
        s2 = [t for t in s if pencil_ok(q, x, t[0], t[1], t[2])]
        print(f'q={q} x={x}: {len(s)} survivors with GM, {len(s2)} also satisfy the pencil identities', flush=True)
