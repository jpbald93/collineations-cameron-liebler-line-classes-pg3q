# Layer 8 (satisfiability) — run record, 2026-12-21

Harness: own copy `~/clpg3q/leancheck/lc_audit.py`, derived into `~/clpg3q/lc_mod/lc_mod.py` by
`mkmod.py clpg3qlean` (no `--fast`), run on the compute host 2026-12-21 00:03–01:16Z. Repo `clpg3qlean` at commit
ed193b6c07d1263549f68af5371de9f21553786c (unchanged; Potentials.lean sha256 2dcb377d…).
Model for witness proposals: `qwen3:32b` (local ollama), TRIES 3, SAT_BUDGET 3600 s, WORKERS 8.

Result (70 statements): SAT-CERTIFIED 2 | unresolved 62 | stmt-invalid 6 | llm-error 0.
Certified: `d4_dvd` (witness r = 2, q = 1, x = 0; model-witness, attempt 1) and
`d3_not_dvd_q1` (witness r = 7, q = 2; model-witness, attempt 2). Both are pure arithmetic; hypotheses
discharged by decide / norm_num.
Unresolved (62): 51 hypothesis-free, 11 with hypotheses. 57 records cite `Inhabited (Proj3 …)` in the
failed validations; 16 jobs (first run) ended at the wall-clock budget. All unresolved statements
quantify over the abstract `(S : Proj3 q)` structure (also `q1ne`, whose existential context includes
S), which the module does not inhabit.
stmt-invalid (6): `sum_chi_cast_linesThrough`, `s_eq`, `W_eq`, `w_eq`, `flag_formula`, `sum_s_ptsOn`;
the harness-generated `∃` statement was malformed (`(S) (S : Proj3 q)` duplicated binder) for
declarations scoped by the section variable `(D : CLData S)`.
layer 8b: 0 linked witnesses.

Logs: `battery_layer8.log` (first run, 0 certified, full 3 600 s), `battery_layer8_final.log`
(targeted re-run of the two arithmetic statements after the auto-tactic namespace fix, 01:14–01:16Z),
`battery_layer8_summary.md` (final summary), `verdict_clpg3qlean_with_layer8.txt`,
`battery_results_with_layer8.jsonl` (all 215 audit records + 70 sat records, final).

Harness patch (only the working copy `lc_mod.py`; `lc_audit.py`, `mkmod.py` and the Lean sources are
untouched): in `auto_tac`, local `def`/`abbrev` names were passed to `norm_num`/`simp` bare; at the end
of the module (namespace `CLPG3Q.Proj3.CLData`) bare names of the outer namespace (e.g. `ptsOn`) are
not in scope, so every deterministic tactic failed with `Unknown identifier ptsOn` and the model's
"auto" choice could never succeed. The patch tracks `namespace`/`end` and passes `_root_.<ns>.<name>`.
Patched module: `lc_mod_layer8_namespace_fix.py` (sha256 02e935e5…). First run without the fix: 0/70
certified. The pinned module under audit does not change.

## Second run: commit d4c9ac8 (after the plane_convex fix and Model.lean), 2026-12-21

Battery runall.sh (non-fast) on commit d4c9ac8b7af847e1f634e8ce386c95b42715e1c9, 01:34–03:04Z; the
harness copy `lc_audit.py` now carries the namespace fix (records/lc_audit_layer8_namespace_fix.py).
Report `records/battery_d4c9ac8/report.md`; first-pass layer 8: 2/72 certified (the two new closed
theorems `exists_proj3`, `exists_class`), 64 unresolved, 6 stmt-invalid; the two arithmetic lemmas were
cut off by the 3 600 s budget before their model-witness attempts. Targeted repetition of just those
two jobs with a fresh budget (03:06–03:08Z, old-file records archived out of results.jsonl,
`layer8_retry.log`): `d4_dvd` certified at attempt 1 (r = 2, q = 1, x = 0), `d3_not_dvd_q1` at attempt 2
(r = 7, q = 2). Final (summary.md, verdict.txt, results.jsonl in the same folder):
**4 of 72 certified** [2 with hypotheses, 2 closed], 62 unresolved (51 hypothesis-free, 11 with
hypotheses), 6 stmt-invalid (same six declarations as before: duplicated binder from the section
variable `D : CLData S`), 0 contradictory. Unresolved statements still ask for a witness term of the
abstract structure `Proj3 q`; it is now inhabited by `pg2` (Model.lean), but the generated existential is
closed and the search proposes no term for the structure — recorded unresolved, not a pass.

## Third run: commit db65001 (star class on `pg2`), 2026-12-21

Battery runall.sh (non-fast) on commit db6500155bb0b3eec719080a6fdca79628487f60, 2026-12-21
13:41–13:58Z (final pass, WORKERS=2 after exit-137 OOM kills of three Model.lean mutants at 8 workers).
Report `records/battery_db65001/report.md`; `summary.md`, `verdict.txt`, `results.jsonl` in the same
folder. 75 statements (70 in Potentials.lean, 5 in Model.lean: `exists_proj3`, `exists_class`,
`pg2Star_x`, `pg2Star_line`, `exists_star_class`).

Layer 8: **7 of 75 certified** — `d4_dvd`, `d3_not_dvd_q1` (as before), `exists_proj3`,
`exists_class`, and the three new closed statements `pg2Star_x`, `pg2Star_line`, `exists_star_class`;
62 unresolved (51 hypothesis-free, 11 with hypotheses), 6 stmt-invalid (the same six declarations as
before: duplicated binder from the section variable `D : CLData S`), 0 contradictory, 0 llm-error.
Unresolved statements still ask for a witness term of the abstract structure `Proj3 q`; the search
generates a closed existential and proposes no term for the structure — recorded unresolved, not a
pass. Mutation: 153 mutants, 149 rejected, 4 SURVIVED all benign (two `q1ne` helper mutants; two
mutants of `pg2Star_x` / `pg2Star_line` changing the chosen point 0 to 1, which leaves the statements
true), 0 unattributed. Ablation 19 needed, 0 unused; linter 0 warnings; inventory 30 notions, 7
has-bridge, 23 NO-BRIDGE.
