# REVIEW_TRIAGE — PaperCLPG3Q

## Round 1 (frozen revision r1)

Frozen revision r1: `PAPER.md` sha256 `476d2688f77cf7f6…`, `VERIFICATION.md` sha256
`513ee7479e8f2508…`, prompt `reviews/prompt_review1.txt` sha256 `571bf1157a018ec7…` (87 915 chars).
Three reviewer families were dispatched concurrently on the same frozen prompt and text:

| family | model | dispatched | answered | report |
|---|---|---|---|---|
| Astra | `gpt-6.2-262` (gpt-6.2-astra) | 23:44Z | 81 s, 11 658 chars | `reviews/REVIEW1_ASTRA.md` |
| Fable | `claude-fable-5-2` | 23:44Z | pending / see log | `reviews/REVIEW1_FABLE52.md` |
| Argon | `gemini-4-argon` | 23:44Z | 30 s, 4 727 chars | `reviews/REVIEW1_ARGON.md` |

Every report carried the same full remit: mathematics, Lean-to-paper correspondence, labelling and
certificates, numbers and the two-inventory check, prior art, consistency, and the computer results with
their hand reductions.

### Argon (minor revision) — all six findings applied

| finding | disposition |
|---|---|
| F1 Lemma 3.5 statement `(nq+1)/2` and proof factor `2q` | applied: statement `(q+1)/2`, proof `x + (q/2)(u − y ± D)`; the mixed case also corrected to `(1/2)(N₀ + (q+2)v ± qD)` (transcription slips) |
| F2 Lemma 3.2 sum-of-two-squares not in Lean | applied: label split (`Lean: the two equations; the sum-of-two-squares consequence is prose`), Table 3 |
| F3 Theorem 6.3 never mentions `r ∤ q+1` | applied in substance: the theorem/proof wording and Table 3 now state the formalised congruence `r ∤ q + 1`; a parenthetical is given in the proof (see also Astra F8) |
| F4 §7.2 biaxial equation scaled by 4 and α,β wording | applied: the unscaled integer equation is now stated; `{α,β} = {3,6}` up to complementing both sets (which gives `{4,7}`) |
| F5 §10.1 "Section 12 records the reviews" | applied: replaced by the deposit's `REVIEW_TRIAGE.md` |
| F6 Table 2 `q13_x52` not-certified detail | applied: `8 TIMEOUT 180 s, 1 not reached` |

### Astra (major revision) — all findings dispositioned

| finding | disposition |
|---|---|
| F1 Lemma 3.5 formula errors | applied (transcription slips): statement `(q+1)/2`, proof `x + (q/2)(u−y±D)`, mixed `(1/2)(N₀+(q+2)v±qD)` |
| F2 Theorem 4.1 double count | applied: `q(Σ d_Q² − d²) = q(n_H(n_H+q) − d²)` (the conversion had dropped the brackets) |
| F3 Remark 4.4 U group and prime powers | applied: `U = {I+aN+(a²/2)N²}` with the product identity, the q=3 sentence expanded |
| F4 abstract/§7.1 hypotheses and scope | applied: abstract states q odd for elations, q ≥ 5 for homologies; §7.1 says which part of [B7a] is reproduced |
| F5 order-5 (C2) x=37 follows from Theorem 6.4; order 13 affine reduction | applied: the arithmetic is displayed in §7.2 and Table 1 row 5 (C2) x=37 is now `excluded (Thm. 6.4)`; order-13 cases reduced to [B-aff] for all four; §9(4) keeps only the open items |
| F6 Theorem 5.4 empty/constant cases | applied: rewritten; constants handled separately with µ ∈ {0,q} and the top values allowed in the chosen orientation |
| F7 Theorem 4.5 y=0, Corollary 4.6, Remark 4.7, Theorem 5.2(a) | applied: y=0 excluded as trivial; order-p sentence added; normaliser written as semidirect product with T and complement conjugacy; "transversals" |
| F8 Lean correspondence and labels | applied: §1.2 lists the exact Lean contents (identities of Sections 2–3, transversal count, two congruences), says n̂ is a chosen representative and the statements are conditional on the structures; Lemma 3.2 label split; d3_not_dvd_q1 described as the coprimality fact, not the divisibility of the flag counts |
| F9 exhaustive enumeration / normaliser reductions | applied in part: §8 attributes the orbit enumerations (normaliser actions, cube and representative lists) to the shipped search package, and states that the hand argument plus those enumerations reduce the claims to the subproblems; no new normaliser proof was added (recorded as a limit) |
| F10 fresh checks scope and 136 split | applied in part: §10.2 says the fresh order-7 check covers cubes 0–149 and the q=17 precheck one cube; Table 2 inventories the 98 first-level instances; the 136 split instances are described as a further refinement not shipped as certified |
| F11 Table 2 verified/timeout/not reached | applied: `q13_x52` 8 TIMEOUT 180 s + 1 not reached; `q17_x85_1s` 1 TIMEOUT 90 s + 97 untried; header text given; timeouts are not called UNSAT |
| F12 battery wording and §12 reference | applied: "none detected"; layer 8 coverage limit stated; Section 12 reference removed; layer 10 reconciled (7 of 15 with bridge lemma); fresh check scope stated (five classes, two complements) |
| F13 label inventories | applied: Table 3 adds Definition 3.1 and Remark 2.3, splits rows, defines the sixth label "checked computation"; §7 row limited to §7.1; §9(2) wording fixed |
| F14 prior art and line-pattern identity | applied in part: §11 adds that a line-pattern square-sum identity over the same flags can be summed to a pencil identity of the same shape, that equivalence was not determined by the searches, and that no priority is claimed; the `EXISTS-FULL`/`EXISTS-PARTIAL` acknowledgements remain as at the gate |

