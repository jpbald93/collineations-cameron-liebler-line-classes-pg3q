# LAYER13_BLIND — PaperCLPG3Q, timeboxed to the formalised core

Run on 2026-12-20 (23:02–23:06Z).

## Stage 1 — blind text and leak check

`layer13/blind_extract.txt` (770 words): the definitions of Section 2 (Cameron–Liebler class, chi, s_P,
n_pi, p(P, pi), N0, the row-space weights), Lemma 2.1 with its proof, the definition of n_hat and the
potentials k_P, t_pi, Proposition 2.2(a)–(e) with its proof, Definition 3.1 (homogeneous line), Lemma 3.2
and Proposition 3.3 (statements), with every Lean name, label and formalisation sentence removed.
Leak check `../tools/blind_leakcheck.py layer13/blind_extract.txt` on the Lean tree: **no multi-character
declaration name appears, no Lean/Mathlib word, no token or URL**; the checker reports four hit classes,
the single letters `W`, `k`, `p`, `t`, which are the ordinary mathematical variable names of the prose and
also the names of local fields of the Lean model (a known limitation of the checker for one-letter
declarations).

## Stage 2 — blind writer

Writer: **gemini-4-argon** (genspark-gemini-proxy, `generateContent`, thinkingBudget 8192), not the author
and not a reviewer of this paper; given only the extract and told to read nothing else. Prompt
`layer13/prompt_blind_argon.txt`; raw reply `reviews/BLIND_RESTATEMENT_ARGON.md`; timing
`layer13/argon_times.txt` (44 s, 7 208 chars). The Sonnet-4 class model list was not used.

The Lean block of the reply is `records/PaperCLPG3QBlind.lean` (12 statements `blind_1`–`blind_12`,
each `:= by sorry`); unedited, type-checked on the compute host with `lake env lean CheckBlind.lean`:
exit 0, 12 `declaration uses sorry` warnings, 0 errors. It declares its own structure
`CameronLieblerSetup` (finite Point/Line/Plane types, incidence, q, x, the class L, the weights w, n_hat
and fields k, t) and states the items over it.

## Stage 3 — pairing

| blind | item | real declaration |
|---|---|---|
| blind_1 | Lemma 2.1 (five clauses) | `s_eq`, `W_eq`, `w_eq`, `w_plane_sum`, `flag_formula`, `sum_s_ptsOn`, `sum_n_planesThrough` |
| blind_2 | Proposition 2.2(a) | `pot_flag` |
| blind_3 | Proposition 2.2(b) | `pot_line_k`, `pot_line_t` |
| blind_4 | Proposition 2.2(c) | `pot_plane_k`, `pot_point_t` |
| blind_5 | Proposition 2.2(d), plane | `moment_plane` |
| blind_6 | Proposition 2.2(d), point | `moment_point` |
| blind_7 | Proposition 2.2(e), first form | `pencil_identity` |
| blind_8 | Proposition 2.2(e), second form | `pencil_identity'` |
| blind_9 | Lemma 3.2, l ∉ L | `homog_equation` (first conjunct) |
| blind_10 | Lemma 3.2, l ∈ L | `homog_equation` (second conjunct) |
| blind_11 | Proposition 3.3, first inequality | `flag_ineq` |
| blind_12 | Proposition 3.3, second inequality | `flag_ineq'` |

## Stage 4 — comparison (by statement inspection; not a second Lean file)

- blind_1: same five clauses as Lemma 2.1; rational weights and divisions are cast to ℚ, counts to ℤ.
  Same content as the seven real lemmas.
- blind_2–8: literally the same formulas as Proposition 2.2(a)–(e) (the cast of q+1 is explicit; the
  second form of (e) is written with N0, as in the paper).
- blind_9, blind_10: the same two equations as `homog_equation`, with the two cases split into separate
  statements and homogeneity given as an `IsHomogeneous` predicate (k constant on l \ {P}, t constant on
  planes through l other than π, plus P ∈ l ⊆ π).
- blind_11, blind_12: the same two inequalities as `flag_ineq` and `flag_ineq'` with the same side
  conditions p(P, π) ≤ q and p(P, π) ≥ 1.

Difference found (structural, not mathematical): the blind writer takes k, t, n̂ as structure fields
unconstrained by the defining relations (they appear only in comments), so its Proposition 2.2(b)–(e)
state consequences of unconstrained integers, while the Lean module defines k = (s_P − x + n̂)/(q + 1),
t = (n_π − n̂)/(q + 1) and proves the integrality and the defining equations (`k_spec`, `t_spec`,
`dvd_of_flag`, `n_dvd_sub`). Conversely the Lean module derives Proposition 2.2 from Lemma 2.1, where the
blind statement assumes both. No statement of the paper is contradicted.

## Stage 5 — limits

Timeboxed to Lemma 2.1, Proposition 2.2, Lemma 3.2 and Proposition 3.3; Lemma 5.1, the congruence cores
of Theorems 6.2/6.3 and the collineation theorems are not blind-restated. The comparison is by statement
inspection, not by a second compiled comparison file; the interpretation gap is narrowed, not closed.
