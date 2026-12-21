# leancheck — clpg3qlean (2026-12-20 23:27 UTC)

- path: /home/user/clpg3qlean
- HEAD: ed193b6c07d1263549f68af5371de9f21553786c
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

Generated 2026-12-20 23:34 UTC

## TOTAL (per repo, duplicates counted in each repo)
{"thm": 70, "mut": 143, "killed": 141, "surv": 2, "tout": 0, "contra": 0, "sat": 0, "unres": 0, "nohyp": 0, "invalid": 0}

Baseline failures (files skipped): 0

## clpg3qlean
- theorems: 70
- step 1 mutants: 143 | killed 141 | killed-timeout 0 | SURVIVED 2 | unattributed 0
- step 2a contradiction probe: CONTRADICTORY 0 | ok 43 | no-hyp 27 | invalid 0 | timeout 0
- step 2b satisfiable: CERTIFIED 0 | unresolved 0 | stmt-invalid 0 | llm-error 0
- step 2b+ satisfiable by linked hand-written witness (separate from CERTIFIED): 0 [0 of them not certified by step 2b] | rejected claims 0
  - SURVIVED detail: own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]
  - SURVIVOR `q1ne` [lit1->2@12]: `((q : ℤ) + 1) ≠ 0` -> `((q : ℤ) + 2) ≠ 0`
  - SURVIVED detail: own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]
  - SURVIVOR `q1ne` [lit0->1@17]: `((q : ℤ) + 1) ≠ 0` -> `((q : ℤ) + 1) ≠ 1`
  - no mutants generated (manual look): d4_dvd, mem_flagLines, mem_linesIn, mem_linesThrough, mem_planesThrough, mem_ptsIn, mem_ptsOn

## Layers 6,9 — hypothesis ablation and bridge inventory
# gap checks (ablation + bridge inventory)

## hypothesis ablation
jobs 19 | UNUSED 0 | NEEDED 19 | SKIP 0 | timeout 0 | bad-control decls 0


see inventory.md for the definition table
## Layer 7 — unused-variable linter
linter (library): 0 warnings in 1 files
linter (scratch): 0 warnings in 0 files

## Verdict
| check | result |
|---|---|
| gate (layer 1) | PASS (20 declarations, standard axioms only) |
| tamper (layer 2) | 6/6 planted defects rejected, ALL TAMPERING TESTS REJECTED |
| baseline build | 1 of 1 files ok |
| conclusion mutations (layer 4) | **141/143 rejected** (141 by error, 0 by timeout/heartbeat); 2 SURVIVED, 0 unattributed |
| contradiction probe (layer 5) | 0 contradictory, 43 probed ok — no-hyp 27 |
| satisfiability (layer 8) | 0/0 certified [0 with hypotheses, 0 hypothesis-free binders, 0 closed], 0 unresolved, 0 stmt-invalid |
| satisfiability by linked hand-written witness (layer 8b, separate) | 0 theorems linked (0 not certified by layer 8); 0 rejected claims; layer 8 + 8b: 0/0 credited, 0 unresolved |
| hypothesis ablation (layer 6) | 19 needed, **0 unused**, 0 skipped, 0 timeout; bad controls 0 |
| linter, library (layer 7) | 0 warnings in 1 files |
| linter, scratch (layer 7) | 0 warnings in 0 files |
| bridge inventory (layer 9) | 15 notions, 7 has-bridge, 8 NO-BRIDGE (see inventory.md) |

mutation survivors (classify by hand): `q1ne` [lit1->2@12] own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]; `q1ne` [lit0->1@17] own proof compiled; downstream errors at lines [720, 730, 758, 780, 810]
LEANCHECK DONE Sun Dec 20 11:41:13 PM UTC 2026