### Fable 5.2

`claude-fable-5-2` returned no report: both attempts produced an empty answer (218 s and 219 s, 24 000 reasoning tokens each, 1 text token; log `reviews/log1_fable52.txt`). Fable is therefore not counted as a reviewer; the round rests on Astra and Argon (two families).

## Round 2 (delta on the revised revision r2)

Revised revision r2: `PAPER.md` sha256 `dfefa93002cf849a…`. A delta prompt (`reviews/prompt_delta_r2.txt`)
containing the revised paper and the list of changes was sent concurrently to Astra and Argon; reports
`reviews/DELTA_R2_ASTRA.md`, `reviews/DELTA_R2_ARGON.md`.

### Round-2 delta outcomes

**Argon delta on r2** (`DELTA_R2_ARGON.md`, verdict **accept**, 2 minor findings, both applied in r3):

| finding | disposition |
|---|---|
| D1 three reference entries uncited ([DMSS20], [CP18], [BM22]) | applied: [CP18] cited next to [CP19] in §1.1; [BM22] cited with [GM14] in §1.1; [DMSS20] cited in Remark 2.3 |
| D2 layer-12 sentence still pointed at Section 12 | applied: now points at `REVIEW_TRIAGE.md` |

**Astra delta on r2** (`DELTA_R2_ASTRA.md`, verdict **major revision**, 12 findings; applied in r3 except
where noted):

