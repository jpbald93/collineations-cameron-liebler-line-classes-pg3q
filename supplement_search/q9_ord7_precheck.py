"""Planar precheck for the PG(3,9) order-7 two-sided cubes.  In a cube, chi is known on every line through P0 and every
line of H0 (P0 not in H0).  With A = traces in H0 of the class lines through P0 and B = class lines of H0:
  s_Q = (q+1) deg_B(Q) - n0 + x  for Q in H0,   n_pi = (q+1)|A cap m| - s0 + x  for pi = <P0, m>,
and for each flag (Q, pi) with Q in m, p(Q,pi) = (s_Q + n_pi - x)/(q+1) counts QP0, m and 8 further lines.  A cube is
infeasible if some s_Q or n_pi is out of range, a count of the 8 further lines is out of [0,8], or a flag inequality
(notes, Remark rem:flagineq) fails.  Prints the surviving cube indices.
usage: python3 q9_ord7_precheck.py X S0 N0 [first last]"""
import sys
from q9_ord7_cubes import G, P0, H0, lrep, cubes, thru, inH
x, s0, n0 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); q = 9; N = q * q + q + 1
cs = cubes(s0 // 7, n0 // 7, 'both')
a, z = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, len(cs))
HP = list(G.pts_on_plane[H0]); HL = list(G.lines_in_plane[H0])
trace = {l: next(Q for Q in G.lines[l] if Q in set(HP)) for l in G.lines_on_pt[P0]}
Hset = set(HP)
lines_through = {Q: [l for l in HL if Q in G.lines[l]] for Q in HP}
reasons = {}
surv = []
for ci in range(a, min(z, len(cs))):
    S, T = cs[ci]; S, T = set(S), set(T)
    A = {trace[l] for l in G.lines_on_pt[P0] if lrep[l] in S}
    B = {l for l in HL if lrep[l] in T}
    deg = {Q: sum(1 for l in lines_through[Q] if l in B) for Q in HP}
    sQ = {Q: (q + 1) * deg[Q] - n0 + x for Q in HP}
    am = {m: sum(1 for Q in G.lines[m] if Q in A) for m in HL}
    nm = {m: (q + 1) * am[m] - s0 + x for m in HL}
    bad = None
    if any(not 0 <= v <= N for v in sQ.values()): bad = 'range s'
    elif any(not 0 <= v <= N for v in nm.values()): bad = 'range n'
    else:
        for m in HL:
            for Q in G.lines[m]:
                p = (sQ[Q] + nm[m] - x) // (q + 1)
                rest = p - (Q in A) - (m in B)
                if not 0 <= rest <= q - 1: bad = 'count'; break
                if p <= q and (sQ[Q] - x) ** 2 + (nm[m] - x) ** 2 > q * q * x: bad = 'ineq0'; break
                if p >= 1 and (sQ[Q] - x - q) ** 2 + (nm[m] - x - q) ** 2 > q * q * (q * q + 1 - x): bad = 'ineq1'; break
            if bad: break
    if bad: reasons[bad] = reasons.get(bad, 0) + 1
    else: surv.append(ci)
print(f'x={x} ({s0},{n0}): cubes {a}-{min(z, len(cs)) - 1}: {len(surv)} survive; pruned {reasons}', flush=True)
print('SURVIVORS', ','.join(map(str, surv)), flush=True)
