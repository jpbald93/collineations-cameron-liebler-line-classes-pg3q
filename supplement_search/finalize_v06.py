"""Fill the v0.6 placeholders in the paper and notes from the logs."""
import re
def status(fn):
    try: return open(fn).read()
    except FileNotFoundError: return ''
bx = status('q9_biax2_x37b.log')
res = re.findall(r'cube (\d) \(.*?\): (\w+) ([\d.]+)s', bx)
dec = [c for c, st, t in res if st == 'INFEASIBLE']; und = [c for c, st, t in res if st != 'INFEASIBLE']
done = len(res)
if done == 4 and not und:
    b37 = r"""all $4$ configurations are infeasible as well, so biaxial involutions are excluded for both parameters."""
    b37t = r"excluded (Thm.~\ref{thm:biax} + computer)"
else:
    b37 = (r"""of the $4$ configurations, %d %s infeasible and %d undecided after $900$\,s%s.""" %
           (len(dec), 'is' if len(dec) == 1 else 'are', 4 - len(dec),
            '' if done == 4 else r' (or not yet run)'))
    b37t = r"open (%d of $4$ configurations excluded)" % len(dec)
q17 = status('q17_cubes_x85.log') + status('q17_cube12.log')
c12 = re.search(r'cube 12 .*?: (\w+) (\d+)s', status('q17_cube12.log'))
if c12 and c12.group(1) == 'INFEASIBLE':
    q17t = (r"""all $98$ one-sided cubes are infeasible ($97$ within about $20$\,s, cube $12$ in %s\,s), so,
since $205=q^2+1-85$ is not a multiple of $17$, \emph{no class with $x=85$ in $\PG(3,17)$ has a collineation of order
$17$} (\texttt{q17\_cubes\_x85.log}, \texttt{q17\_cube12.log}).""" % c12.group(2))
    q17p = (r"""For $q=17$, the same split excludes $x=85$: all $98$ subproblems are infeasible, so (as $205=q^2+1-85$ is not a
multiple of $17$) no class with $x=85$ in $\PG(3,17)$ admits a collineation of order $17$.""")
    q17open = False
else:
    q17t = (r"""$97$ of the $98$ one-sided cubes are infeasible within about $20$\,s each; cube $12$ was undecided after
$120$\,s and after a second run of $900$\,s (\texttt{q17\_cubes\_x85.log}, \texttt{q17\_cube12.log}).""")
    q17p = (r"""For $q=17$, the same split leaves $1$ of $98$ subproblems for $x=85$ undecided.""")
    q17open = True
q65 = (r"""a two-sided split, which also fixes the $5$ of $13$ orbits of lines in $\pi_0$ not through $P_0$ and
propagates at the flags $(Q,\pi_0)$ as well, has $217$ subproblems, the first two undecided after $120$\,s. """ + q17p)
p = 'paper/collineations_pg3q.tex'; s = open(p).read()
s = s.replace('@BIAX37@', b37).replace('@BIAXT@', b37t).replace('@Q65@', q65)
if not q17open:
    s = s.replace(r"""with the computer (Remark~\ref{rem:q13}) and $x=65$ remains.""",
                  r"""with the computer (Remark~\ref{rem:q13}) and $x=65$ remains; for $q=17$, $x=85$ is excluded the same way.""")
open(p, 'w').write(s)
n = 'notes/proj_collineations_notes.tex'; s = open(n).read()
s = s.replace('@BIAX37N@', 'for $x=37$ ' + b37).replace('@Q17@', q17t)
open(n, 'w').write(s)
for f in (p, n):
    left = re.findall(r'@[A-Z0-9]+@', open(f).read())
    print(f, 'placeholders left:', left)
print('biax x=37:', res); print('q17 cube 12:', c12.groups() if c12 else None)
