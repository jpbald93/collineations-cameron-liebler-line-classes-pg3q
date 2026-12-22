# VERIFICATION — PaperCLPG3Q

Pinned revision: `PAPER.md` sha256 `622dfe04d55caf575ad411d0128c2dfd54b4ab1c4f7c075c39c49be8761d1353` (final revision r9: applies the full review of r8 `reviews/REVIEW_FULL_R8_ARGON.md` — "stabilising L" in the Theorem 1.3 Moreover sentence and the Section 6 setup, Theorem 6.4 stated for the lift with A^r = I with its block definitions, the Section 7.2 lead-in sentence, the Lemma 3.2 sum-of-two-squares criterion; the reviewer's lift/scaling point was declined as unnecessary for the lift with A^r = I (det A = 1), and its informational point answered; no Lean or numeric change; r8 applied the full review of r7 `reviews/REVIEW_FULL_R7_ASTRA.md` — the pattern identity [GMP18] cited in Sections 2 and 11, the order-7 rows tied to [B-aff], the scope of the certification qualified, and text corrections; r7 had added the star class `pg2Star` on `pg2` at the requester's pick after r6 — Lean commit `db65001`, full battery re-run; r6 was the `plane_convex` fix, the concrete PG(3, 2) model `Model.lean`, the battery on commit d4c9ac8 and the third reviewer family; r1 was reviewed in round 1 `476d2688f77cf7f6…`, r2 in the round-2 delta `dfefa93002cf849a…`, r3 was the first hand-back, r4 the layer-8 record; see `REVIEW_TRIAGE.md`); Lean tree at commit `db6500155bb0b3eec719080a6fdca79628487f60`,
Lean 4.25.0 with Mathlib v4.25.0 (`1ccd71f89cbbd82ae7d097723ce1722ca7b01c33`);
`CLPG3Q/Potentials.lean` sha256 `f46ce80ade135317868b334b98295cfd21b2c912b7455b8f141c81c5bdc42e9c`
(1 991 lines; 70 lemmas and theorems — 64 under `theorem`/`lemma` and 6 `@[simp]` lemmas — 13 definitions, two structures);
`CLPG3Q/Model.lean` sha256 `88647bf64c5b2d933f40d0152ed186f275666176306b4a34b971b421d032a3c7`
(137 lines: `pg2 : Proj3 2`, `pg2Empty : CLData pg2`, `pg2Star`, `starChi`, `starW`, `exists_proj3`, `exists_class`, `pg2Star_x`, `pg2Star_line`, `exists_star_class`).

## Lean (layers 1–9, battery on commit db65001: `records/battery_db65001/report.md`, `summary.md`, `verdict.txt`)

| check | result | record |
|---|---|---|
| `lake build CLPG3Q` | exit 0, 3 019 jobs | `records/battery_db65001/` |
| `gate.sh` | PASS (20 declarations of its REQUIRED list, standard axioms only; separate from the 75 audited statements) | `records/battery_db65001/` |
| `tests/tamper.sh` (six planted defects) | 6/6 rejected, tree restored | `records/battery_db65001/` |
| conclusion mutations (layer 4) | 153 mutants, 149 rejected, 4 SURVIVED, all benign: the two helper `q1ne` mutants (`((q : ℤ) + 1) ≠ 0` → `≠ 1` and `+ 2`; both remain true for q > 0 and the proofs compile) and two mutants of `pg2Star_x` and `pg2Star_line` changing the chosen point `0` to `1` (statements still true, proofs compile); 0 unattributed | `records/battery_db65001/` |
| contradiction probe (layer 5) | 0 contradictory hypothesis sets (75 statements audited: 43 probed ok, 32 without hypotheses) | `records/battery_db65001/` |
| hypothesis ablation (layer 6) | 19 needed, 0 unused, 0 skipped, controls compile | `records/battery_db65001/` |
| linter (layer 7) | 0 warnings in the library (2 files), 0 in `scratch/` | `records/battery_db65001/` |
| satisfiability (layer 8) | run in full on commit db65001 (75 statements): **7 certified** (`d4_dvd`, `d3_not_dvd_q1`, `exists_proj3`, `exists_class`, `pg2Star_x`, `pg2Star_line`, `exists_star_class`), 62 unresolved, 6 statement-invalid; see the paragraph below | `records/battery_db65001/summary.md`, `verdict.txt`; `records/layer8_notes.md` |
| bridge inventory (layer 9) | 30 notions, 7 with a defining or bridge lemma; 23 without: the 8 structure fields and definitions of the abstract model and the 15 definitions of `Model.lean` (`pg2`, `pg2Empty`, `starChi`, `starW`, `pg2Star` included) | `records/battery_db65001/` |

Axioms of every declaration: `[propext, Classical.choice, Quot.sound]` — nothing else, no `sorryAx`.

