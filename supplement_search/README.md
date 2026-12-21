# Collineations of Cameron–Liebler line classes of PG(3,q): working files (v0.8, 17 Dec 2026)

`notes/proj_collineations_notes.pdf` is the write-up. Everything below runs with Python 3 and `ortools` (CP-SAT);
`verify_algebra.py` also needs `sympy`. Geometry code handles prime q.

| file | what it does |
|---|---|
| `pg3.py` | PG(3,q): points, planes, lines, incidences; `find_class` solves Penttila's flag equations with CP-SAT |
| `find_sym.py` | finds classes invariant under a given element (fast way to get examples for q = 5) |
| `class_q*_x*.json` | classes used for checking: PG(3,3) x = 5; PG(3,5) x = 10, 12, 13 (complements give 16, 14) |
| `check_identities.py` | checks every identity of Section 2 exactly on a class, its complement and the trivial classes |
| `elements.py` | representatives of each prime-order element type of PGL(4,q); CP-SAT test for invariant classes |
| `predicted.py` | runs CP-SAT on every (element type, x) that a theorem excludes; log `predicted_q5.log` |
| `singer_type.py` | Theorem B: admissible (s_{P0}, n_{H0}) for q = 3, 5, 7, 9 |
| `elation.py` | Theorem E: enumerates (x, n_H, d_C) satisfying the summed elation identity (none for non-trivial x) |
| `verify_algebra.py` | sympy: the sum-of-squares form of the elation identity and where its right side is negative |
| `check_elation_formula.py` | checks the per-line formula of the elation proof on trivial invariant classes, q = 5, 7 |
| `q7_elation.py` | CP-SAT: no elation-invariant class in PG(3,7) with x = 25 or 18; log `q7_elation.log` |
| `check_transversal.py` | transversal identity on 600 random skew pairs per class |
| `homology_full.py` | sympy: per-line formulas and the global identity for the full homology group |
| `homology_full_check.py`, `homfull_scan.py` | finite check for the full homology group; log `homfull_scan2.log` (q = 5..13) |
| `unip22.py`, `unip22_general.py` | sympy: unipotent (2,2) equations; the impossible branch in general |
| `unip22_check.py`, `unip22_scan2.py` | finite check for type (2,2) with the modular equality, q = 3..13 |
| `unip22_pencil.py`, `unip22_scan3.py` | adds the pencil identities on the fixed lines; log `unip22_scan3.log` (every prime 3 <= q <= 23: only trivial x) |
| `unip22_proof.py` | sympy: the general proof of the two-valued case of type (2,2) (notes, Prop. 4.12(d)) |
| `check_homfull_struct.py` | checks the flag relation of Lemma homflag on actual classes |
| `homfull_scan17.log` | full homology group, q = 17: only trivial x |
| `homfull_comb.py` | CP-SAT on the 0/1 incidence system of the full-homology proof; log `homfull_comb.log` (q = 3, 4, 5, 7) |
| `homog_line.py` | sympy: the homogeneous-line lemma from the pencil identity |
| `check_flag_ineq.py` | the flag inequality (Remark after the lemma) on every (P, l, pi) of the PG(3,3) and PG(3,5) classes; log `check_flag_ineq.log` |
| `check_homog.py` | checks the lemma on PG(3,5) classes fixed by unipotent elements of types (3,1), (4) |
| `homog_scan.py`, `homog_scan2.py` | x allowed by the lemma, and by type with the orbit conditions; logs `homog_scan*.log` |
| `homog_closed.py` | compares the type (3,1) and (4) conditions with the closed forms of the theorems, primes q <= 53; log `homog_closed.log` |
| `q7_unip.log` | CP-SAT, PG(3,7), unipotent (3,1) and (4) at x = 18, 21, 24, 25 |
| `q11_unip31.log` | CP-SAT, PG(3,11), type (3,1): x = 61 feasible, x = 40 infeasible |
| `pg3group.py` | the strong model for a group given by several generators; `jordan4_exp`, `torus` for type (4) and its normaliser |
| `q5_group4.py` | classes fixed by a type-(4) element and a torus element; logs `q13_group4_x52.log`, `q13_group4_x65.log` |
| `q13_fix4.py` | PG(3,13) type-(4) search with the values forced by the theorem fixed (and the flag cuts); logs `q13_fix4_*.log` |
| `q7_x24_flagcuts.log` | PG(3,7), type (3,1), x = 24: infeasible in 6 s with the flag cuts |
| `q9_fc_queue.sh` | PG(3,9), x = 36, 37: open element types with the flag cuts; logs `q9_fc_*.log` |
| `q5_sylow25.log` | PG(3,5): the order-25 group of Siegel transformations (type (3,1)) fixes a class with x = 13, none with x = 10, 12 |
| `q9_c1_cubes.py` | PG(3,9), order 5 type (C1): split by the 20 transversal orbits up to the normaliser (136 patterns) |
| `q13_unip4.py` | CP-SAT search in PG(3,13) for a class with x = 52 or 65 fixed by a type-(4) element; log `q13_unip4.log` |
| `pg3q.py`, `elementsq.py` | PG(3,q) for prime powers (GF(9)), element representatives, orbit models; `strong_model` adds the potentials and all identities, and with `flagcuts=True` the flag inequality of the notes for every flag (env `FLAGCUTS=1` in the drivers) |
| `orbit_checks.py` | fast orbit-model checks (PG(3,5) unipotent and involution types) |
| `q9_strong.py`, `q9_c1.py`, `q9_mip.py` | PG(3,9) at x = 36, 37: orders 41, 13, 7, 5; logs `q9_*.log` |
| `q9_ord7_cubes.py` | PG(3,9), order 7: splits each open case into cubes by orbits of lines through P0 / in H0 (SIDE=P, H or both; CUBES=i,j,... reruns chosen cubes) |
| `run_q9_ord7_split.sh` | runs the 9438 two-sided cubes of one case in shards, one per core (see below) |