| finding | disposition |
|---|---|
| D1 Remark 4.4 q = 3 invokes an excluded branch; g_a not g_a − I has the kernel | applied: q = 3 handled by the first equation giving u = 2, y = 1, D² = 9, {s, n} = {2, 11}; the prime-power sentence now uses g_a − I = aN(I + aN/2) |
| D2 Theorem 5.4 (F1) false for the offsets allowed; constant cases | applied: the E = ∅ case now treats H₁ empty/all lines (µ ∈ {−1,0} / {q,q+1}) directly and uses (F1) only in the non-constant case, where it gives µ ∈ {0,q}, H₁ one line or all lines but one |
| D3 reduction not wholly hand; supplement must be identifiable | applied in part: §8 labels the orbit enumerations and the exhaustiveness-up-to-normaliser as computational records of the shipped search package, and says the two verified biaxial certificates certify the two infeasible configurations; the supplement is shipped in the deposit (`supplement_certkit/`, `supplement_search/`, `records/cert_runs/`, `reviews/`), README lists it. A public repository locator does not exist yet (release is the author's step) |
| D4 Table 2 sentence; torus/order-7 breakdown; 98 vs 136; Table 3 §8.3 label | applied: "Every verified instance has an OPB…"; `q13_torus` "5 not verified (run stopped)"; `q9_ord7_x36` "10 timed out, 9 388 not run"; `x37` "8 timed out, 9 402 not run"; Table 3 §8.3 row now "checked computation (identities, re-run); record of the original search for the rest (not re-run)"; §8.3 text marks which checks were re-run. The 136 second-stage cases are described as a refinement without certificates |
| D5 order-13 row still starred; [B-aff] locator; §9(4) | applied: Table 1 order-13 row is "excluded (Thm. 6.3 + [B-aff])" (no star); §9(4) excepts the certified biaxial case; no theorem number could be pinned in [B-aff] — cited by authors/title/year only |
| D6 PG(3,7) scope in abstract/intro; split Table 3 §7 row | applied: abstract and §1.1 now say "part of the list" (order-5, 7, 19 and part of order-2/3); Table 3 split into §7.1 (prose) and §7.2 + Table 1 (prose + solver) |
| D7 pattern identity decidable algebraically | applied: §11 now states the identity Σ(p−c)² = (q+1)(Σk²+Σt²) + 2KT − 2c(q+1)(K+T) + (q+1)²c² and that K, T are fixed by Prop 2.2(b), so the two square sums determine each other; says the potential formulation is distinct from the identity |
| D8 d3_not_dvd_q1 does not prove the flag congruences; §12 reference | applied: labels of Theorem 1.3(b), Theorem 6.3 and Table 3 now call d3_not_dvd_q1 an auxiliary fact and the flag congruences prose; layer-12 sentence fixed |
| D9 "Theorems 4.1–4.5" includes nonexistent 4.4; Definition 3.1 label | applied: Corollary 4.6, Table 3 and §11 now say "Theorems 4.1–4.3, 4.5"; Table 3 Definition 3.1 row is "definition (inventory entry, not a claim)" |
| D10 Corollary 4.6 p ∈ {2,3} sentence; z ∈ Z(P) could be 1 | applied: sentence now "unipotent of block size at most 4 < p, since q = p ≥ 5"; "If P ≠ 1 choose z ∈ Z(P) of order p" |
| D11 n̂ shift; "x = 52, 85 do not occur" qualification; §10.2 equality counts | applied: the x = 52/85 sentence now says "no class … admits a collineation of order q"; §10.2 lists the five counts with their class, complement and homogeneous count |
| D12 residual | none |

Final revision r3: `PAPER.md` sha256 `4f49b1538f177e8f2b9f6ff5b411497eab6b2513f3eb7eda82e9cd827e2aec93`;
format check 0 failures, 0 warnings; PDF 20 pages.

## Post-review edits (r3 -> r4)

After the r3 hand-back, layer 8 (satisfiability) was run in full at the requester's ask. r4 changes only the
layer-8 row of the §10.1 table, the sentence after it, and the `Not re-run` list in PAPER.md; no theorem,
claim, label or number elsewhere changed. The layer-8 record is `records/layer8_notes.md`.


## Post-review edits (r4 -> r5): vacuity defect, model, third family

- The `plane_convex` field of `Proj3` lacked `P ≠ Q` (refutable: `records/proj3_vacuity.lean`), so `Proj3` was
  uninhabited in r1–r4. Fixed in commit d4c9ac8 (field plus five uses); `CLPG3Q/Model.lean` adds
  `pg2 : Proj3 2`, `pg2Empty : CLData pg2`, `exists_proj3`, `exists_class`. Battery re-run on d4c9ac8.
- The third reviewer family is `claude-opus-5-5` (Fable 5.2 failed twice). Report `reviews/REVIEW5_OPUS55.md`,
  prompt `reviews/prompt_opus55.txt`; findings dispositioned below when delivered.

### Third reviewer family: Opus 5.5 on r5 (`reviews/REVIEW5_OPUS55.md`, prompt `prompt_opus55.txt`)

`claude-fable-5-2` returned empty answers twice in round 1 (24 000 reasoning tokens, no text) and was not
counted. At the requester's direction the third family is `claude-opus-5-5`: dispatched twice at
`--effort medium` it also returned empty answers (all tokens in reasoning); at `--effort low` with a
60 000-token cap it answered in 89 s (6 640 chars, verdict **minor revision**, 14 findings F1-F14; log
`reviews/log_opus55_low.txt`). The report is on revision r5. Dispositions (all applied in r6 unless noted):

| finding | disposition |
|---|---|
| F1 abstract/header/§1.2 claim "order-q and semisimple congruences" | applied: the two occurrences now say "the arithmetic core of the semisimple congruences" |
| F2 [B-aff] has no identifier; Table 1 order-13 rows lean on it | applied in part: [B-aff] labelled "manuscript, 2026; no persistent identifier (cited only for the affine exclusion of order 13)", removed from the Zenodo list in §11, Table 1 order-13 rows marked "(Thm. 6.3 + [B-aff], unpublished)". No identifier exists to give |
| F3 §10.2 counts differ from the record | applied: VERIFICATION's fresh-check paragraph now carries the per-class counts (10, 96, 96, 0, 26, 26) as in `records/fresh_ids_output.txt` |
| F4 counts 64+2 vs 72 vs 20 vs "8 structure fields" | applied: §10.1 now states 70 lemmas/theorems (64 + 6 `@[simp]`) + 2 theorems = 72 audited; 13 further definitions and two structures in Potentials.lean; gate's 20 = REQUIRED list; the 8 bridge-less abstract notions are named |
| F5 only the empty class on pg2 | adopted after the r6 hand-back on the requester's pick "Add a star class on pg2" (r7): `CLPG3Q/Model.lean` adds the star class `pg2Star P0 : CLData pg2` of a point (lines through `P0`, `x = 1`, weights the indicator of `P0`) and the theorems `pg2Star_x`, `pg2Star_line`, `exists_star_class`; new Lean commit `db65001`, full battery re-run (Section 10.1) |
| F6 Table 3 Lemma 2.1 plain "Lean" | applied: "(for classes given by the row-space characterisation [Pe91])" |
| F7 "none of them is used in Sections 2–7" | applied: "none of them is used in any proof of Sections 2–6; Table 1 (Section 7.2) marks the entries that depend on them" |
| F8 CR 8.1 order-13 and (C2) redundant with hand proofs | applied: sentence added in §8.1 noting both are cross-checks of §7.2 (Theorem 6.3 + [B-aff]; Theorem 6.4 mod-50) |
| F9 precheck eliminations unlabelled; Table 2 mixes counts | applied: Table 3 row for the precheck eliminations 8 823/8 345 and 18 700/612 ("checked computation, partial re-run"); Table 2 rows give 9 438 (8 823 precheck-eliminated; 615 solver subproblems: 40 verified, 10 timed out, 565 not run) and x = 37 (8 345; 1 093: 28, 8, 1 057) |
| F10 six labels vs five in the statement sheet | applied: the sheet's legend now defines CK (checked computation) and the §8.3 row uses it |
| F11 novelty claim includes Lemma 2.1 | applied: §11 now claims the integer potentials k, t and the pencil identity (Prop. 2.2) and says Lemma 2.1 is the known starting point [Pe91, Dr99] |
| F12 Remark 5.5 existence without source | applied in part: cites Drudge's classification [Dr99] and names the stored PG(3, 3), x = 5 class as an example; still prose |
| F13 placeholder sha in VERIFICATION | applied: filled with the r6 sha |
| F14 Table 1 row order 3 without source | applied: "(Thm. 4.1; Rem. 4.4)" |

Opus's "checked, no issue" list: proofs of Lemma 2.1 to Corollary 6.6 (as listed), the q = 7 and q = 9
case lists, the Lean-to-paper statements, the Table 2 counts, the account of the `plane_convex` defect and
its repair, and the coverage-limits paragraph.


## Post-review edits (r6 -> r7): star class on `pg2`

At the r6 hand-back the requester picked "Add a star class on pg2", the optional follow-up that adopts
Opus 5.5's F5. `CLPG3Q/Model.lean` gains the star of a point `P0`, `pg2Star P0 : Proj3.CLData pg2`
(characteristic function `starChi P0 l = if pgOnLine P0 l then 1 else 0`, parameter `x = 1`, weights
`starW P0 P = if P = P0 then 1 else 0`), with the proofs of the `rowspace` and `size` fields (`decide`),
and three theorems: `pg2Star_x` (`x = 1`), `pg2Star_line` (a class line exists) and
`exists_star_class` (a class with `x = 1` and a class line exists). Lean commit `db65001`; the full
battery (layers 1-9) was re-run on it, and §10.1, VERIFICATION.md, Table 3 and STATEMENT_SHEET.md carry
the new counts. No statement, proof or label in Sections 1-9 changed.


## Round: full review of r7 (Astra) — 2026-12-21

At the r7 hand-back the requester asked for one more full paper review by Astra. Frozen revision r7
(`PAPER.md` sha256 `6626c693c1d4e33a…`, `VERIFICATION.md` `bafdc004fbb3754b…`, `STATEMENT_SHEET.md`
`fb1da1854726e752…`); the full-remit prompt `reviews/prompt_full_r7.txt` (sha256 `418add2fe43ae85b…`,
104 199 chars) was built by `reviews/build_prompt_full_r7.py` from the r7 text, the verification record,
the statement sheet and the Lean signatures (Potentials.lean and Model.lean). Dispatched to
`gpt-6.2-astra` at `--effort high` (215 s, 37 503 prompt tokens, 11 943 completion tokens; log
`reviews/log_full_r7_astra.txt`); report `reviews/REVIEW_FULL_R7_ASTRA.md` (11 632 chars).

**Verdict: major revision** — 15 findings (F1–F5 major, F6–F11 minor, F12 informational, F13–F15 minor).
The report found no counterexample to the main theorems. Dispositions in r8:

| finding | disposition |
|---|---|
| F1 Prop 2.2(e) / §11: square-sum identity is the known pattern identity | applied: [GMP18] (Gavrilyuk, Matkin, Penttila, Des. Codes Cryptogr. 86 (2018) 231–236; arXiv:1609.03774) added to the references; §2 records that in pattern variables the second form of (e) is [GMP18, Prop. 2.2(d)] and that the forms are equivalent by (b); §11 moves the identity itself to prior art (EXISTS-PARTIAL) and claims only the potential form and the uses made of it; coverage limits note the 33-record cap of the arXiv query. No source for Lemma 5.1 was located; the claim about it is unchanged |
| F2 §7.2 / §8.1 / Table 1 / [B-aff]: order-7 rows also need the affine exclusion | applied: [B-aff] reference entry now "(cited for the affine exclusions of orders 7 and 13)"; Table 1 order-7 rows "CR 8.2 + [B-aff], unpublished" with a caption sentence naming the cases; CR 8.2 says "the affine cases excluded in [B-aff]" |
| F3 §1.3 / §10.3 certification scope | applied in part: §1.3 no longer says the reductions are proved in Sections 2–7 (they combine those arguments with the orbit enumerations recorded in the search package); Table 1 caption, Table 3 row and §10.3 qualify the biaxial certification as conditional on the encoding and the orbit enumeration; §10.3 adds that a VeriPB check certifies an encoded subproblem, not the encoding or the exhaustiveness. No new hand cross-ratio argument was written |
| F4 no repository URL / archival identifier | declined, as at round 2 (D3, D5): publication is the author's step; the deposit carries the Lean sources, the kit, the runner and the receipts; "in a repository of its own" reworded to "in a separate Lean project" so that the text claims no public locator |
| F5 abstract/§1.2/§6.3/Table 3 formalisation claims | applied in part: the last remaining "order-q and semisimple" in the abstract now reads "the arithmetic core of the semisimple congruences"; the other points had been applied in r3/r6 (Table 3 and the statement sheet label Theorem 1.3(b) as prose with the Lean auxiliary fact listed separately) |
| F6 Theorem 5.4 (F1) needs a nonemptiness qualifier | applied: (F1) now reads "A nonempty proper set of k points …", and the conclusion "a point or the complement of a point" |
| F7 Remark 4.4 arithmetic for prime powers | applied: sentence added (q² | ((q + 1)u − x)² implies q | (q + 1)u − x; the remaining steps use only integers y, D and q ≥ 5) |
| F8 §7.1/abstract "order 5 or 7 forces x = 25" needs non-trivial; order 19 uses [B7c] | applied: "a non-trivial class admitting an element of order 5 or 7 has x = 25"; order-19 bullet and abstract now say the exclusion uses the x = 16 non-existence result of [B7c] |
| F9 "any other representative shifts k by 1 and t by −1" | applied: "changing n̂ by j(q + 1) shifts k_P by j and t_π by −j" |
| F10 §10.1 layer 8: witness sentence cannot describe all 62 | applied: table cell and paragraph rewritten — 51 hypothesis-free and 11 with hypotheses; the generated closed existential asks for an integer witness or a structure/class witness (57 records cite `Inhabited (Proj3 …)`; `flag_ineq_core`, `homog_core` are integer-only); the six statement-invalid entries are harness-generated tests malformed for the declarations scoped by `(D : CLData S)`, not defects of the theorems |
| F11 §10.1 layer 13: "all 12 state the same mathematics" | applied in part: wording now says the conclusions agree, that the blind structure's k, t, n̂ are unconstrained (defining relations in comments only), so its (b)–(e) state formulas the potentials must satisfy, not consequences; comparison by inspection, not a compiled equivalence |
| F12 r7 star class (informational) | no paper change: the paper's description ("the lines through P0", x = 1) is right; the review prompt's remit sentence wrongly said "q+1 = 3 lines" (PG(3, 2) has 7 lines through a point) and its Model.lean signature printout stopped at the colon — both prompt-side, fixed in the delta prompt, which prints the full types |
| F13 Table 2 / §8.2 / verification record: 136 second-stage instances, 9/13 | applied: §10.3 notes that the two second-stage q = 17 families `q17_x85_2s` (19 448) and `q17_x85_2s_solver` (136) were generated by the kit but not run for certificates and are not rows of Table 2 (the row is the 98 one-sided instances only, one probe, TIMEOUT 90 s, `records/cert_runs/probes.log`); §8 Certificates and §1.2 say so; VERIFICATION's "9/13 TIMEOUT" is now "8 TIMEOUT 180 s + 1 not reached" and the torus five as run stopped, not timeouts |
| F14 Tables 1/3, §8.3, §10.2–10.4 details | applied: Table 3 row names "Computational results 8.2, 8.3"; §10.2 says cubes 0–149 only (full elimination totals are original-search records) and lists both complements in the equality counts (seven inputs, `records/fresh_ids_output.txt`); the statement sheet's §8.3 row is split into CK (re-run) and original-search record; Table 1 caption separates the order-9 subgroup row from the single-element rows and notes the order-7 reliance on [B-aff]; §7.2 adds "up to complementing both sets" at x = 37 |
| F15 §10.1 inventory counting conventions | applied: VERIFICATION header now "70 lemmas and theorems — 64 theorem/lemma and 6 @[simp] — 13 definitions, two structures" as in §10.1; the gate row reads "20 declarations of its REQUIRED list … separate from the 75 audited statements" |

Final revision r8: `PAPER.md` sha256 `2edefd1639acc264…`, 23 pp, format gate 0 failures / 0 warnings;
no Lean, numeric or label change other than the qualifications above.

### Delta review of r8 (Astra)

Prompt `reviews/prompt_delta_r8.txt` (sha256 `aa79b46f94f76ba9…`, 100 221 chars), built by
`reviews/build_prompt_delta_r8.py` from the r8 text and the dispositions above; dispatched to
`gpt-6.2-astra` at `--effort high` 14:24:50–14:26:47Z (117 s; log `reviews/log_delta_r8_astra.txt`);
report `reviews/DELTA_R8_ASTRA.md` (4 430 chars). Verdict: major revision, from the open locator (F4)
and four partly addressed items. Status of the 15 findings: F1, F6-F11, F13, F15 addressed; F2, F3, F5,
F14 partly; F4 not addressed. Residual fixes applied in r8:

| item | disposition |
|---|---|
| D2 (F2 partly): the reference entry still said "cited only for the affine exclusion of order 13" | applied: "[B-aff] (cited for the affine exclusions of orders 7 and 13)" |
| D3 (F3 partly): §7.2 and §8.1 still attribute the biaxial configuration count to the hand argument | applied: §7.2 now says the normaliser orbit enumeration of the search package leaves the 2 (x = 36) and 4 (x = 37) configurations; the §8.1 sentence says the same for the two x = 36 configurations |
| D4 (F4): retrievable locator for the frozen project, kit, runner and receipts | declined, as before: publication and the repository are the author's step; the deposit carries the material |
| D5 (F5 partly): Table 3 row and statement sheet still gave Theorems 6.3 and 1.3(b) mixed Lean/prose labels | applied: Table 3 now has separate rows — Theorem 6.2 "Lean (the congruence r | x: `d4_dvd`) + prose", Theorem 6.3 "prose (orbits, flag congruences); auxiliary fact r ∤ q+1: Lean `d3_not_dvd_q1`, not a statement of the theorem"; the statement sheet rows for Theorem 1.3(b) and 6.3 are "P; auxiliary arithmetic fact (Lean)"; §1.2 calls them "two arithmetic facts used in Section 6" |
| D14 (F14 partly): §8.3 "these identity checks were repeated" | applied: "on the five stored classes and two complements (Section 10.2)" |
| N1 (minor): the pattern-variable sentence sat inside the Lean-labelled Proposition 2.2 | applied: moved to a prose paragraph after the proof of Proposition 2.2 |
| D12 (informational): the delta packet did not print the Lean signatures | recorded: the delta prompt carries no signature block; no paper matter |

### Delta check of r8 after the residual fixes (Astra)

Prompt `reviews/prompt_delta_r8b.txt` (sha256 `2c34fdda5f01d82b…`, 103 239 chars), built by
`reviews/build_prompt_delta_r8b.py`; dispatched to `gpt-6.2-astra` at `--effort high` 14:27:58–14:28:55Z
(57 s; log `reviews/log_delta_r8b_astra.txt`); report `reviews/DELTA_R8B_ASTRA.md` (1 613 chars).
Verdict: minor revision, no resolved finding regressed. D2 (F2), D5 (F5), D14 (F14) and N1 addressed;
D3 still partly addressed — the "Open cases" paragraph of §8.1 said "Theorem 5.2(b) leaves four
configurations" for x = 37 — and one new minor point N2: unescaped `|` in the edited Table 3 and
statement-sheet cells split the rows. Final fixes: §8.1 now says Theorem 5.2(b) restricts the set sizes
as in §7.2 and the normaliser orbit enumeration leaves four configurations; §1.2 says the two
arithmetic facts are "recorded for Section 6" (the first is used in Theorem 6.2, the second is an
auxiliary fact); the divisibility in the Table 3 cells is in words ("`d4_dvd`: r divides x", since the
font has no ∣ glyph) and the statement-sheet cells use ∣. These are the last edits; format gate
0 failures / 0 warnings, 23 pp. The third delta was not sent: the three edits are verbatim applications
of the delta report's own sentences.

## Round: full review of r8 (Argon) — 2026-12-21

At the r8 hand-back the requester asked for a full-remit Argon review of the whole paper as well. Frozen
revision r8 (`PAPER.md` sha256 `2edefd1639acc264…`, `VERIFICATION.md` `28dd656fb1f65efc…`,
`STATEMENT_SHEET.md` `ae08d6c5fd8cff8e…`); the full-remit prompt `reviews/prompt_full_r8.txt` (sha256
`04081d9c0f27498c…`, 112 582 chars) was built by `reviews/build_prompt_full_r8.py` from the r8 text, the
verification record, the statement sheet and the Lean signatures (Potentials.lean and Model.lean); the remit
is the one Astra had on r7 (mathematics; Lean <-> paper correspondence; labels and certificates; the two
inventories; prior art; consistency; Sections 7–8; the r8 revision passages). Dispatched to
`gemini-4-argon` through the Gemini proxy (non-streaming, thinking budget 8192) 14:40:35–14:41:04Z (29 s,
41 155 prompt / 1 216 candidate tokens; `reviews/log_full_r8_argon.txt`); report
`reviews/REVIEW_FULL_R8_ARGON.md` (3 935 chars, sha256 `3b3508582c051764…`).

**Verdict: minor revision** — "the mathematical arguments, the Lean 4 formalisation, and the verification
records are sound and accurately matched", with 4 minor findings and 1 informational (F1–F4 minor, F5
informational); no counterexample to a theorem. Dispositions in r9:

| finding | disposition |
|---|---|
| F1 Theorem 1.3 "Moreover" sentence does not say the biaxial homology stabilises L | applied: "a biaxial homology of odd prime order stabilising L, with axes ℓ₁, ℓ₂, forces x ≡ χ(ℓ₁) + χ(ℓ₂) (mod q + 1)" |
| F2 §6 setup sentence (before Theorems 6.2–6.4) does not say g stabilises L | applied: "Let g ∈ PGL(4, q) have prime order r ∤ q(q − 1) and stabilise L, and let d = ord_r(q) ∈ {2, 3, 4}."; Lemma 6.1, Theorem 6.5 and Corollary 6.6 already said so in their own statements |
| F3 Theorem 6.4 "Up to conjugacy A is one of (C1)–(C3)" said to need scaling by GF(q)× or a determinant-1 lift | declined as unnecessary; the statement and definitions clarified. With the lift A chosen with A^r = I (the §6 setup sentence), A is unique — every GF(q)-scalar μ with μ^r = 1 is 1 because r ∤ q − 1 — and every eigenvalue of A is an r-th root of unity already, so no scaling is free. Since r | q + 1, each irreducible factor of x^r − 1 other than x − 1 has degree 2 (roots ζ, ζ^q = ζ^{−1} with ζ^r = 1), and x^r − 1 is squarefree (r ≠ char GF(q)); so A is semisimple and rational canonical form gives A conjugate to I₂ ⊕ B (C1), B ⊕ B′ distinct (C2) or B ⊕ B (C3). Each quadratic block has determinant ζ·ζ^q = ζ^{q+1} = 1, so det A = 1 automatically. r9 makes this explicit: "let A be the lift of g with A^r = I" and "where B and B′ are companion matrices of irreducible quadratic polynomials over GF(q): since A^r = I, every eigenvalue of A is an r-th root of unity (paired as ζ, ζ^q = ζ^{−1}), the minimal polynomial of A divides x^r − 1, and det A = 1." |
| F4 §7.2 bullets do not say they concern a class L with x ∈ {36, 37} | applied: "The prime orders in PGL(4, 9) are 2, 3, 5, 7, 13, 41, and for a class L with x ∈ {36, 37} the theorems above give:" |
| F5 (informational) Lemma 3.2 sum-of-two-squares consequence uses the standard criterion | applied lightly: "…if and only if x is, by the criterion that a positive integer is a sum of two squares exactly when every prime ≡ 3 (mod 4) occurs to an even power" |

r9: `PAPER.md` sha256 `622dfe04d55caf57…`, 23 pp, format gate 0 failures / 0 warnings; no Lean, numeric,
label or statement of record changed other than the wording above. Deposit rebuilt (450 files, fresh-unpack `sha256sum -c SHA256SUMS`
450/450 OK).

### Delta check of r9 (Argon)

Prompt `reviews/prompt_delta_r9_argon.txt` (sha256 computed in `records/frozen_revision.txt`), built by
`reviews/build_prompt_delta_r9_argon.py` from the Argon report above, the dispositions, the r9 text, the
verification record and the statement sheet; dispatched to `gemini-4-argon` 14:45Z (13 s, 35 894 prompt /
455 candidate tokens; `reviews/log_delta_r9_argon.txt`); report `reviews/DELTA_R9_ARGON.md`.
Verdict: **accept** — all five findings addressed (D1 F1, D2 F2, D3 F3, D4 F4, D5 F5), no earlier point
regressed, no new error or inconsistency. No further edit; r9 is the final revision of this round.