Vacuity defect and its repair. The structure `Proj3` as first stated (revisions r1–r4, commit ed193b6) was
uninhabited: its field `plane_convex` had no hypothesis `P ≠ Q`, and with P = Q it forces every line
through a point of a plane into that plane. The proof `proj3_false (q : ℕ) (S : Proj3 q) : False` is in
`records/proj3_vacuity.lean`. All conditional Lean results of those revisions were therefore vacuously
true, and the layer-8 pass of 2026-12-21 00:03Z (0 geometric statements certified) was the signal. In
commit d4c9ac8 the field carries `P ≠ Q` (the five uses in Potentials.lean already had distinct points)
and `CLPG3Q/Model.lean` exhibits `pg2 : Proj3 2` (15 points, 35 lines, 15 planes as bit-mask tables,
every field closed by `decide`), the empty class `pg2Empty : CLData pg2` and the star class
`pg2Star P0 : CLData pg2` of a point (`starChi P0 l = if pgOnLine P0 l then 1 else 0`, parameter
`x = 1`, weights `starW P0 P = if P = P0 then 1 else 0`, a trivial class with non-zero characteristic
function); `exists_proj3`, `exists_class` and `exists_star_class` record the inhabitancy and the
existence of an empty and of a non-empty class. Statements and proofs of Potentials.lean are otherwise
unchanged; the star class was added in commit db65001 (revision r7) and the battery was re-run on it
(numbers in the table).

Layer 8 (satisfiability) was run in full on commit db65001 (report `records/battery_db65001/report.md`,
2026-12-21 13:41–13:58Z; `qwen3:32b` witness proposals, 3 600 s budget; `records/layer8_notes.md`):
**7 of 75 certified, 62 unresolved, 6 statement-invalid**. Certified: the arithmetic lemmas `d4_dvd`
(witness r = 2, q = 1, x = 0) and `d3_not_dvd_q1` (witness r = 7, q = 2), and the closed statements
`exists_proj3`, `exists_class`, `pg2Star_x`, `pg2Star_line`, `exists_star_class` (trivial witnesses).
The other 62 statements are 51 hypothesis-free and 11 with hypotheses. For each of them the search
generates a closed existential statement — a witness for the integer parameters, or for the structure or
class where one occurs (57 of the 62 records cite `Inhabited (Proj3 …)`; a few, such as `flag_ineq_core`
and `homog_core`, quantify only over integers and a hypothesis) — and proposes no witness term, so they
remain unresolved — recorded as unresolved, never as a pass. The 6 statement-invalid records are the
harness-generated existential statements for the six declarations scoped by the section variable
`(D : CLData S)`, which are malformed (duplicated binder); they are not defects of the theorems. The namespace fix of the harness's deterministic tactic (derived during the layer-8 run on
commit ed193b6) is carried in the harness copy `lc_audit.py` (`records/lc_audit_layer8_namespace_fix.py`).
What the battery does not establish: layers 1–8 do not show that the Lean statements mean what the prose
says; layer 10 (definition bridges) has no separate module (the abstract model's fields are the paper's
notions, tied to its notation by defining lemmas); layer 11 (name/line anchors) is recorded in §10.1 of
the paper; layer 12 is the review record; layers 13–15 are below.

## Layer 13 — blind re-formalization

Record: `LAYER13_BLIND.md`; files `layer13/` (`blind_extract.txt` 770 words; leak check: no
multi-character declaration name, no Lean/Mathlib word, no token or URL; four hit classes are the single
letters `W`, `k`, `p`, `t`, ordinary variable names of the prose which are also names of local fields),
`reviews/BLIND_RESTATEMENT_ARGON.md` (raw; writer gemini-4-argon), `records/PaperCLPG3QBlind.lean`
(sha256 `f9e686bef95ab603…`; 12 statements `blind_1`–`blind_12`, type-check exit 0, 12 sorry warnings). The
12 statements restate Lemma 2.1, Proposition 2.2(a)–(e), Lemma 3.2 and Proposition 3.3 and have the same
conclusions as the corresponding Lean declarations. The difference is structural: the blind structure
takes k, t, n̂ as unconstrained fields (the defining relations appear only in comments), so its
statements of Proposition 2.2(b)–(e) state the formulas the potentials must satisfy rather than
consequences of their definitions, while the Lean module defines k, t and proves the defining equations. The
comparison is by inspection, not a compiled second file, and is timeboxed to this core.

## Checked computations

1. **Fresh identity checker** `checks/fresh_ids.py` (own GF arithmetic, own point/line/plane enumeration,
   no kit module imported). On the five stored classes of the certificate kit — PG(3, 3) x = 5, PG(3, 5)
   x = 10, 10 type (4), 12, 13 — and two complements: every identity of Lemma 2.1 and Proposition
   2.2(a)–(e) holds on every flag; the pencil identity holds on every line; Lemma 3.2 holds on every
   homogeneous line; Proposition 3.3's two inequalities hold on every flag, and equality holds exactly
   when a homogeneous line exists: the equality-flag counts are 10 on the PG(3, 3) x = 5 class and on its complement, 96 on the PG(3, 5) x = 10 class and 96 on the x = 10 type (4) class, 0 on x = 12, 26 on x = 13 and 26 on its complement (each matching the homogeneous count of that class; per-class lines in `records/fresh_ids_output.txt`); 0
   failures. Output `records/fresh_ids_output.txt`.
