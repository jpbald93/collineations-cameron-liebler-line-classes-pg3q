"""For prime q: the parameters x (3 <= x <= q^2-2) and pairs (s_P, n_pi) allowed by the homogeneous-line lemma with
the pencil count u = (s_P + n_pi - x)/(q+1) an integer in [0, q+1]."""
import sys
def allowed(q, x):
    N = q * q + q + 1; out = []
    for c in (0, 1):
        for s in range(N + 1):
            for n in range(N + 1):
                lhs = (s - x - q * c) ** 2 + (n - x - q * c) ** 2
                rhs = q * q * x if c == 0 else q * q * (q * q + 1 - x)
                if lhs != rhs or (s + n - x) % (q + 1): continue
                u = (s + n - x) // (q + 1)
                if c <= u <= q + c: out.append((c, s, n, u))   # l itself is one of the q+1 lines through P in pi
    return out
if __name__ == '__main__':
    for q in map(int, sys.argv[1:]):
        xs = [x for x in range(3, q * q - 1) if allowed(q, x)]
        print(f'q={q}: {len(xs)} of {q*q-4} non-trivial x allowed: {xs}', flush=True)
        gm = lambda x, v: (x * (x - 1) // 2 + v * (v - x)) % (q + 1) == 0     # Gavrilyuk-Metsch, for n_pi and dually s_P
        xs2 = [x for x in xs if any(gm(x, s) and gm(x, n) for c, s, n, u in allowed(q, x))]
        print(f'      with the Gavrilyuk-Metsch equality at P and pi: {xs2}', flush=True)
        if q == 7:
            for x in (18, 21, 24, 25): print('   x =', x, allowed(q, x))
