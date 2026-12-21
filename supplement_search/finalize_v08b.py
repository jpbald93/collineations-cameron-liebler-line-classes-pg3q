"""v0.8, second block: fill in the results of the moment-identity pass on the undecided x=37 order-7 cubes."""
import subprocess, re, glob
out = subprocess.run(['python3', 'split_status.py', '37'], capture_output=True, text=True).stdout
run, inf, und = map(int, re.search(r'cubes run: (\d+) of 9438 \((\d+) infeasible, (\d+) undecided\)', out).groups())
p5 = {}
for fn in sorted(glob.glob('pass5_x37_mom_*.log')):
    for l in open(fn):
        if l.startswith('cube'):
            c = int(l.split()[1].rstrip(':')); st = l.split()[2]
            if p5.get(c) != 'INFEASIBLE': p5[c] = st
tried = len(p5); closed = sum(1 for v in p5.values() if v == 'INFEASIBLE')
times = [float(l.split()[3].rstrip('s')) for fn in glob.glob('pass5_x37_mom_*.log') for l in open(fn)
         if l.startswith('cube') and 'INFEASIBLE' in l]
tmax = max(times) if times else 0
print(run, inf, und, tried, closed, tmax)
sent = (f' A second pass with the identities of Proposition~\\ref{{prop:pot}}(c),(d) added as redundant constraints '
        f'($85$\\,s each, $180$\\,s for the first four) was run on {tried} of these and settled {closed} more, so {inf} cubes are infeasible '
        f'and {und} remain undecided.')
# ---- paper
p = 'paper/collineations_pg3q.tex'; s = open(p).read()
m = re.search(r'\d+ were undecided after \$45\$--\$60\$\\,s, and all surviving cubes have been run\.', s)
assert m; s = s[:m.end()] + sent + s[m.end():]
s = re.sub(r'open \(\d+ of \$9438\$ excluded\)', f'open ({inf} of $9438$ excluded)', s)
open(p, 'w').write(s)
# ---- notes
p = 'notes/proj_collineations_notes.tex'; s = open(p).read()
old = r"""(\texttt{split\_x37\_*.log}; \texttt{python3 split\_status.py 37} lists the undecided ones)."""
new = old + (r""" In a second block, Proposition~\ref{prop:pot}(c),(d) (the plane and point sums and second moments of $k$ and
$t$, linear in $k$, $k^2$, $t$, $t^2$ once $\hat n$ is fixed) were added to the solver model as redundant constraints
(\texttt{moments=True} in \texttt{strong\_model}; checked on the stored classes of $\PG(3,3)$ and $\PG(3,5)$ and on the
trivial classes), and the undecided cubes were rerun with all known values fixed (\texttt{q9\_ord7\_mom.py},
\texttt{pass5\_x37\_mom\_*.log}): """ + f'{closed} of the {tried} run are infeasible (the slowest in ${tmax:.0f}$\\,s), so {inf} '
       r"""cubes are infeasible and """ + f'{und}' + r""" remain. Tables of the possible multisets of $k$ on each line
$P_0Q$ and of $t$ on the planes through each line of $H_0$ (\texttt{q9\_ord7\_mset.py}), two solver workers, and
linearisation level $2$ did not decide the four cubes tried within $180$--$200$\,s; with the moment constraints, the
hard biaxial subproblems of configurations $0$ and $1$ ($\hat n=1$, $e=1$) are still undecided after $300$\,s.""")
assert s.count(old) == 1; s = s.replace(old, new); open(p, 'w').write(s)
# ---- README
p = 'README.md'; s = open(p).read()
s = re.sub(r'at the end of v0\.8, \d+ are infeasible, \d+ undecided, 0 not yet run;',
           f'at the end of v0.8, {inf} are infeasible, {und} undecided, 0 not yet run (after the moment pass `q9_ord7_mom.py`);', s)
s += """
v0.8, second block: `moments=True` in `pg3q.strong_model` adds Proposition pot(c),(d) (plane and point sums and second
moments of k and t) as redundant constraints; `q9_ord7_mom.py` reruns undecided order-7 cubes with them
(`CUBES=... MOM=1 FLAGCUTS=0 python3 q9_ord7_mom.py 37 56 21 SECONDS`; `MSET=1` adds the multiset tables of
`q9_ord7_mset.py`, `WORKERS`, `LIN` set solver options); `MOM=1` also works in `q9_biax2.py`. Logs: `pass5_x37_mom_*.log`,
`biax_mom_c0.log`, `biax_mom_c1.log`, `mset_test*.log`, `lin_test*.log`.
"""
open(p, 'w').write(s)