2. **Section 7 arithmetic** `checks/spotchecks.py`: type-(4) value lists for primes ≤ 53; prime orders of
   PGL(4, 7), PGL(4, 9); Section 7.1 exclusions; Section 7.2 order-41/5/2/13/7 case lists. Output
   `records/spotchecks.txt`.
3. **Precheck spot checks** (`records/precheck_spot.txt`): the three order-7 planar prechecks on cubes
   0–149 for x = 36 and x = 37 reproduce the shipped survivor lists exactly; the q = 17 two-sided pencil
   precheck on cube TA = (0,…,8,12,13) reproduces 136 of 19 448 survivors, pruned {'W': 18 700, 'range':
   612}.
4. **Certificate kit** (`records/cert_runs/`; per-instance sha256 and outcome in `receipt.tsv`): see the
   table in §10.3 of the paper. Verified UNSAT (RoundingSat proof checked by VeriPB): `q9_biax_x36` 2/2;
   `q13_x52` 4/13; `q13_torus` 3/8; `q9_ord7_x36` 40/9 438; `q9_ord7_x37` 28/9 438. Not certified:
   `q9_ord13` 4/4 TIMEOUT 3 600 s; `q9_c2_x37` 1/1 TIMEOUT 3 600 s; `q13_x52` 8 TIMEOUT 180 s + 1 not
   reached; `q13_torus` 5/8 not verified (run stopped, not timeouts); `q17_x85_1s` 0/98 — one probe
   instance tried, TIMEOUT 90 s, 97 untried (`records/cert_runs/probes.log`; no receipt). The kit's two
   second-stage q = 17 families `q17_x85_2s` (19 448) and `q17_x85_2s_solver` (136) were generated by the
   kit but not run for certificates (one probe of the latter: UNSAT 3 s, no certificate). Kit
   fix recorded: OPB header rewritten to the new format `#variable= N #constraint= 2M #equal= 0
   intsize= 64` (equalities count twice), tested on a small instance and verified.
5. **Splitting experiment** (`checks/split_certify.py`): a split of one order-13 instance on its first
   line-orbit variable closed one half immediately (UNSAT, 0 s) and left the other half hard (>180 s);
   no complete split tree was obtained. Solver-option trials (`--lp=0`, `--prop-counting=0`,
   `--luby-mult=1000`, `--vsids-var=0.8`) did not speed up a hard order-7 cube.

## Not re-run

The CP-SAT searches behind Section 8 (the shipped logs are in `supplement_search/`); the symbolic algebra
checks of §8.3; the exhaustive searches of Theorems 4.3/4.5 beyond the spot checks.

## Layers 14 and 15 (2026-12-22)

Run on the final r9 text (`PAPER.md` sha256 `622dfe04…`). `LAYER14.md` is the restatement audit: every
numbered statement (Theorems 1.1–1.3, Lemmas 2.1, 3.2, 3.5, 5.1, 5.3, 6.1; Propositions 2.2(a)–(e),
3.3; Corollaries 4.6, 6.6; Theorems 4.1–4.3, 4.5, 5.2, 5.4, 6.2–6.5; Remarks 2.3, 3.4, 4.4, 4.7, 5.5;
Definition 3.1; §7.1–7.2 and Table 1; Computational results 8.1–8.4; §8.3) against its Lean declaration
(`s_eq`, `W_eq`, `pot_*`, `moment_*`, `pencil_identity`, `homog_equation`, `flag_ineq`, `transversal_count`,
`d4_dvd`, `d3_not_dvd_q1`, `fixed_pencil`, `biaxial_*`, `Model.lean`), the prose proof, the cited source or
the deposited check, with the arithmetic recomputed (type-(4) list for primes ≤ 41, §7.1–7.2 residues and
case lists, Lemma 5.4 discriminants, subproblem counts, equality-flag counts). `LAYER15_CLAIMS.md` is the
claim-by-claim table from `GATE.md` (REFRAME, 44 rows: 34 `NONE-FOUND`, 8 `EXISTS-PARTIAL`, 2
`EXISTS-FULL` — Remark 2.3 [GM14], §7.1 [B7a]/[B7c]; the pattern identity [GMP18, Prop. 2.2(d)] cited in
the post-gate addendum). No mathematical finding; the Lean tree and the paper text are unchanged (the
frozen §10 text names layers 1–9 and 10–13; adding 14–15 there would be a text edit and a PDF rebuild).
