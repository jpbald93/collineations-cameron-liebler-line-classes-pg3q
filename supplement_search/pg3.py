"""PG(3,q) for prime q: points, planes, lines, incidences; find Cameron-Liebler classes with CP-SAT from Penttila's
flag equations  |star(P)| + |line(pi)| = x + (q+1)|pencil(P,pi)|  for every flag (P,pi)."""
import itertools, sys, json

def norm(v, q):
    for a in v:
        if a % q:
            inv = pow(a, q - 2, q); return tuple((b * inv) % q for b in v)
    return None

class PG3:
    def __init__(self, q):
        self.q = q
        self.pts = sorted({norm(v, q) for v in itertools.product(range(q), repeat=4) if any(v)})
        self.pid = {p: i for i, p in enumerate(self.pts)}
        self.planes = self.pts[:]                                  # dual coordinates
        dot = lambda a, b: sum(x * y for x, y in zip(a, b)) % q
        self.pts_on_plane = [[i for i, p in enumerate(self.pts) if dot(p, h) == 0] for h in self.planes]
        self.planes_on_pt = [[] for _ in self.pts]
        for j, L in enumerate(self.pts_on_plane):
            for i in L: self.planes_on_pt[i].append(j)
        lines = set()
        for a, b in itertools.combinations(range(len(self.pts)), 2):
            pa, pb = self.pts[a], self.pts[b]
            S = frozenset(self.pid[norm(tuple((s * x + t * y) % q for x, y in zip(pa, pb)), q)]
                          for s in range(q) for t in range(q) if (s, t) != (0, 0))
            lines.add(S)
        self.lines = sorted(tuple(sorted(L)) for L in lines)
        self.lines_on_pt = [[] for _ in self.pts]
        for l, L in enumerate(self.lines):
            for i in L: self.lines_on_pt[i].append(l)
        ps = [set(L) for L in self.pts_on_plane]
        self.lines_in_plane = [[l for l, L in enumerate(self.lines) if set(L) <= ps[j]] for j in range(len(self.planes))]
        self.planes_on_line = [[] for _ in self.lines]
        for j, Ls in enumerate(self.lines_in_plane):
            for l in Ls: self.planes_on_line[l].append(j)

def find_class(G, x, secs=60, seed=0, extra=None):
    from ortools.sat.python import cp_model
    q = G.q; m = cp_model.CpModel(); y = [m.NewBoolVar('') for _ in G.lines]
    for P in range(len(G.pts)):
        sP = sum(y[l] for l in G.lines_on_pt[P])
        for H in G.planes_on_pt[P]:
            pen = [l for l in G.lines_on_pt[P] if l in set(G.lines_in_plane[H])]
            m.Add(sP + sum(y[l] for l in G.lines_in_plane[H]) == x + (q + 1) * sum(y[l] for l in pen))
    m.Add(sum(y) == x * (q * q + q + 1))
    if extra: extra(m, y)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 1; sv.parameters.random_seed = seed
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [l for l in range(len(G.lines)) if sv.Value(y[l])]
    return sv.StatusName(st)

if __name__ == '__main__':
    q, x, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    G = PG3(q); print(len(G.pts), len(G.lines), len(G.planes), flush=True)
    r = find_class(G, x, secs)
    if isinstance(r, list):
        json.dump({'q': q, 'x': x, 'lines': r}, open(f'class_q{q}_x{x}.json', 'w')); print('found', len(r))
    else: print(r)