Commands used:

```
python3 pg3.py 3 5 60                    # PG(3,3), x = 5
python3 find_sym.py 5 13:ord13 12:ord31 10:ord2
python3 check_identities.py class_q3_x5.json class_q5_x13.json class_q5_x12.json class_q5_x10.json
python3 elements.py 3 5 60               # every element type, PG(3,3)
python3 predicted.py 5 150               # theorem-excluded cases, PG(3,5)
python3 singer_type.py 7 18,21,24,25; python3 singer_type.py 9 36,37
python3 elation.py 7 18,21,24,25
python3 verify_algebra.py; python3 check_elation_formula.py
```

## Order 7 in PG(3,9): the job for other machines

The two open order-7 cases have 9438 two-sided cubes each; a sample took about 5 s per cube (one CP-SAT worker), so a
case is about 13 CPU hours. On a machine with `ortools` installed, from this folder:

```
./run_q9_ord7_split.sh x36 16 60      # x = 36, (s_P0, n_H0) = (70, 56), 16 shards, 60 s per cube
./run_q9_ord7_split.sh x37 16 60      # x = 37, (s_P0, n_H0) = (56, 21)
```

The script prints how many cubes were infeasible or undecided. Rerun the undecided ones with a longer limit and `FLAGCUTS=1` as shown in its header. A partial run in this workspace (`split_x36_bg0.log`, x = 36, 60 s per cube) covers cubes 0-350: 347 infeasible,
4 undecided (6, 36, 196, 322); with FLAGCUTS=1, cubes 36, 196, 322 became infeasible and cubes 351-369 were run
(`q9_fc_cubes_*.log`), so cubes 0-369 leave 3 undecided (6, 361, 362). Later runs here are in `split_x36_bg1*.log`.
To skip what is done, run the rest as `SIDE=both python3 q9_ord7_cubes.py 36 70 56 60 370 9438` (split into shards as
in the script). If every cube of both cases is infeasible, no class with x = 36 or 37 in PG(3,9) admits a collineation of
order 7 (the dual cases follow by duality, and the cases with an empty plane or point are affine). A line
`!!! FEASIBLE` would be a class: keep that log.

## Paper draft

