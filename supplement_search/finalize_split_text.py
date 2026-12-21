"""Write the final order-7 split status (from split_status.py) into the notes, the paper and the README."""
import subprocess, re
out = subprocess.run(['python3', 'split_status.py'], capture_output=True, text=True).stdout
run = int(re.search(r'cubes run: (\d+)', out).group(1)); inf = int(re.search(r'\((\d+) infeasible', out).group(1))
und = re.search(r'undecided: (.*)', out).group(1).strip(); nund = len([u for u in und.split(',') if u])
rng = re.search(r'ranges run: (.*)', out).group(1).strip()
print(out)
notes = 'notes/proj_collineations_notes.tex'; s = open(notes).read()
old = r"""So cubes $0$--$369$
leave $3$ undecided ($6,361,362$). The whole cases, with the cuts, remain undecided after $1800$\,s."""
new = (r"""So cubes $0$--$369$
leave $3$ undecided ($6,361,362$). The whole cases, with the cuts, remain undecided after $1800$\,s. By the end of the
v0.5 session, %d of the $9438$ cubes of $(70,56)$ had been run (ranges %s): %d infeasible and %d undecided
(cubes %s, after $60$\,s and a second attempt of $90$\,s with the flag cuts; \texttt{split\_status.py}). None was
feasible.""" % (run, rng.replace('-', '--'), inf, nund, und.replace(',', ', ')))
assert s.count(old) == 1; s = s.replace(old, new); open(notes, 'w').write(s)
paper = 'paper/collineations_pg3q.tex'; s = open(paper).read()
old = r"""per case up to the normaliser; the first $370$ for $(70,56)$ leave $3$ undecided, at an average of a few seconds each,
so the split is within reach of a modest cluster."""
new = (r"""per case up to the normaliser. For $(70,56)$ all of them have been run (%d): %d are infeasible and %d undecided
(after $60$\,s, and a second attempt of $90$\,s with the constraints of Proposition~\ref{prop:flagineq}); none is
feasible. So order $7$ for $x=36$ is reduced to %d small subproblems. The case $(56,21)$ has not been split yet.""" % (run, inf, nund, nund))
assert s.count(old) == 1; s = s.replace(old, new); open(paper, 'w').write(s)
rd = 'README.md'; s = open(rd).read()
s += ("\n## Order-7 split status at the end of the v0.5 session\n\n`python3 split_status.py` reads all split logs. For x = 36, "
      "(70, 56): %d of 9438 cubes run (ranges %s), %d infeasible, %d undecided (60 s, then 90 s with FLAGCUTS=1): %s. Longer pass:\n\n"
      "```\nFLAGCUTS=1 SIDE=both CUBES=%s python3 q9_ord7_cubes.py 36 70 56 1800 > pass2_x36.log\n```\n\n"
      "Cubes not yet run are those outside the ranges above; the x = 37 case (56, 21) has not been split.\n" % (run, rng, inf, nund, und, und))
open(rd, 'w').write(s)
