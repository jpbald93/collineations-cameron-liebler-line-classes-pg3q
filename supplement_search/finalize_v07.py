"""Fill the v0.7 results into the paper and notes from the logs."""
import re, subprocess
# biaxial x = 37: 4 configurations x 20 (n-hat, e) subproblems
sub = {}
for fn in ('q9_biax2_x37_sub0.log', 'q9_biax2_x37_sub123.log'):
    cube = None
    for line in open(fn):
        m = re.match(r'\s+sub nh=(\d) e=(\d): (\w+)', line)
        if m: sub.setdefault('pending', []).append((int(m.group(1)), int(m.group(2)), m.group(3)))
        m = re.match(r'cube (\d)', line)
        if m:
            c = int(m.group(1))
            for nh, e, st in sub.pop('pending', []): sub[(c, nh, e)] = st
hard = [k for k, v in sub.items() if v != 'INFEASIBLE']
# extra s-splits on hard subproblems
splits = {}
cur = None
txt = open('q9_biax2_x37_splits.log').read()
for blk in txt.split('x=37: 4 cubes')[1:]:
    for line in blk.splitlines():
        m = re.match(r'\s+sub nh=(\d) e=(\d) s=(\d+): (\w+)', line)
        if m: splits.setdefault((int(m.group(1)), int(m.group(2))), []).append((int(m.group(3)), m.group(4)))
        m = re.match(r'cube (\d)', line)
        if m:
            c = int(m.group(1))
            for key in list(splits):
                if isinstance(key, tuple) and len(key) == 2: splits[(c,) + key] = splits.pop(key)
n_inf = sum(v == 'INFEASIBLE' for v in sub.values())
desc_hard = []
for k in sorted(hard):
    sp = splits.get(k)
    if sp:
        ninf = sum(st == 'INFEASIBLE' for _, st in sp)
        desc_hard.append(r'configuration %d, $\hat n=%d$, $e=%d$ (%d of %d further cases by $s_P$ infeasible)' % (k[0], k[1], k[2], ninf, len(sp)))
    else:
        desc_hard.append(r'configuration %d, $\hat n=%d$, $e=%d$' % k)
biax_txt = (r"""splitting each configuration by $\hat n$ and the parity offset $e$ (so that the parities of $k$ on both axes are
fixed) gives $80$ subproblems, of which %d are infeasible within about $30$\,s each; the remaining %d (%s) were
undecided after $120$\,s and longer runs, so biaxial involutions for $x=37$ are not yet excluded.""" %
            (n_inf, len(hard), '; '.join(desc_hard)))
biax_tab = r"open (%d of $80$ subproblems excluded)" % n_inf
# order 7, x = 37
out = subprocess.run(['python3', 'split_status.py', '37'], capture_output=True, text=True).stdout
run = int(re.search(r'cubes run: (\d+)', out).group(1)); inf = int(re.search(r'\((\d+) infeasible', out).group(1))
und = re.search(r'undecided: (.*)', out).group(1).strip(); nund = len([u for u in und.split(',') if u])
rem = int(re.search(r'not yet run \(precheck survivors\): (\d+)', out).group(1))
x37 = (r"""the solver has also run cubes $0$--$1766$ and %d of the surviving cubes after them, so %d of the $9438$ cubes are
settled (%d infeasible, %d undecided after $45$--$60$\,s) and %d surviving cubes remain to be run.""" %
       (len({int(m) for fn in ('split_x37_s2a.log', 'split_x37_s2b.log', 'split_x37_s3.log', 'split_x37_s3r.log')
             for m in re.findall(r'cube (\d+):', open(fn).read())}), run, inf, nund, rem))
print(out); print(biax_txt); print(x37)
p = 'paper/collineations_pg3q.tex'; s = open(p).read()
s = s.replace(r"""for $x=37$ of the $4$ configurations, 0 are infeasible and 4 undecided after $900$\,s.""", 'for $x=37$ ' + biax_txt)
s = s.replace(r"open ($4$ configurations undecided)", biax_tab)
s = s.replace('@X37STATUS@', x37)
s = s.replace(r"open ($1767$ of $9438$ subproblems done)", r"open (%d of $9438$ settled)" % inf)
open(p, 'w').write(s)
n = 'notes/proj_collineations_notes.tex'; s = open(n).read()
s = s.replace(r"""for $x=37$ of the $4$ configurations, 0 are infeasible and 4 undecided after $900$\,s.""",
              'for $x=37$ ' + biax_txt + r' (\texttt{q9\_biax2\_x37\_*.log}; \texttt{SUB}, \texttt{SPLITS} in \texttt{q9\_biax2.py})')
s = s.replace(r"""$307,458,1724,1758$; \texttt{split\_x37\_a.log}); the rest is left for other machines.""",
              r"""$307,458,1724,1758$; \texttt{split\_x37\_a.log}). In v0.7 two planar prechecks (\texttt{q9\_ord7\_precheck.py},
\texttt{q9\_ord7\_precheck2.py}) settle most cubes without the solver: with $\chi$ known on all lines through $P_0$ and in
$H_0$, the counts of the remaining lines in each flag $(Q,\langle P_0,m\rangle)$ must lie in $[0,8]$, and the pencil
identities on the lines $P_0Q$ and on the lines of $H_0$ determine the sums of squares of $k$ (respectively $t$) over the
$8$ unknown points (planes), whose sums are known; Cauchy--Schwarz, parity and the range of $k,t$ must allow them. They
eliminate $8726$ cubes for $x=36$ and $8247$ for $x=37$ (all $18$ hard cubes of $x=36$ survive them, as they should); for
$x=37$, """ + x37)
for k in ('@X37STATUS@',):
    assert k not in s
open(n, 'w').write(s)
for f in (p, n):
    print(f, 'placeholders:', re.findall(r'@[A-Z0-9]+@', open(f).read()))
