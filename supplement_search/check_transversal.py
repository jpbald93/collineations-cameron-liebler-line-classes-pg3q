"""Transversal identity: for skew lines l1, l2, the number of class lines meeting both is x + q(chi(l1)+chi(l2))."""
import json, sys, itertools, random
from pg3 import PG3
for fn in sys.argv[1:]:
    d = json.load(open(fn)); G = PG3(d['q']); q = G.q; x = d['x']; Ls = set(d['lines'])
    comp = set(range(len(G.lines))) - Ls
    for L, xx, tag in ((Ls, x, ''), (comp, q * q + 1 - x, ' complement')):
        pts = [set(l) for l in G.lines]; bad = 0; tested = 0
        random.seed(1)
        pairs = [(a, b) for a, b in ((random.randrange(len(G.lines)), random.randrange(len(G.lines))) for _ in range(4000)) if not (pts[a] & pts[b])]
        for a, b in pairs[:600]:
            tr = sum(1 for l in L if pts[l] & pts[a] and pts[l] & pts[b])
            tested += 1; bad += tr != xx + q * ((a in L) + (b in L))
        print(f'{fn}{tag}: {tested} skew pairs, {bad} failures')
