"""Stronger planar precheck for the PG(3,9) order-7 two-sided cubes (after q9_ord7_precheck.py).  In a cube, n_pi for
the planes through P0 and s_Q for the points of H0 are known, hence n-hat, k_P0, k_Q (Q in H0), t_pi (pi through P0)
and t_H0.  Then for each line P0Q the pencil identity determines V_Q = sum of k^2 over the 8 points of P0Q outside
{P0,Q}, whose sum sigma_Q is known from Proposition pot(b); dually for each line m of H0 it determines W_m = sum of t^2
over the 8 planes through m other than H0 and <P0,m>, with known sum tau_m.  Necessary: V_Q, W_m integers,
V_Q >= sigma_Q^2/8, V_Q = sigma_Q (mod 2), V_Q <= the largest value allowed by the range of k, and the same for W_m.
v3 (q9_ord7_precheck3.py): the range of k on P0Q is sharpened by the flags (R, <P0,m>), m through Q, where
k_R + t = p(R,<P0,m>) lies in [chi(P0Q), q + chi(P0Q)], and dually the range of t on the planes through m by the flags
(Q', sigma), Q' on m; and instead of Cauchy--Schwarz, parity and the maximum, (sigma_Q, V_Q) must be the sum and the sum
of squares of 8 integers in that range (exact enumeration).
usage: python3 q9_ord7_precheck3.py X S0 N0 SURVIVORFILE"""
from itertools import combinations_with_replacement
_reach = {}
_msets = {}
def msets(vals, sm, sq):
    key = (tuple(sorted(vals)), sm, sq)
    if key not in _msets:
        _msets[key] = [c for c in combinations_with_replacement(sorted(vals), 8) if sum(c) == sm and sum(v * v for v in c) == sq]
    return _msets[key]
COUPLE = int(__import__('os').environ.get('COUPLE', '0'))
_pair = {}
def pair_ok(FK, FT):
    """some K in FK, T in FT admit a bijection with all k + t in [0, q+1] (antitone pairing is optimal)"""
    key = (FK, FT)
    if key not in _pair:
        _pair[key] = any(all(0 <= k + t <= q + 1 for k, t in zip(K, T[::-1])) for K in FK for T in FT)
    return _pair[key]
def reach(vals):
    vals = tuple(sorted(vals))
    if vals not in _reach:
        _reach[vals] = {(sum(c), sum(v * v for v in c)) for c in combinations_with_replacement(vals, 8)}
    return _reach[vals]
FLAGINEQ = False   # also requiring the flag inequality at these flags prunes nothing more (x=37, v0.8)
def flag_ok(k, t, a, b):
    """Proposition (flag inequality) for a flag with potentials k, t (q = 9)"""
    p = k + t
    if p <= q and ((q + 1) * k - b) ** 2 + ((q + 1) * t - a) ** 2 > q * q * (a + b): return False
    if p >= 1 and ((q + 1) * k - b - q) ** 2 + ((q + 1) * t - a - q) ** 2 > q * q * (q * q + 1 - a - b): return False
    return True
