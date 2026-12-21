"""v0.8, fifth block: biaxial x=37 numbers in the paper; notes and README entries for the restarts and symmetry breaking."""
import subprocess, re, glob
out = subprocess.run(['python3', 'biax_status.py'], capture_output=True, text=True).stdout.strip().splitlines()
pieces = settled = 0; whole_closed = []
for l in out:
    m = re.match(r'config (\d) nh=(\d) e=(\d): whole=(\w+); by s: \{(.*)\}', l)
    c, whole, rest = int(m.group(1)), m.group(4), m.group(5)
    vals = [kv.split(':')[1].strip(" '") for kv in rest.split(',') if kv.strip()]
    if whole == 'INFEASIBLE': whole_closed.append(c); continue
    pieces += len(vals); settled += sum(v == 'INFEASIBLE' for v in vals)
left = pieces - settled
long_log = open('biax_symb_c0_whole_long.log').read() if glob.glob('biax_symb_c0_whole_long.log') else ''
m = re.search(r'sub nh=1 e=1: (\w+) ([\d.]+)s', long_log)
long_res = (m.group(1), float(m.group(2))) if m else ('UNKNOWN', None)
long1 = open('biax_symb_c1_whole_long.log').read() if glob.glob('biax_symb_c1_whole_long.log') else ''
m1 = re.search(r'sub nh=1 e=1: (\w+) ([\d.]+)s', long1)
long1_res = (m1.group(1), float(m1.group(2))) if m1 else ('UNKNOWN', None)
lot = [l for f in sorted(glob.glob('biax_lottery_w*.out')) for l in open(f) if l.startswith('round')]
lot_inf = [l for l in lot if 'INFEASIBLE' in l]
print('pieces', pieces, 'settled', settled, 'left', left, 'whole closed', whole_closed, 'long', long_res, 'lottery runs', len(lot), 'inf', len(lot_inf))
if not whole_closed and left:
    txt = (f'{settled} of the {pieces} pieces are infeasible, and the other {left} stay undecided after $400$--$900$\\,s each, '
           r'also with Proposition~\ref{prop:pot}(c),(d) added, with other random seeds of the solver, and with lex-leader '
           r'constraints for the symmetries $\mathrm{diag}(\lambda M_1,M_2)$ that preserve the configuration'
           + (f' (configuration $0$ as a whole is undecided after ${long_res[1]:.0f}$\\,s' if long_res[1] else '')
           + (f', configuration $1$ after ${long1_res[1]:.0f}$\\,s)' if long1_res[1] else (')' if long_res[1] else '')))
else:
    txt = f'{settled} of the {pieces} remaining pieces are infeasible' + (f' and configuration(s) {whole_closed} are settled as a whole' if whole_closed else '')
p = 'paper/collineations_pg3q.tex'; s = open(p).read()
assert s.count('BIAXNUMBERS') == 1; s = s.replace('BIAXNUMBERS', txt); open(p, 'w').write(s)
p = 'notes/proj_collineations_notes.tex'; s = open(p).read()
anchor = r""" (\texttt{q9\_strong\_mom.log}). Homology involutions:"""
assert s.count(anchor) == 1
add = (r""" (\texttt{q9\_strong\_mom.log}). In a fifth block (18 December) the $12$ pieces were rerun with fresh random seeds,
$400$\,s each (\texttt{biax\_lottery.py}; """ + f'{len(lot)} runs, {len(lot_inf)} infeasible' + r"""), and with CP-SAT's
\texttt{symmetry\_level=4} ($600$\,s, undecided). Lex-leader symmetry breaking was added to \texttt{strong\_model}
(\texttt{symperms=}): the elements $\mathrm{diag}(\lambda M_1,M_2)$ with $M_1$ preserving $A$ (and fixing the split point)
and $M_2$ preserving $B$ commute with $g$ and preserve all fixings, so only the lexicographically largest member of each
symmetry class of solutions needs to be kept (\texttt{SYMB=1}, \texttt{SYMCAP=} in \texttt{q9\_biax2.py}; the stabilisers
have orders $6\cdot6$, $1\cdot6$, $2\cdot24$, $2\cdot4$ modulo scalars with the split point fixed, times the torus of order
$4$ on the $g$-orbits). The encoding was checked on $\PG(3,5)$, where the classes with $x=10$ and $13$ invariant under the
biaxial involution are still found with $40$ random elements $\mathrm{diag}(M_1,M_2)$ (\texttt{symbreak\_validate.py}). With
it, configuration $1$, $s=36$ is undecided after $600$\,s, and configuration $0$ as a whole ($\hat n=1$, $e=1$, $96$
random symmetries) is """ + (f'{long_res[0].lower()} after ${long_res[1]:.0f}$\\,s' if long_res[1] else 'undecided') +
       r""", and configuration $1$ as a whole is """ + (f'{long1_res[0].lower()} after ${long1_res[1]:.0f}$\\,s' if long1_res[1] else 'still running at the end of the block') +
       r""" (\texttt{biax\_symb\_c0\_whole\_long.log}, \texttt{biax\_symb\_c1\_whole\_long.log}). Finally, the axis data are not the obstruction: for each of the $4725$
axis solutions of configuration $0$, the pencil identities on the $100$ transversals (with their points and planes in
pairs) and the moments of Proposition~\ref{prop:pot}(d) at the $20$ fixed planes and $20$ axis points can be satisfied
simultaneously (an exact $10\times10$ matrix problem for the sums of squares on the transversals,
\texttt{biax\_axis\_check.py}). Homology involutions:""")
s = s.replace(anchor, add); open(p, 'w').write(s)
p = 'README.md'; s = open(p).read()
s += """
v0.8, fifth block: `biax_lottery.py` (restarts with fresh seeds), `biax_axis_check.py` (all 4725 axis solutions of configuration 0 pass), `SYM=` (CP-SAT symmetry_level) and `SYMB=1 SYMCAP=`
(lex-leader symmetry breaking with `strong_model(..., symperms=...)`) in `q9_biax2.py`; `symbreak_validate.py`.
Logs: `biax_mom_x37_c*_lot_*.log`, `biax_lottery_w*.out`, `biax_sym4_c0_s36.log`, `biax_symb_*.log`.
"""
open(p, 'w').write(s)
