"""v0.8, fourth block: record the biaxial and whole-case runs with the moment constraints."""
import subprocess, re
bs = subprocess.run(['python3', 'biax_status.py'], capture_output=True, text=True).stdout.strip().splitlines()
print('\n'.join(bs))
def cfg(line):
    m = re.match(r'config (\d) nh=(\d) e=(\d): whole=(\w+); by s: \{(.*)\}', line)
    c, nh, e, whole, rest = m.groups()
    ss = dict((int(a), b.strip(" '")) for a, b in (kv.split(':') for kv in rest.split(',') if kv.strip()))
    return int(c), int(nh), int(e), ss
rows = [cfg(l) for l in bs]
open_s = {c: sorted(s for s, v in ss.items() if v != 'INFEASIBLE') for c, nh, e, ss in rows}
desc = '; '.join(f'configuration {c}: $s\\in\\{{{",".join(map(str, open_s[c]))}\\}}$' for c, *_ in rows)
strong = [l.strip() for l in open('q9_strong_mom.log') if 'line orbits' in l]
sdesc = '; '.join(re.sub(r' cube=None: (\w+) \((\d+) line orbits, ([\d.]+)s\)', r': \1 after \3 s', l) for l in strong)
print(desc); print(sdesc)
# ---- notes
p = 'notes/proj_collineations_notes.tex'; s = open(p).read()
old = r"""undecided after $120$\,s (\texttt{biax\_axis\_split.py}), so these cases are genuinely hard for the solver Homology involutions:"""
new = (r"""undecided after $120$\,s (\texttt{biax\_axis\_split.py}), so these cases are genuinely hard for the solver.
Later in v0.8, with the moment constraints of Proposition~\ref{prop:pot}(c),(d) (\texttt{MOM=1}) and other random seeds,
the four hard cases were split by $s$ at the first point of $\ell_1$ (\texttt{SVALS=} in \texttt{q9\_biax2.py},
\texttt{biax\_mom\_x37\_c*.log}, \texttt{python3 biax\_status.py}); the values still undecided after $600$--$900$\,s
are: """ + desc + r""". The axis split with the moment constraints was undecided after $120$\,s for the first three axis
solutions. The pencil identity on a transversal $T=PQ$, whose other $8$ points and $8$ planes form $4+4$ pairs under
$g$, gives a congruence modulo $4$ in $k_P,k_Q$ and the two fixed planes through $T$
(\texttt{biax\_axis\_system2.py}); it holds on the biaxial-invariant classes of $\PG(3,3)$ ($x=5$) and $\PG(3,5)$
($x=10,13$) (\texttt{biax\_mod4\_validate.py}), but removes none of the $4725$ axis solutions of configuration $0$.
Whole-case models with the moment constraints (\texttt{MOM=1} in \texttt{q9\_strong.py}): """ + sdesc.replace('_', r'\_') +
       r""" (\texttt{q9\_strong\_mom.log}). Homology involutions:""")
assert s.count(old) == 1; s = s.replace(old, new); open(p, 'w').write(s)
# ---- paper
p = 'paper/collineations_pg3q.tex'; s = open(p).read()
old = r"""undecided after $120$\,s and longer runs, so biaxial involutions for $x=37$ are not yet excluded."""
new = r"""undecided after $120$\,s and longer runs (also after a further split by $s$ at one axis point, with
Proposition~\ref{prop:pot}(c),(d) added, at $600$--$900$\,s per case), so biaxial involutions for $x=37$ are not yet
excluded."""
assert s.count(old) == 1; s = s.replace(old, new); open(p, 'w').write(s)
# ---- README
p = 'README.md'; s = open(p).read()
s += """
v0.8, fourth block: biaxial x = 37 with moments and s-splits (`biax_mom_x37_c*.log`, `biax_status.py` summarises all
biaxial logs), `biax_axis_system2.py` (transversal mod-4 condition; no reduction for configuration 0),
`biax_mod4_validate.py`, `MOM=1` in `q9_strong.py`, `q9_c1_cubes.py` (`NH=` fixes n-hat) and `type4_2s.py`
(`SUBS=`, `FC=`, `SEED=`). Logs: `q9_strong_mom.log`, `c1_mom_test*.log`.
"""
open(p, 'w').write(s)
