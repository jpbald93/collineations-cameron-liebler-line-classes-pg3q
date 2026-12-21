# leancheck — clpg3qlean (2026-12-21 01:34 UTC)

- path: /home/user/clpg3qlean
- HEAD: d4c9ac8b7af847e1f634e8ce386c95b42715e1c9
- uncommitted entries: 0

## Layers 1-2 — gate and tamper
```
PASS (20 declarations, standard axioms only)
ok flag_ineq_bound rejected
ok moment_plane_value rejected
ok moment_point_value rejected
ok transversal_value rejected
ok d4_conclusion rejected
ok d3_conclusion rejected
ALL 6 TAMPERING TESTS REJECTED
```
## Layers 4,5,8 — mutations, contradiction probe, satisfiability
# Lean statement audit (compute host)

Generated 2026-12-21 02:55 UTC

## TOTAL (per repo, duplicates counted in each repo)
{"thm": 72, "mut": 143, "killed": 141, "surv": 2, "tout": 0, "contra": 0, "sat": 2, "unres": 70, "nohyp": 0, "invalid": 0}

Baseline failures (files skipped): 0

## clpg3qlean
- theorems: 72
- step 1 mutants: 143 | killed 141 | killed-timeout 0 | SURVIVED 2 | unattributed 0
- step 2a contradiction probe: CONTRADICTORY 0 | ok 43 | no-hyp 29 | invalid 0 | timeout 0
- step 2b satisfiable: CERTIFIED 2 | unresolved 64 | stmt-invalid 6 | llm-error 0
- step 2b+ satisfiable by linked hand-written witness (separate from CERTIFIED): 0 [0 of them not certified by step 2b] | rejected claims 0
  - SURVIVED detail: own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]
  - SURVIVOR `q1ne` [lit0->1@17]: `((q : ℤ) + 1) ≠ 0` -> `((q : ℤ) + 1) ≠ 1`
  - SURVIVED detail: own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]
  - SURVIVOR `q1ne` [lit1->2@12]: `((q : ℤ) + 1) ≠ 0` -> `((q : ℤ) + 2) ≠ 0`
  - needs manual satisfiability check: `mem_linesThrough` (unresolved)
  - needs manual satisfiability check: `mem_ptsOn` (unresolved)
  - needs manual satisfiability check: `mem_linesIn` (unresolved)
  - needs manual satisfiability check: `mem_ptsIn` (unresolved)
  - needs manual satisfiability check: `mem_planesThrough` (unresolved)
  - needs manual satisfiability check: `mem_flagLines` (unresolved)
  - needs manual satisfiability check: `card_ptsOn` (unresolved)
  - needs manual satisfiability check: `card_linesThrough` (unresolved)
  - needs manual satisfiability check: `card_linesIn` (unresolved)
  - needs manual satisfiability check: `card_ptsIn` (unresolved)
  - needs manual satisfiability check: `card_planesThrough` (unresolved)
  - needs manual satisfiability check: `card_planesOf` (unresolved)
  - needs manual satisfiability check: `card_flagLines` (unresolved)
  - needs manual satisfiability check: `card_flagLines'` (unresolved)
  - needs manual satisfiability check: `sum_lines_pts` (unresolved)
  - needs manual satisfiability check: `sum_chi_cast_linesThrough` (stmt-invalid)
  - needs manual satisfiability check: `card_lines_through_both` (unresolved)
  - needs manual satisfiability check: `s_eq` (stmt-invalid)
  - needs manual satisfiability check: `W_eq` (stmt-invalid)
  - needs manual satisfiability check: `w_eq` (stmt-invalid)
  - needs manual satisfiability check: `flag_formula` (stmt-invalid)
  - needs manual satisfiability check: `sum_s_ptsOn` (stmt-invalid)
  - needs manual satisfiability check: `q1ne` (unresolved)
  - needs manual satisfiability check: `n_eq` (unresolved)
  - needs manual satisfiability check: `w_plane_sum` (unresolved)
  - needs manual satisfiability check: `sum_s_ptsIn` (unresolved)
  - needs manual satisfiability check: `sum_n_planesOf` (unresolved)
  - needs manual satisfiability check: `card_planes_both` (unresolved)
  - needs manual satisfiability check: `sum_n_planesThrough` (unresolved)
  - needs manual satisfiability check: `dvd_of_flag` (unresolved)
  - needs manual satisfiability check: `dvd_n_sub_nh` (unresolved)
  - needs manual satisfiability check: `n_dvd_sub` (unresolved)
  - needs manual satisfiability check: `dvd_s_add_nh` (unresolved)
  - needs manual satisfiability check: `k_spec` (unresolved)
  - needs manual satisfiability check: `t_spec` (unresolved)
  - needs manual satisfiability check: `pot_flag` (unresolved)
  - needs manual satisfiability check: `pot_line_k` (unresolved)
  - needs manual satisfiability check: `pot_line_t` (unresolved)
  - needs manual satisfiability check: `pot_plane_k` (unresolved)
  - needs manual satisfiability check: `pot_point_t` (unresolved)
  - needs manual satisfiability check: `sum_planes_pts` (unresolved)
  - needs manual satisfiability check: `sum_swap_flags` (unresolved)
  - needs manual satisfiability check: `sum_ptsOn_p` (unresolved)
  - needs manual satisfiability check: `chi_sq` (unresolved)
  - needs manual satisfiability check: `moment_plane_p` (unresolved)
  - needs manual satisfiability check: `moment_plane` (unresolved)
  - needs manual satisfiability check: `sum_swap_flags_pt` (unresolved)
  - needs manual satisfiability check: `card_planes_two_lines` (unresolved)
  - needs manual satisfiability check: `sum_planesThrough_p` (unresolved)
  - needs manual satisfiability check: `moment_point_p` (unresolved)
  - needs manual satisfiability check: `moment_point` (unresolved)
  - needs manual satisfiability check: `sum_lines_pts_mixed` (unresolved)
  - needs manual satisfiability check: `sum_swap_lines` (unresolved)
  - needs manual satisfiability check: `sum_w_sq` (unresolved)
  - needs manual satisfiability check: `p_w` (unresolved)
  - needs manual satisfiability check: `n_eq_w_sq` (unresolved)
  - needs manual satisfiability check: `card_planesThrough_pt` (unresolved)
  - needs manual satisfiability check: `pencil_identity'` (unresolved)
  - needs manual satisfiability check: `pencil_identity` (unresolved)
  - needs manual satisfiability check: `flag_ineq_core` (unresolved)
  - needs manual satisfiability check: `flag_ineq_core'` (unresolved)
  - needs manual satisfiability check: `homog_core` (unresolved)
  - needs manual satisfiability check: `homog_core'` (unresolved)
  - needs manual satisfiability check: `cs_erase` (unresolved)
  - needs manual satisfiability check: `flag_ineq` (unresolved)
  - needs manual satisfiability check: `flag_ineq'` (unresolved)
  - needs manual satisfiability check: `homog_equation` (unresolved)
  - needs manual satisfiability check: `transversal_count` (unresolved)
  - needs manual satisfiability check: `d4_dvd` (unresolved)
  - needs manual satisfiability check: `d3_not_dvd_q1` (unresolved)
  - no mutants generated (manual look): d4_dvd, exists_class, exists_proj3, mem_flagLines, mem_linesIn, mem_linesThrough, mem_planesThrough, mem_ptsIn, mem_ptsOn

