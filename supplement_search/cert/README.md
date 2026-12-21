# Certificates for the computer claims

The paper's computer results (Section 8, Computational results 8.1–8.4) were obtained with CP-SAT, which reports infeasibility but gives no
certificate. This folder re-encodes every subproblem behind those claims as a 0-1 linear (pseudo-Boolean) feasibility
problem in OPB format. A proof-logging PB solver, RoundingSat, can then refute each one, and the independent checker
VeriPB can verify each refutation. Every instance should be unsatisfiable.

**Status.** I could not run RoundingSat or VeriPB in the workspace where this kit was written. What *has* been done is
listed under "Validation" below. Before the paper says "certified", run the kit on your own machine and record the
outcome with `summarize.py`.

## What is certified

The case analysis that reduces each claim to these subproblems is proved by hand in the paper: the lists of Theorems B
and C, Theorem u4, the transversal lemma for biaxial involutions, and the symmetry reductions under the normaliser.
The certificates cover only the infeasibility of each subproblem.

| family | claim | instances |
|---|---|---|
| `q9_ord13` | PG(3,9), order 13, x = 36, 37 (the 4 cases of Theorem B) | 4 |
| `q9_c2_x37` | PG(3,9), order 5 of type (C2), x = 37 | 1 |
| `q9_biax_x36` | PG(3,9), biaxial involution, x = 36 (2 configurations) | 2 |
| `q9_ord7_x36` | PG(3,9), order 7, x = 36, case (70,56), all subproblems | 9438 |
| `q9_ord7_x37` | PG(3,9), order 7, x = 37, case (56,21), all subproblems | 9438 |
| `q13_x52` | PG(3,13), type (4), x = 52, (s,n) = (130,104) | 13 |
| `q13_torus` | PG(3,13), x = 52, 65, ⟨g⟩ with a torus element of order 3, 4, 6, 12 | 8 |
| `q17_x85_1s` | PG(3,17), type (4), x = 85, (s,n) = (204,187), one-sided | 98 |
| `q17_x85_2s` | the same, one-sided cube 12 split two-sided (all choices) | 19448 |
| `q17_x85_2s_solver` | the 136 of these that survived the pencil checks | 136 |

By computational result of the paper:

| result | families |
|---|---|
| 8.1 | `q9_ord13`, `q9_c2_x37`, `q9_biax_x36` |
| 8.2 | `q9_ord7_x36`, `q9_ord7_x37` |
| 8.3 | `q13_x52`, `q17_x85_1s` with `q17_x85_2s` (or `q17_x85_2s_solver`) |
| 8.4 | `q13_torus` |

For PG(3,9) order 7, certifying all 9438 instances of a case makes the claim independent of the planar prechecks of
Section 7. For x = 85, certifying the 97 one-sided cubes other than cube 12 together with all of `q17_x85_2s` makes the
claim independent of the pencil checks. If you certify only `q17_x85_2s_solver`, the claim still relies on those
checks, which are exact integer arithmetic (`type4_2s.py`). The dual cases follow by duality.

## The model (`pbmodel.py`)

- **Pure model.** One 0-1 variable per orbit of lines under the cyclic group. The numbers s_P and n_H are written in
  binary for one point and one plane per orbit. For every flag (P, H) with P an orbit representative, Penttila's
  condition is imposed: s_P + n_H − (q+1)·|pencil(P,H) ∩ L| = x. This is equivalent to the definition of a
  Cameron–Liebler class with parameter x.
- **Extended model (the default).** The pure model plus the potentials of Proposition 2.2 as one-hot variables:
  n̂, k_P and t_H. It adds
  - the relations s = x − n̂ + (q+1)k, n = n̂ + (q+1)t and pencil = k + t (Prop. 2.2(a));
  - the line sums (Prop. 2.2(b));
  - the plane and point second moments (Prop. 2.2(c),(d));
  - the pencil identity (Prop. 2.2(e));
  - the total line count.

  All of these are linear in the one-hot variables. Every class satisfies them, so refuting the extended instance
  still shows that no class exists. Set `CERT_MODEL=pure` to use the pure model.

## Validation done so far

`python3 cert/validate.py quick` checks the following (all pass):

- The stored classes in PG(3,3) (x = 5) and PG(3,5) (x = 10, 12, 13) satisfy every constraint of both models, with
  the trivial group.
- Removing one line from a class violates the pure model.
- The PG(3,5) class with x = 10 that admits an element of type (4) satisfies its own subproblem in the extended
  model, and violates the same subproblem with one orbit flipped.