import sys
from q9_ord7_cubes import G, P0, H0, lrep, cubes
x, s0, n0 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); q = 9; N = q * q + q + 1
surv = [int(v) for v in open(sys.argv[4]).read().split(',') if v.strip()]
cs = cubes(s0 // 7, n0 // 7, 'both')
HP = list(G.pts_on_plane[H0]); Hset = set(HP); HL = list(G.lines_in_plane[H0])
trace = {l: next(Q for Q in G.lines[l] if Q in Hset) for l in G.lines_on_pt[P0]}
line_P0 = {trace[l]: l for l in G.lines_on_pt[P0]}
lines_through = {Q: [l for l in HL if Q in G.lines[l]] for Q in HP}
plane_of = {}
for h in G.planes_on_pt[P0]:
    m = next(l for l in HL if l in G.lines_in_plane[h]); plane_of[m] = h
def maxsq(n, total, lo, hi):
    """max sum of squares of n integers in [lo,hi] with the given sum (extremes), or None if impossible"""
    if not n * lo <= total <= n * hi: return None
    best = None
    for j in range(n + 1):          # j entries at hi, n-j-1 at lo, one in the middle
        rest = total - j * hi - (n - j - 1) * lo if j < n else total - n * hi
        if j == n:
            if rest == 0: v = n * hi * hi; best = v if best is None else max(best, v)
            continue
        if lo <= rest <= hi:
            v = j * hi * hi + (n - j - 1) * lo * lo + rest * rest; best = v if best is None else max(best, v)
    return best
out, reasons = [], {}
for ci in surv:
    S, T = cs[ci]; S, T = set(S), set(T)
    A = {trace[l] for l in G.lines_on_pt[P0] if lrep[l] in S}
    B = {l for l in HL if lrep[l] in T}
    sQ = {Q: (q + 1) * sum(1 for l in lines_through[Q] if l in B) - n0 + x for Q in HP}
    nm = {m: (q + 1) * sum(1 for Q in G.lines[m] if Q in A) - s0 + x for m in HL}
    nhs = {v % (q + 1) for v in nm.values()} | {n0 % (q + 1)}
    bad = None
    if len(nhs) != 1: bad = 'nhat'
    else:
        nh = nhs.pop(); a, b = x - nh, nh
        R = lambda c: a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * c
        k0 = (s0 - x + nh) // (q + 1); tH = (n0 - nh) // (q + 1)
        kQ = {Q: (sQ[Q] - x + nh) // (q + 1) for Q in HP}; tm = {m: (nm[m] - nh) // (q + 1) for m in HL}
        klo, khi = -((x - nh) // (q + 1)) - 1, (N - x + nh) // (q + 1) + 1
        tlo, thi = -1, (N - nh) // (q + 1) + 1
        FKs, FTs = {}, {}
        for Q in HP:
            c = int(Q in A); sig = b + q * c - k0 - kQ[Q]
            known = sum(tm[m] ** 2 for m in lines_through[Q]) + k0 ** 2 + kQ[Q] ** 2
            if R(c) % (q + 1): bad = 'V int'; break
            V = R(c) // (q + 1) - known
            ts = [tm[m] for m in lines_through[Q]]
            vals = [k for k in range(klo, khi + 1) if all(c <= k + t <= q + c and (not FLAGINEQ or flag_ok(k, t, a, b)) for t in ts)]
            if (sig, V) not in reach(vals): bad = 'V'; break
            if COUPLE: FKs[Q] = tuple(msets(vals, sig, V))
        Vs = {}
        if not bad:
            for Q in HP:
                c = int(Q in A); Vs[Q] = (R(c) // (q + 1) - sum(tm[m] ** 2 for m in lines_through[Q]) - k0 ** 2 - kQ[Q] ** 2,
                                          b + q * c - k0 - kQ[Q])
            # plane second moment (Prop. pot(d)) for the planes through P0, exactly
            for m in HL:
                t = tm[m]; npi = nm[m]
                lhs = (k0 + t) ** 2 + sum((kQ[Q] + t) ** 2 + Vs[Q][0] + 2 * t * Vs[Q][1] + 8 * t * t for Q in G.lines[m])
                if lhs != npi * (npi + q): bad = 'moment P0'; break
        if not bad:
            for m in HL:
                c = int(m in B); tau = a + q * c - tH - tm[m]
                known = tH ** 2 + tm[m] ** 2 + sum(kQ[Q] ** 2 for Q in G.lines[m])
                if R(c) % (q + 1): bad = 'W int'; break
                W = R(c) // (q + 1) - known
                ks = [kQ[Q] for Q in G.lines[m]]
                vals = [t for t in range(tlo, thi + 1) if all(c <= k + t <= q + c and (not FLAGINEQ or flag_ok(k, t, a, b)) for k in ks)]
                if (tau, W) not in reach(vals): bad = 'W'; break
                if COUPLE: FTs[m] = tuple(msets(vals, tau, W))
        if not bad and COUPLE:
            for Q in HP:
                for m in HL:
                    if Q not in G.lines[m] and not pair_ok(FKs[Q], FTs[m]): bad = 'couple'; break
                if bad: break
    if bad: reasons[bad] = reasons.get(bad, 0) + 1
    else: out.append(ci)
print(f'x={x}: {len(surv)} survivors of the first precheck, {len(out)} survive this one; pruned {reasons}', flush=True)
print('SURVIVORS3', ','.join(map(str, out)), flush=True)
