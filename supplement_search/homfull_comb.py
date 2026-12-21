"""Independent check of the combinatorial proof of the full-homology theorem (notes, Theorem homfull).
In the plane H = PG(2,q), with E a point set, H1 a line set and integers c0, mu, mu':
  (i)   chi_Q = eps_Q + #{m in H1 : Q in m} - mu   in {0,1} for every point Q,
  (ii)  c_m   = eta_m + |E cap m| - mu'          in {0,1} for every line m,
  (iii) z     = eps_Q + eta_m - c0               in {0,1} for every flag (Q,m),
and x = |E| + |H1| - mu - mu' - (q^2-1) c0.  CP-SAT decides, for each x in [0, q^2+1], whether this system has a
solution.  The proof says: only x in {0,1,2,q^2-1,q^2,q^2+1} for q >= 5 (q = 3 also allows x = 5).
usage: python3 homfull_comb.py q [seconds]"""
import sys
from ortools.sat.python import cp_model
from pg3q import PG3q

def plane(q):
    G = PG3q(q)
    H = next(h for h in range(len(G.planes)) if G.planes[h] == (1, 0, 0, 0))
    pts = list(G.pts_on_plane[H]); lines = list(G.lines_in_plane[H])
    pi = {P: i for i, P in enumerate(pts)}
    inc = [[pi[P] for P in G.lines[l]] for l in lines]       # points of each line
    return len(pts), inc

def feasible(q, x, npts, inc, secs):
    m = cp_model.CpModel(); N = q * q + q + 1
    eps = [m.NewBoolVar('') for _ in range(npts)]; eta = [m.NewBoolVar('') for _ in inc]
    mu = m.NewIntVar(-2, q + 3, ''); mup = m.NewIntVar(-2, q + 3, ''); c0 = m.NewIntVar(-2, 3, '')
    lines_on = [[] for _ in range(npts)]
    for j, L in enumerate(inc):
        for P in L: lines_on[P].append(j)
    for P in range(npts):
        v = eps[P] + sum(eta[j] for j in lines_on[P]) - mu
        m.Add(v >= 0); m.Add(v <= 1)
    for j, L in enumerate(inc):
        v = eta[j] + sum(eps[P] for P in L) - mup
        m.Add(v >= 0); m.Add(v <= 1)
        for P in L:
            m.Add(eps[P] + eta[j] - c0 >= 0); m.Add(eps[P] + eta[j] - c0 <= 1)
    m.Add(sum(eps) + sum(eta) - mu - mup - (q * q - 1) * c0 == x)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 1
    return s.StatusName(s.Solve(m))

if __name__ == '__main__':
    q = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    npts, inc = plane(q)
    res = {x: feasible(q, x, npts, inc, secs) for x in range(q * q + 2)}
    ok = [x for x, st in res.items() if st in ('OPTIMAL', 'FEASIBLE')]
    und = [x for x, st in res.items() if st == 'UNKNOWN']
    print(f'q={q}: feasible x = {ok}; undecided = {und if und else "none"}', flush=True)
