**Verdict: minor revision.** The mathematics I checked holds, but the paper overstates what Lean covers, mis-reports one verification record, leans on an unavailable preprint, and has several labelling and accounting inconsistencies.

1. **F1 (major) — Abstract, header, §1.2.** The paper claims "the arithmetic core of the order-q and semisimple congruences" is formalised in Lean 4.
   - No order-q arithmetic is in the Lean signatures. Nothing covers the Diophantine analysis of Lemma 3.5, the reduction (q+w)²+D² = q(3q+2) in Theorem 4.5, or the sum-of-two-squares step.
   - The only congruence lemmas are `d4_dvd` and `d3_not_dvd_q1`, which belong to the semisimple case.
   - `homog_equation` is Lemma 3.2, which is not an order-q congruence.
   - Why it matters: this claims more than the Lean statements prove.
   - Fix: delete "order-q and" in the abstract, header and §1.2, or formalise Lemma 3.5 and Theorem 4.5's arithmetic.

2. **F2 (major) — §7.2, Table 1, CR 8.1, CR 8.2.** Several Table 1 entries rest on the author's own unrefereed and unlocatable preprint [B-aff], cited as "preprint, 2026" with no DOI or arXiv number:
   - the order-13 rows, marked "excluded (Thm. 6.3 + [B-aff])";
   - the affine sub-cases discarded for order 7;
   - the affine specialisations in Remark 2.3.

   The §11 prior-art search lists [B-aff] among "Zenodo records", yet the reference gives none. Readers cannot verify these exclusions.
   - Fix: give a persistent identifier for [B-aff], or include the affine exclusion as an appendix. Otherwise mark these rows as conditional on [B-aff].

3. **F3 (major) — §10.2 vs the verification record.** The two sources give different equality-flag data.
   - The paper reports seven figures: 10 (PG(3,3)), 96 (x=10), 96 (x=10 type (4)), 0 (x=12), 26 (x=13) and 26 (complement).
   - The record lists only "(96, 10, 26, 26 equality flags, matching homogeneous counts)" for seven classes.
   - The paper's figure of 96 for the type-(4) class and of 0 for x=12 is therefore not supported by the record.
   - Why it matters: this fails Inventory 2.
   - Fix: reproduce the per-class counts from `records/fresh_ids_output.txt`, or quote the record exactly.

4. **F4 (minor) — §10.1, battery table.** The declaration counts do not reconcile.
   - The text gives 64 lemmas and theorems in `Potentials.lean` plus 2 in `Model.lean`, which is 66.
   - Layers 5 and 8 audit "72 statements".
   - `gate.sh` covers "20 declarations".
   - The bridge inventory counts "8 structure fields", but `Proj3` visibly has about 30 fields (see `Model.lean`).
   - Fix: state what the 72 and the 20 consist of, and correct the field count or define "notion".

5. **F5 (minor) — §1.2, §10.1, `Model.lean`.** `CLData` is inhabited only by the empty class (x=0, w=0).
   - This witnesses consistency but does not exercise the `rowspace` and `size` fields with non-zero χ.
   - `Proj3` is witnessed only at q=2.
   - The amended `plane_convex` (with P ≠ Q) is consistent with the prose, and the PG(3,2) masks are plausible. I spot-checked lines 7, 25 and 97 and plane 127.
   - Fix: add one non-trivial class, e.g. star(P) in `pg2` (x=1). This would give a meaningful satisfiability witness for the geometric statements, which layer 8 leaves "unresolved".

6. **F6 (minor) — §1.2 / Lean model.** The Lean `CLData` takes the row-space property (Penttila's characterisation) as an axiom field, not the spread definition. §1.2 says this ("no construction … from a spread-defined class"), but Table 3 lists Lemma 2.1 as plain "Lean".
   - Fix: in Table 3, append "(for classes given by the row-space characterisation [Pe91])".

7. **F7 (minor) — §8 intro vs §7, Table 1.** §8 says computational results are "none of them … used in Sections 2–7", but Table 1 in §7.2 uses CR 8.1 and CR 8.2.
   - Fix: say "used in no proof of Sections 2–6; Table 1 marks dependent entries".

8. **F8 (minor) — CR 8.1 vs Theorem 6.4 and §7.2.** CR 8.1 lists two cases as solver results, and Table 2 lists them as timed-out certificate families (`q9_ord13`, `q9_c2_x37`):
   - order 5 type (C2) at x=37;
   - order 13.

   Yet §7.2 and Table 1 exclude both by hand, via Theorem 6.4's mod-50 arithmetic (which I verified: 1305 + 25(α²+β²) ≡ 30 mod 50) and via Thm 6.3 + [B-aff] respectively. The "certified in part" framing then misleads about what is actually open.
   - Fix: state that CR 8.1's order-13 and (C2) parts are redundant cross-checks of hand proofs.

9. **F9 (minor) — §8.1 CR 8.2 and §10.2.** The precheck eliminations are part of the reduction but are not labelled.
   - The eliminations are 8823 (x=36) and 8345 (x=37) of 9438, and 18700 + 612 of 19448 for q=17.
   - They were re-run only on cubes 0–149 and on a single q=17 cube.
   - Table 2's "9 388 not run" mixes precheck-eliminated subproblems with solver subproblems that remain.
   - Fix: label the prechecks "checked computation (partial re-run)" in Table 3. In Table 2, separate the precheck-eliminated count from the surviving solver subproblems: 615 and 1093.

10. **F10 (minor) — §1.2 vs the statement sheet.** §1.2 announces six labels including "checked computation". The statement sheet defines five, yet uses "checked computation".
    - Fix: align the two.

11. **F11 (minor) — §11.** The novelty claim says Lemma 2.1 has "no counterpart in the literature found". However, §2 states "the flag formula is Penttila's", and the weights w_P with χ in the row space are standard ([Pe91], [Dr99]).
    - Fix: restrict the novelty claim to the integer potentials k, t and the pencil identity.

12. **F12 (minor) — Remark 5.5.** "A class of PG(3,3) with x = 5 stabilised by H(C,H) exists" is labelled prose but has no proof or reference.
    - Fix: cite [Dr99] with an explicit construction, or label it checked computation with a record.

13. **F13 (informational) — Verification record.** The pinned sha256 of `PAPER.md` is the unfilled placeholder `__PAPER_R5__`.
    - Fix: fill it in.

14. **F14 (informational) — Table 1.** The row "3 | E(C,H), U (order 9) | excluded" gives no source.
    - Fix: add "(Thm. 4.1; Rem. 4.4)".

**Checked, no issue:**
- the proofs of Lemma 2.1, Prop. 2.2, Lemma 3.2, Prop. 3.3, Lemma 3.5, Thms 4.1–4.5, Cor. 4.6, Thm 5.2, Lemma 5.3, Thm 5.4, Lemma 6.1, Thms 6.2–6.5 and Cor. 6.6;
- the q=7 and q=9 case lists (order 19; order 13 pairs; biaxial {3,6} and {3,4}; type-(4) values);
- the Lean ↔ paper statements for Lemma 2.1, Prop. 2.2(a)–(e), Lemma 3.2, Prop. 3.3, Lemma 5.1, `d4_dvd` and `d3_not_dvd_q1`;
- the Table 2 counts against the record;
- the account of the `plane_convex` defect and its repair;
- the coverage-limits paragraph.