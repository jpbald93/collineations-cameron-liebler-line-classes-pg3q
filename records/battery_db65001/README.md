# Battery for commit db65001 (star class on `pg2`)

Report `report.md` (runall.sh clpg3qlean, 2026-12-21 13:41–13:58Z, non-fast, layers 1–9 in one pass).
HEAD db6500155bb0b3eec719080a6fdca79628487f60; Potentials.lean sha256 f46ce80a… (unchanged);
Model.lean sha256 88647bf6…; CLPG3Q.lean c533b6ed… (unchanged).

This is the battery on the r7 tree: `CLPG3Q/Model.lean` adds the star class `pg2Star P0 : CLData pg2`
of a point (lines through `P0`, `x = 1`, weights the indicator of `P0`), with `starChi`, `starW` and
the theorems `pg2Star_x`, `pg2Star_line`, `exists_star_class` (75 statements audited: 70 + 5).

Result: gate PASS (20 declarations), tamper 6/6, mutations **149/153 rejected**, 4 SURVIVED all
benign (the two helper `q1ne` mutants and `pg2Star_x` / `pg2Star_line` with the chosen point changed
from 0 to 1 — statements still true, proofs compile), 0 unattributed; contradiction probe 0 (43 ok,
32 no-hyp); layer 8 **7/75 certified** (`d4_dvd`, `d3_not_dvd_q1`, `exists_proj3`, `exists_class`,
`pg2Star_x`, `pg2Star_line`, `exists_star_class`), 62 unresolved, 6 stmt-invalid; ablation 19 needed,
0 unused; linter 0; inventory 30 notions, 7 has-bridge, 23 NO-BRIDGE (see `inventory.md`).

Clean-up note. Two preliminary passes of this battery on 2026-12-21 are superseded: 13:08–13:27Z on
the pre-amend commit 0fe5cd1, and 13:34–13:42Z on db65001, both with 8 parallel workers. The amended
commit db65001 renames the new theorem `exists_nontrivial_class` to `exists_star_class` (the witness
is `star(P)`, called a trivial class in the paper's terminology), and in both passes three Model.lean
mutants were killed by the kernel (exit 137) under memory pressure. The final pass ran with
WORKERS=2; the three mutants were re-run and rejected, and a stale duplicate of the `exists_proj3` /
`exists_class` records from the d4c9ac8 results file was dropped, so `results.jsonl` holds one record
per current file hash (314 records).
