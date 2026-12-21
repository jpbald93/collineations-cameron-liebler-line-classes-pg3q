"""Fill the v0.8 x=37 order-7 numbers into the paper, notes and README (run after the last split shard)."""
import subprocess, re
out = subprocess.run(['python3', 'split_status.py', '37'], capture_output=True, text=True).stdout
pre = int(re.search(r'precheck: (\d+) cubes pruned', out).group(1))
run, inf, und = map(int, re.search(r'cubes run: (\d+) of 9438 \((\d+) infeasible, (\d+) undecided\)', out).groups())
left = int(re.search(r'not yet run \(precheck survivors\): (\d+)', out).group(1))
print(pre, run, inf, und, left)
tail = f'{left} surviving cubes remain to be run' if left else 'all surviving cubes have been run'
# ---- paper
p = 'paper/collineations_pg3q.tex'; s = open(p).read()
old = s[s.index('Requiring these to be compatible (counts'):s.index('For a biaxial involution, the two configurations')]
new = (r"""Requiring these to be compatible eliminates $8823$ of the $9438$ subproblems for $x=36$ and $""" + str(pre) + r"""$ for
$x=37$: the counts of the remaining lines through $Q$ in $\pi$ must lie in $[0,8]$, and $(\sigma_Q,V_Q)$ must be the sum
and the sum of squares of $8$ integers in the range that the flags allow (for a point $R\ne P_0,Q$ of $P_0Q$ and a line
$m\ni Q$ of $H_0$, $k_R+t_{\langle P_0,m\rangle}=p(R,\langle P_0,m\rangle)$ lies between $\chi(P_0Q)$ and
$q+\chi(P_0Q)$), and dually. For $x=37$ the solver has run the rest: """ + f'{inf} of the $9438$ cubes are infeasible, {und} were undecided after $45$--$60$\\,s, and {tail}.' + '\n\n')
s = s.replace(old, new)
s = s.replace(r'$7$ & & excluded (computer) & open (8601 of $9438$ settled)\\',
              f'$7$ & & excluded (computer) & open ({inf} of $9438$ excluded)\\\\')
open(p, 'w').write(s)
# ---- notes
p = 'notes/proj_collineations_notes.tex'; s = open(p).read()
old = r"""eliminate $8726$ cubes for $x=36$ and $8247$ for $x=37$ (all $18$ hard cubes of $x=36$ survive them, as they should); for
$x=37$, the solver has also run cubes $0$--$1766$ and 324 of the surviving cubes after them, so 8630 of the $9438$ cubes are
done (8601 infeasible, 29 undecided after $45$--$60$\,s) and 808 surviving cubes remain to be run."""
new = (r"""eliminate $8726$ cubes for $x=36$ and $8247$ for $x=37$ (all $18$ hard cubes of $x=36$ survive them, as they should).
In v0.8 a third check (\texttt{q9\_ord7\_precheck3.py}) sharpens the range: for $R\ne P_0,Q$ on $P_0Q$ and $m\ni Q$,
$k_R+t_{\langle P_0,m\rangle}=p(R,\langle P_0,m\rangle)\in[\chi(P_0Q),q+\chi(P_0Q)]$, and dually $k_{Q'}+t_\sigma\in
[\chi(m),q+\chi(m)]$ for $Q'\in m$ and $\sigma\supset m$; and it asks for $8$ integers in that range with the given sum
and sum of squares (exact enumeration). It eliminates $97$ more cubes for $x=36$ ($8823$ in all; the hard ones still
survive) and $98$ more for $x=37$ ($""" + str(pre) + r"""$ in all, counting only cubes not already run). It passes the trivial classes
(stars, planes, their unions and complements). At the end of v0.8, for $x=37$: """ +
       f'{inf} of the $9438$ cubes are infeasible, {und} undecided after $45$--$60$\\,s, and {tail} '
       r"""(\texttt{split\_x37\_*.log}; \texttt{python3 split\_status.py 37} lists the undecided ones).""")
assert s.count(old) == 1; s = s.replace(old, new); open(p, 'w').write(s)
# ---- README
p = 'README.md'; s = open(p).read()
old = 'the planar prechecks settle 8247 of 9438 cubes; at the end of v0.7, 8601 are infeasible, 29 undecided, 808 not yet run;'
new = (f'the planar prechecks (now with `q9_ord7_precheck3.py`) settle {pre} of 9438 cubes; at the end of v0.8, {inf} are infeasible, '
       f'{und} undecided, {left} not yet run;')
assert old in s; s = s.replace(old, new); open(p, 'w').write(s)
open('x37_final_numbers.txt', 'w').write(f'{pre} {run} {inf} {und} {left}\n')
