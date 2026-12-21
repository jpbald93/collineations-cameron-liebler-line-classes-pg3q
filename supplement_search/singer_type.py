"""Theorem B (prime r with ord_r(q)=3): the fixed point P0 and fixed plane H0 of g satisfy
s0 = s_{P0} = 0 (mod r), n0 = n_{H0} = 0 (mod r), s0 + n0 = x (mod q+1), C(x,2) + n0(n0 - x) = 0 (mod q+1).
Also (s0, n0) = (q^2+q+1, *) or (*, q^2+q+1) means star(P0) or line(H0) lies in L (reduction to x-1, x-2)."""
import sys
def ordq(r, q):
    k = 1; v = q % r
    while v != 1: v = v * q % r; k += 1
    return k
def options(q, r, x):
    N = q * q + q + 1; out = []
    for n0 in range(0, N + 1, r):
        if (x * (x - 1) // 2 + n0 * (n0 - x)) % (q + 1): continue
        for s0 in range(0, N + 1, r):
            if (s0 + n0 - x) % (q + 1) == 0: out.append((s0, n0))
    return out
if __name__ == '__main__':
    q = int(sys.argv[1]); N = q * q + q + 1
    rs = [r for r in range(5, N + 1) if N % r == 0 and all(r % s for s in range(2, int(r ** .5) + 1)) and ordq(r, q) == 3]
    for r in rs:
        for x in [int(v) for v in sys.argv[2].split(',')]:
            print(f'q={q} r={r} x={x}: (s0,n0) in {options(q, r, x)}')