`paper/collineations_pg3q.tex` (and `.pdf`) is a paper-style draft built from the notes: potentials and the pencil
identity, the homogeneous-line lemma and the flag inequality, collineations of order q for q prime (elations, types
(2,2), (3,1), (4), Sylow subgroups), homologies, semisimple elements, and the applications to q = 7 and q = 9.

## Order-7 split status at the end of the v0.5 session

`python3 split_status.py` reads all split logs. For x = 36, (70, 56): 9438 of 9438 cubes run (ranges 0-9437), 9424 infeasible, 14 undecided (60 s, then 90 s with FLAGCUTS=1): 6,362,2602,2612,2666,2736,2808,2935,4113,4345,6516,6874,9428,9433. Longer pass:

```
FLAGCUTS=1 SIDE=both CUBES=6,362,2602,2612,2666,2736,2808,2935,4113,4345,6516,6874,9428,9433 python3 q9_ord7_cubes.py 36 70 56 1800 > pass2_x36.log
```

Cubes not yet run are those outside the ranges above; the x = 37 case (56, 21) has not been split.

## v0.6: jobs for other machines (q = 9 and q = 13)

`python3 split_status.py` and `python3 split_status.py 37` summarise the order-7 splits.

| job | command | notes |
|---|---|---|
| x = 36 order 7 | done | all 9438 cubes infeasible (the last 14 with FLAGCUTS=1, 166-1543 s; `pass3*_x36.log`, `pass4_x36.log`) |
| x = 37 order-7 split | done | all 9438 cubes infeasible (splits, prechecks, then `q9_ord7_mom.py` passes 5-9 with moment constraints; the last six needed `SEED=7` / `SEED=13`) |
| x = 37 biaxial involution | `SUB=1:1 SPLITS=1 FLAGCUTS=1 CUBES=0,1 python3 q9_biax2.py 37 3600` and `SUB=6:1 SPLITS=1 FLAGCUTS=1 CUBES=2,3 python3 q9_biax2.py 37 3600` | 76 of the 80 (n-hat, e) subproblems are infeasible; these 4 remain (`q9_biax2_x37_*.log`) |
| order 5, type C1 | `FLAGCUTS=1 python3 q9_c1_cubes.py 36 3600` (272 cubes), `... 37 3600` (136 cubes) | first cubes undecided at 60 s |
| PG(3,13), type (4), x = 52 | done | `python3 q13_cubes4.py 52 130 104 400`: all 13 cubes infeasible in about 5 s (`q13_cubes*.log`) |
| PG(3,13), type (4), x = 65 | `python3 q13_cubes4_2s.py 65 169 78 1800` | 217 two-sided cubes; the one-sided cube and the first two two-sided ones were undecided |
| PG(3,17), type (4), x = 85 | done | cube 12 of orientation (204,187) split two-sided with `type4_2s.py` (19448 choices, 136 survive the checks, all infeasible; `q17_x85_2s.log`) |

`q9_biax2.py`: the biaxial involution diag(-1,-1,1,1) in PG(3,9). Theorem biax(b) forces both axes in L and sets of sizes
{3,6} (x = 36), or one axis and sizes {3,4} (x = 37); all 100 transversals are then determined. x = 36: both
configurations infeasible (32 s each, `q9_biax2_x36.log`).
`baer_gf2.py`: the mod-2 system for the Baer involution on the 130 Baer lines; its solution space has dimension 39, too
large to split by hand.

`q13_cubes4.py` and `q13_cubes4_2s.py` use *equality propagation*: once chi is known on every line through P0 (and, in
the two-sided version, on every line of pi0), the pencil counts p(P0, pi) and p(Q, pi0) and hence n_pi and s_Q are
known; where the flag inequality is tight, the pencil lines are homogeneous, which fixes s and n on their other points
and planes, or shows the cube infeasible.

v0.7 additions: `q9_ord7_precheck.py` and `q9_ord7_precheck2.py` (planar prechecks for the order-7 cubes: counts in each flag
(Q, <P0,m>), and the pencil identities on the lines P0Q and the lines of H0 with Cauchy-Schwarz, parity and range bounds;
logs `q9_x3*_precheck*.log`); `q9_biax2.py` options `SUB` (split by n-hat and the parity offset) and `SPLITS` (also by
s at one axis point); `split_status.py` now counts precheck-pruned cubes as settled.

