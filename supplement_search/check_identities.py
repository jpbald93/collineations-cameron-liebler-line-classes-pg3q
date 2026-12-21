"""Check the projective identities exactly on a Cameron-Liebler class (json from pg3.py) and on the trivial classes."""
import sys, json
from pg3 import PG3

def check(G, L, x, tag):
    q = G.q; Ls = set(L); chi = [1 if l in Ls else 0 for l in range(len(G.lines))]
    s = [sum(chi[l] for l in G.lines_on_pt[P]) for P in range(len(G.pts))]
    n = [sum(chi[l] for l in G.lines_in_plane[H]) for H in range(len(G.planes))]
    ok = {}
    ok['size'] = len(L) == x * (q * q + q + 1)
    ok['residue s+n=x mod q+1 (all pairs)'] = len({(s[P] + n[H] - x) % (q + 1) for P in range(len(s)) for H in range(len(n))}) == 1 and (s[0] + n[0] - x) % (q + 1) == 0
    lip = [set(G.lines_in_plane[H]) for H in range(len(n))]
    ok['flag decomposition'] = all(sum(chi[l] for l in G.lines_on_pt[P] if l in lip[H]) * (q + 1) == s[P] + n[H] - x
                                   for P in range(len(s)) for H in G.planes_on_pt[P])
    ok['line sum of s'] = all(sum(s[P] for P in G.lines[l]) == (q + 1) * (x + q * chi[l]) for l in range(len(chi)))
    ok['pencil sum of n'] = all(sum(n[H] for H in G.planes_on_line[l]) == (q + 1) * (x + q * chi[l]) for l in range(len(chi)))
    R = lambda c: (q + 1) ** 3 * (x + q * c) - (q + 1) * x * (q * q + q + 1 - x)
    ok['pencil identity (P)'] = all(sum(n[H] ** 2 for H in G.planes_on_line[l]) + sum((s[P] - x) ** 2 for P in G.lines[l]) == R(chi[l])
                                    for l in range(len(chi)))
    nh = n[0] % (q + 1); a, b = x - nh, nh
    k = [(s[P] - x + nh) // (q + 1) for P in range(len(s))]; t = [(n[H] - nh) // (q + 1) for H in range(len(n))]
    ok['potentials integral'] = all((s[P] - x + nh) % (q + 1) == 0 for P in range(len(s))) and all((n[H] - nh) % (q + 1) == 0 for H in range(len(n)))
    ok['L1: sum_l k = n^ + q chi'] = all(sum(k[P] for P in G.lines[l]) == b + q * chi[l] for l in range(len(chi)))
    ok['L2: sum_l t = x - n^ + q chi'] = all(sum(t[H] for H in G.planes_on_line[l]) == a + q * chi[l] for l in range(len(chi)))
    ok['(*) potentials'] = all((q + 1) * (sum(t[H] ** 2 for H in G.planes_on_line[l]) + sum(k[P] ** 2 for P in G.lines[l]))
                               == a * (a + q) + b * (b + q) + q * (q + 1) ** 2 * chi[l] for l in range(len(chi)))
    ok['plane sum of k'] = all(sum(k[P] for P in G.pts_on_plane[H]) == (q + 1) * b + q * t[H] for H in range(len(n)))
    ok['point sum of t'] = all(sum(t[H] for H in G.planes_on_pt[P]) == (q + 1) * a + q * k[P] for P in range(len(s)))
    ok['plane second moment'] = all(sum((k[P] + t[H]) ** 2 for P in G.pts_on_plane[H]) == n[H] * (n[H] + q) for H in range(len(n)))
    ok['global sum s(s-1)'] = sum(v * (v - 1) for v in s) == len(L) * ((q + 1) * x + q * q - 1)
    ok['GM planes'] = all((x * (x - 1) // 2 + v * (v - x)) % (q + 1) == 0 for v in n)
    ok['GM points'] = all((x * (x - 1) // 2 + v * (v - x)) % (q + 1) == 0 for v in s)
    bad = [kk for kk, vv in ok.items() if not vv]
    print(f'{tag}: x={x}, n^={nh}, star counts {sorted(set(s))}, plane counts {sorted(set(n))}; {len(ok) - len(bad)}/{len(ok)} identities hold' + (f'; FAIL {bad}' if bad else ''))
    return not bad

if __name__ == '__main__':
    allok = True
    for fn in sys.argv[1:]:
        d = json.load(open(fn)); G = PG3(d['q']); q = G.q
        allok &= check(G, d['lines'], d['x'], fn)
        comp = [l for l in range(len(G.lines)) if l not in set(d['lines'])]
        allok &= check(G, comp, q * q + 1 - d['x'], fn + ' complement')
        allok &= check(G, G.lines_on_pt[0], 1, f'star, q={q}')
        allok &= check(G, G.lines_in_plane[0], 1, f'line(pi), q={q}')
        P = next(P for P in range(len(G.pts)) if P not in set(G.pts_on_plane[0]))
        allok &= check(G, sorted(set(G.lines_on_pt[P]) | set(G.lines_in_plane[0])), 2, f'star+line, q={q}')
        allok &= check(G, [], 0, f'empty, q={q}')
    print('ALL OK' if allok else 'SOME FAILURE')
