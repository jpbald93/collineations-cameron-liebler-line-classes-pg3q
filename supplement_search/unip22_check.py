"""Necessary conditions for a class fixed by a unipotent J2+J2 element, q prime (see unip22.py):
f_u = x - chi0 (mod q) for each u on the fixed line l0; middle values force f_u = x - chi0 - q(q-1)/2;
for every u: G(alpha_u, f_u) + Delta [f_u = q] = -K with K = q sum alpha^2 + 2 sum alpha f + C0;
sum alpha = n^ - chi0, sum f = x + (q-1) chi0."""
import sys, itertools
from fractions import Fraction as Fr
def survivors(q, x, R=None):
    R = R or 5
    out = []
    for chi0 in (0, 1):
        r0 = (x - chi0) % q
        if r0: pats = [[r0] * (q + 1)]
        else: pats = [[q] * nq + [0] * (q + 1 - nq) for nq in range(q + 2)]
        for pat in pats:
            if sum(pat) != x + (q - 1) * chi0: continue
            fm = x - chi0 - q * (q - 1) // 2
            if any(0 < f < q and f != fm for f in pat): continue
            for nh in range(q + 1):
                L = 2 * chi0 - 2 * nh * q + q * q + q - 2 * x
                C0 = Fr(chi0 * chi0, q) + 2 * chi0 * q - Fr(2 * chi0 * x, q) - nh * q - q * x + Fr(x * x, q)
                Dl = 2 * x - q * q - q - 2 * chi0
                g = lambda al, f: (q * q + q) * al * al + L * al + Fr(f * f, q) + (Fr(2 * chi0, q) + q - Fr(2 * x, q)) * f
                types = sorted(set(pat))
                # candidate alpha values per type: all integers in range; group u's by (alpha, f)
                # value V = g(al,f) + Dl[f==q] must be common
                vals = {}
                for f in types:
                    for al in range(-R, R + 1):
                        V = g(al, f) + (Dl if f == q else 0)
                        vals.setdefault(V, {}).setdefault(f, []).append(al)
                cnt = {f: pat.count(f) for f in types}
                for V, d in vals.items():
                    if set(d) != set(types): continue
                    # choose for each f-type a multiset of alphas (at most 2 distinct) with given count
                    choices = []
                    for f in types:
                        als = d[f]; opts = []
                        for i, a1 in enumerate(als):
                            for a2 in als[i:]:
                                for j in range(cnt[f] + 1):
                                    if a1 == a2 and j != cnt[f]: continue
                                    opts.append([a1] * j + [a2] * (cnt[f] - j))
                        choices.append([(f, o) for o in opts])
                    for combo in itertools.product(*choices):
                        alphas = [a for f, o in combo for a in o]; fs = [f for f, o in combo for a in o]
                        if sum(alphas) != nh - chi0: continue
                        K = q * sum(a * a for a in alphas) + 2 * sum(a * f for a, f in zip(alphas, fs)) + C0
                        if V != -K: continue
                        out.append((chi0, nh, tuple(sorted(zip(fs, alphas)))))
    return out
if __name__ == '__main__':
    q = int(sys.argv[1])
    for x in [int(v) for v in sys.argv[2].split(',')]:
        s = survivors(q, x); print(f'q={q} x={x}: {len(s)} survivors {s[:3]}', flush=True)