- CP-SAT finds that subproblem feasible.
- In PG(3,9), star(P0) (x = 1) and star(P0) ∪ line(H0) (x = 2) satisfy the extended order-7 model, and fail it with
  the wrong x.
- For a group with two generators (⟨g, torus⟩ in PG(3,5), x = 10 and 13), the OPB model and the original CP-SAT model
  agree: both feasible for x = 10 and both infeasible for x = 13.

As a sanity check only, CP-SAT was also run on sample instances:

| instance | extended model | pure model |
|---|---|---|
| `q9_c2_x37` | infeasible, 5 s | undecided, 600 s |
| `q9_ord7_x37` cube 0 | infeasible, 2 s | — |
| `q9_biax_x36` configuration 0 | — | infeasible, 3 s |
| `q9_ord13`, x = 37 and x = 36 cases | undecided, 280 s | undecided, 600 s |
| `q13_x52` cube 0 | infeasible, 11 s | — |
| first instance of `q17_x85_2s_solver` | infeasible, 43 s | — |

The original searches used a stronger CP-SAT model and closed the `q9_ord13` cases in 47–69 s. So some instances may
need long runs, or splitting (below).

## How to run

1. **Install the tools.**
   - RoundingSat with proof logging: <https://gitlab.com/MIAOresearch/software/roundingsat>. It is built with CMake;
     follow its README.
   - VeriPB: <https://gitlab.com/MIAOresearch/software/VeriPB>.
   - RoundingSat is run as `roundingsat instance.opb --proof-log=proof` and the proof is checked with
     `veripb instance.opb proof`. Use matching versions: RoundingSat has been reported to write version 2.0 proof logs,
     so use a VeriPB release that reads them. The versions archived with Koops et al., "Practically Feasible Proof
     Logging for Pseudo-Boolean Optimization" (CP 2025), work together.
2. **Test the kit without these tools:** `python3 cert/validate.py quick`
3. **Try a small family first:**
   `JOBS=2 TIMEOUT=3600 python3 cert/run_certify.py q9_biax_x36`
4. **Run the rest** (resumable; adjust JOBS and TIMEOUT):
   ```
   JOBS=16 TIMEOUT=36000 python3 cert/run_certify.py q9_ord13
   JOBS=16 TIMEOUT=36000 python3 cert/run_certify.py q9_c2_x37
   JOBS=16 TIMEOUT=36000 python3 cert/run_certify.py q13_x52
   JOBS=16 TIMEOUT=36000 python3 cert/run_certify.py q13_torus
   JOBS=16 TIMEOUT=36000 python3 cert/run_certify.py q9_ord7_x37      # 9438 instances
   JOBS=16 TIMEOUT=36000 python3 cert/run_certify.py q9_ord7_x36      # 9438 instances
   JOBS=16 TIMEOUT=36000 python3 cert/run_certify.py q17_x85_1s
   JOBS=16 TIMEOUT=36000 python3 cert/run_certify.py q17_x85_2s       # 19448 instances (or q17_x85_2s_solver)
   python3 cert/summarize.py
   ```
   A `START END` pair after the family name runs part of a family, for example on several machines.
5. **Split stubborn instances.** If an instance times out, split it on one variable with
   `python3 cert/split_instance.py FILE.opb VAR` and certify both halves. The instance is unsatisfiable if both
   halves are. Good split variables are line-orbit variables (x1 …): the first variables of the file.

**Paths.** By default `run_certify.py` looks for the commands `roundingsat` and `veripb`. Set `ROUNDINGSAT=...` and
`VERIPB=...` otherwise.

**Disk use.** Files are written to `cert_runs/FAMILY/`. At most 2×JOBS instances are on disk at once, and an
instance's files are deleted once it is verified (set `KEEP=1` to keep them). Instance sizes:

| field | size per instance |
|---|---|
| q = 9 | about 5–43 MB |
| q = 13 | about 47 MB |
| q = 17 | about 180 MB |

**Results.** Each run appends to `cert_runs/FAMILY/results.tsv`, with columns instance, solver status, check, seconds.
The check is `VERIFIED`, `VERIFY_FAILED` or `NOT_CHECKED`. `summarize.py` reports, per family, how many instances are
verified and lists the rest. A `SATISFIABLE` result would contradict the paper; investigate it before anything else.

## Reporting in the paper

Once every instance of a family is `VERIFIED`, the corresponding computational result in Section 8 can be marked
"certified (RoundingSat x.y with VeriPB z.w proofs)".
