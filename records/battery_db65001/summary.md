# Lean statement audit (compute host)

Generated 2026-12-21 13:48 UTC

## TOTAL (per repo, duplicates counted in each repo)
{"thm": 75, "mut": 153, "killed": 149, "surv": 4, "tout": 0, "contra": 0, "sat": 7, "unres": 68, "nohyp": 0, "invalid": 0}

Baseline failures (files skipped): 0

## clpg3qlean
- theorems: 75
- step 1 mutants: 153 | killed 149 | killed-timeout 0 | SURVIVED 4 | unattributed 0
- step 2a contradiction probe: CONTRADICTORY 0 | ok 43 | no-hyp 32 | invalid 0 | timeout 0
- step 2b satisfiable: CERTIFIED 7 | unresolved 62 | stmt-invalid 6 | llm-error 0
- step 2b+ satisfiable by linked hand-written witness (separate from CERTIFIED): 0 [0 of them not certified by step 2b] | rejected claims 0
  - SURVIVED detail: own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]
  - SURVIVOR `q1ne` [lit0->1@17]: `((q : ℤ) + 1) ≠ 0` -> `((q : ℤ) + 1) ≠ 1`
  - SURVIVED detail: own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]
  - SURVIVOR `q1ne` [lit1->2@12]: `((q : ℤ) + 1) ≠ 0` -> `((q : ℤ) + 2) ≠ 0`
  - SURVIVED detail: 
  - SURVIVOR `pg2Star_x` [lit0->1@10]: `(pg2Star 0).x = 1` -> `(pg2Star 1).x = 1`
  - SURVIVED detail: 
  - SURVIVOR `pg2Star_line` [lit0->1@23]: `∃ l : Line2, (pg2Star 0).chi l = 1` -> `∃ l : Line2, (pg2Star 1).chi l = 1`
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
  - no mutants generated (manual look): d4_dvd, exists_class, exists_proj3, mem_flagLines, mem_linesIn, mem_linesThrough, mem_planesThrough, mem_ptsIn, mem_ptsOn