v0.8 additions: `type4_2s.py` (two-sided type-(4) split with pencil-identity checks on the lines through P0 and the lines
of pi0 not through P0; checked on PG(3,5), where it recovers the x = 10 class); the same check in `q13_cubes4.py` for
one-sided cubes; `biax_axis_system.py` and `biax_axis_split.py` (the small system for the potentials on the two axes of
a biaxial involution, and a split by its solutions); `EXTRA=1` in `q9_ord7_cubes.py` (fix the known values; no speed-up). `q9_ord7_precheck3.py` (sharper ranges for k and t from the flags, and an exact test that the sum and the sum of
squares fit 8 integers in the range; run it on the SURVIVORS2 list of `q9_ord7_precheck2.py`); `finalize_v08.py` and
`package_v08.sh`.

v0.8, second block: `moments=True` in `pg3q.strong_model` adds Proposition pot(c),(d) (plane and point sums and second
moments of k and t) as redundant constraints; `q9_ord7_mom.py` reruns undecided order-7 cubes with them
(`CUBES=... MOM=1 FLAGCUTS=0 python3 q9_ord7_mom.py 37 56 21 SECONDS`; `MSET=1` adds the multiset tables of
`q9_ord7_mset.py`, `WORKERS`, `LIN` set solver options); `MOM=1` also works in `q9_biax2.py`. Logs: `pass5_x37_mom_*.log`,
`biax_mom_c0.log`, `biax_mom_c1.log`, `mset_test*.log`, `lin_test*.log`. Next: `python3 split_status.py 37` lists the 6
undecided cubes; run them with `MOM=1 FLAGCUTS=0` and a long limit (passes 6 and 7: `pass6_x37_*.log`, `pass7_x37_*.log`, 240-300 s).

v0.8, third block: the last six x = 37 order-7 cubes closed with other random seeds (`SEED=` in `q9_ord7_mom.py` and
`q9_biax2.py`), so x = 37 has no collineation of order 7. `SVALS=` in `q9_biax2.py` restricts the s-split values.
Logs: `pass8_x37_*.log`, `pass9_x37_*.log`, `biax_mom_x37_c*.log`.

v0.8, fourth block: biaxial x = 37 with moments and s-splits (`biax_mom_x37_c*.log`, `biax_status.py` summarises all
biaxial logs), `biax_axis_system2.py` (transversal mod-4 condition; no reduction for configuration 0),
`biax_mod4_validate.py`, `MOM=1` in `q9_strong.py`, `q9_c1_cubes.py` (`NH=` fixes n-hat) and `type4_2s.py`
(`SUBS=`, `FC=`, `SEED=`). Logs: `q9_strong_mom.log`, `c1_mom_test*.log`.

v0.8, fifth block: `biax_lottery.py` (restarts with fresh seeds), `biax_axis_check.py` (all 4725 axis solutions of configuration 0 pass), `SYM=` (CP-SAT symmetry_level) and `SYMB=1 SYMCAP=`
(lex-leader symmetry breaking with `strong_model(..., symperms=...)`) in `q9_biax2.py`; `symbreak_validate.py`.
Logs: `biax_mom_x37_c*_lot_*.log`, `biax_lottery_w*.out`, `biax_sym4_c0_s36.log`, `biax_symb_*.log`.

v0.9 (19 December): the paper's computer claims are now in a separate Section 8 ("Computational results" 8.1-8.4,
not used in the proofs; Table 1 marks the entries that depend on them). `cert/` contains a certificate kit: an exact
pseudo-Boolean (OPB) re-encoding of every subproblem behind those results (`cert/pbmodel.py`, `cert/instances.py`),
a driver for RoundingSat + VeriPB (`cert/run_certify.py`, `cert/summarize.py`, `cert/split_instance.py`), and tests
(`cert/validate.py`). See `cert/README.md`. No certificates have been produced yet.