## Layers 6,9 — hypothesis ablation and bridge inventory
# gap checks (ablation + bridge inventory)

## hypothesis ablation
jobs 19 | UNUSED 0 | NEEDED 19 | SKIP 0 | timeout 0 | bad-control decls 0


see inventory.md for the definition table
## Layer 7 — unused-variable linter
linter (library): 0 warnings in 2 files
linter (scratch): 0 warnings in 0 files

## Verdict
| check | result |
|---|---|
| gate (layer 1) | PASS (20 declarations, standard axioms only) |
| tamper (layer 2) | 6/6 planted defects rejected, ALL TAMPERING TESTS REJECTED |
| baseline build | 3 of 3 files ok |
| conclusion mutations (layer 4) | **282/286 rejected** (282 by error, 0 by timeout/heartbeat); 4 SURVIVED, 0 unattributed |
| contradiction probe (layer 5) | 0 contradictory, 86 probed ok — no-hyp 56 |
| satisfiability (layer 8) | 4/142 certified [2 with hypotheses, 0 hypothesis-free binders, 2 closed], 126 unresolved, 12 stmt-invalid |
| satisfiability by linked hand-written witness (layer 8b, separate) | 0 theorems linked (0 not certified by layer 8); 0 rejected claims; layer 8 + 8b: 4/142 credited, 138 unresolved |
| hypothesis ablation (layer 6) | 19 needed, **0 unused**, 0 skipped, 0 timeout; bad controls 0 |
| linter, library (layer 7) | 0 warnings in 2 files |
| linter, scratch (layer 7) | 0 warnings in 0 files |
| bridge inventory (layer 9) | 27 notions, 7 has-bridge, 20 NO-BRIDGE (see inventory.md) |

mutation survivors (classify by hand): `q1ne` [lit1->2@12] own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]; `q1ne` [lit0->1@17] own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]; `q1ne` [lit0->1@17] own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]; `q1ne` [lit1->2@12] own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]

satisfiability not certified (recorded as unresolved, not success): `mem_ptsOn` (unresolved), `mem_linesThrough` (unresolved), `mem_linesIn` (unresolved), `mem_ptsIn` (unresolved), `mem_planesThrough` (unresolved), `mem_flagLines` (unresolved), `card_ptsOn` (unresolved), `card_linesThrough` (unresolved), `card_linesIn` (unresolved), `card_ptsIn` (unresolved), `card_planesThrough` (unresolved), `card_planesOf` (unresolved), `card_flagLines` (unresolved), `card_flagLines'` (unresolved), `sum_lines_pts` (unresolved), `card_lines_through_both` (unresolved), `sum_chi_cast_linesThrough` (stmt-invalid), `s_eq` (stmt-invalid), `W_eq` (stmt-invalid), `w_eq` (stmt-invalid), `flag_formula` (stmt-invalid), `sum_s_ptsOn` (stmt-invalid), `q1ne` (unresolved), `n_eq` (unresolved), `w_plane_sum` (unresolved), `sum_s_ptsIn` (unresolved), `sum_n_planesOf` (unresolved), `card_planes_both` (unresolved), `sum_n_planesThrough` (unresolved), `dvd_of_flag` (unresolved)
LEANCHECK DONE Mon Dec 21 03:04:43 AM UTC 2026
