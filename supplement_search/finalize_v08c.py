"""v0.8, third block: update the x=37 order-7 numbers after the moment passes (pass5, pass6)."""
import subprocess, re, glob
out = subprocess.run(['python3', 'split_status.py', '37'], capture_output=True, text=True).stdout
run, inf, und = map(int, re.search(r'cubes run: (\d+) of 9438 \((\d+) infeasible, (\d+) undecided\)', out).groups())
def scan(pattern):
    st = {}
    for fn in sorted(glob.glob(pattern)):
        for l in open(fn):
            if l.startswith('cube'):
                c = int(l.split()[1].rstrip(':')); v = l.split()[2]
                if st.get(c) != 'INFEASIBLE': st[c] = v
    return st
mom = scan('pass[567]_x37_*.log')
closed = sum(1 for v in mom.values() if v == 'INFEASIBLE')
p6l = scan('pass6_x37_long*.log'); p6l.update({c: v for c, v in scan('pass7_x37_*.log').items() if p6l.get(c) != 'INFEASIBLE'}); long_tried = len(p6l); long_closed = sum(1 for v in p6l.values() if v == 'INFEASIBLE')
times = [float(l.split()[3].rstrip('s')) for fn in glob.glob('pass[567]_x37_*.log') for l in open(fn)
         if l.startswith('cube') and 'INFEASIBLE' in l]
tmax = max(times)
never = [c for c in map(int, open('x37_und133.txt').read().strip().split(',')) if c not in mom]
print(run, inf, und, len(mom), closed, long_tried, long_closed, tmax, len(never))
sent = (f' A second pass with the identities of Proposition~\\ref{{prop:pot}}(c),(d) added as redundant constraints '
        f'($85$\\,s each, then $240$--$300$\\,s for the {long_tried} still undecided) settled {closed} more, so {inf} cubes '
        f'are infeasible and {und} remain undecided.')
p = 'paper/collineations_pg3q.tex'; s = open(p).read()
m = re.search(r' A second pass with the identities of Proposition~\\ref\{prop:pot\}\(c\),\(d\) added as redundant constraints .*?remain undecided\.', s, re.S)
assert m; s = s[:m.start()] + sent + s[m.end():]
s = re.sub(r'open \(\d+ of \$9438\$ excluded\)', f'open ({inf} of $9438$ excluded)', s)
open(p, 'w').write(s)
p = 'notes/proj_collineations_notes.tex'; s = open(p).read()
m = re.search(r'\\texttt\{pass5\\_x37\\_mom\\_\*\.log\}\): \d+ of the \d+ run are infeasible \(the slowest in \$\d+\$\\,s\), so \d+\s+cubes are infeasible and \d+ remain\.', s)
assert m
new = (r'\texttt{pass5\_x37\_mom\_*.log}, \texttt{pass6\_x37\_*.log}): ' + f'at $85$\\,s, and then $240$--$300$\\,s for the {long_tried} '
       f'still undecided ({long_closed} of them infeasible; the timings vary from run to run), {closed} of the {len(mom)} run are infeasible (the slowest in '
       f'${tmax:.0f}$\\,s), so {inf} cubes are infeasible and {und} remain.')
s = s[:m.start()] + new + s[m.end():]
s = re.sub(r'rerun the \$\d+\$ undecided order-\$7\$ cubes with the moment constraints \(\\texttt\{q9\\_ord7\\_mom\.py\}\)\nand a long limit \(\$18\$ of them, \\texttt\{x37\\_p5\\_notrun\.txt\}, have not had the \$85\$\\,s moment pass yet;',
           f'rerun the ${und}$ undecided order-$7$ cubes with the moment constraints (\\\\texttt{{q9\\\\_ord7\\\\_mom.py}})\nand a long limit (' +
           (f'${len(never)}$ of them have not had the moment pass yet;' if never else 'all have had at least $85$\\\\,s with them;'), s)
open(p, 'w').write(s)
p = 'README.md'; s = open(p).read()
s = re.sub(r'at the end of v0\.8, \d+ are infeasible, \d+ undecided, 0 not yet run', f'at the end of v0.8, {inf} are infeasible, {und} undecided, 0 not yet run', s)
s = re.sub(r'lists the \d+\nundecided cubes; run them with `MOM=1 FLAGCUTS=0` and a long limit, starting with the 18 in `x37_p5_notrun.txt`\.',
           f'lists the {und}\nundecided cubes; run them with `MOM=1 FLAGCUTS=0` and a long limit (passes 6 and 7: `pass6_x37_*.log`, `pass7_x37_*.log`, 240-300 s).', s)
open(p, 'w').write(s)
