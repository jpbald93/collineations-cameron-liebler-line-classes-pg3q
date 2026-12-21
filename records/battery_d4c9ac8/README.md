# Battery for commit d4c9ac8 (plane_convex fix + Model.lean)

Report `report.md` (runall.sh clpg3qlean, 2026-12-21 01:34–03:04Z, non-fast, layer 8 in the same pass).
HEAD d4c9ac8b7af847e1f634e8ce386c95b42715e1c9; Potentials.lean sha256 f46ce80a…; Model.lean sha256 c300ac54…; CLPG3Q.lean c533b6ed….

Layer-8 note: in the runall report the layer-8 table comes from the first pass of that run (2/72 certified:
the two new closed theorems; 64 unresolved, 6 stmt-invalid). In that pass the two arithmetic lemmas
(`d4_dvd`, `d3_not_dvd_q1`) were cut off by the 3 600 s wall-clock budget before their model-witness
attempts. `layer8_retry.log` is the targeted repetition of just those two jobs with a fresh budget
(03:06–03:08Z; old-file records archived out of `results.jsonl`): `d4_dvd` certified at attempt 1,
`d3_not_dvd_q1` at attempt 2. Final per-repo numbers are in `summary.md` and `verdict.txt`
(4/72 certified [2 with hypotheses, 2 closed], 62 unresolved, 6 stmt-invalid), and
`results.jsonl` is the final audit file (295 records).
