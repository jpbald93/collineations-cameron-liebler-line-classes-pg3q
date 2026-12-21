**Verdict: major revision** — The computational artifacts still lack a retrievable locator, and several passages still attribute more to the hand proofs or Lean declarations than those proofs or declarations establish.

1. **D1 (F1: addressed).** Proposition 2.2(e) identifies the pattern square-sum identity as [GMP18, Proposition 2.2(d)], and §11 gives the reversible substitution that distinguishes the potential formulation from the known identity.

2. **D2 (F2: partly addressed).** Table 1, §7.2 and CR 8.2 now identify the order-7 dependence on [B-aff], but the bibliography still says “cited only for the affine exclusion of order 13,” contrary to both the text and the recorded disposition. Remove that parenthesis or name both orders.

3. **D3 (F3: partly addressed).** Sections 1.3, 8 and 10.3 distinguish the two checked refutations from the unchecked encoding and orbit enumeration. Section 7.2 and the last sentence on the biaxial case in §8.1 still attribute the normaliser count to the hand argument: Theorem 5.2(b) restricts the subset sizes, while the count of configurations requires the separate orbit enumeration and should be attributed to it there.

4. **D4 (F4: not addressed).** The commit and hashes identify the intended files but do not tell a reader where to obtain them. A retrievable locator for the frozen Lean project, search package, runner and receipts is still needed.

5. **D5 (F5: partly addressed).** The abstract and the heading of Theorem 6.3 now limit the Lean claim, but Table 3 still refers to the “congruence parts of 6.2, 6.3,” and the statement sheet still gives Theorems 1.3(b) and 6.3 mixed Lean/prose labels. The fact `d3_not_dvd_q1` is neither a conclusion of those theorems nor used in the displayed orbit proof; list it separately as auxiliary arithmetic rather than as a formalised part of either theorem.

6. **D6 (F6: addressed).** The planar fact (F1) now assumes a nonempty proper point set; the proof treats the empty and full cases separately.

7. **D7 (F7: addressed).** The implication \(q^2\mid A^2\Rightarrow q\mid A\) justifies the divisibility step for prime powers, without assuming \(q\) prime.

8. **D8 (F8: addressed).** Section 7.1 restricts the order-5 and order-7 parameter claim to non-trivial classes, and explicitly identifies the computer-assisted \(x=16\) exclusion used for order 19.

9. **D9 (F9: addressed).** Section 1.2 now gives the shifts \(j\) and \(-j\) for a change of representative by \(j(q+1)\).

10. **D10 (F10: addressed).** The layer-8 account distinguishes the integer-only witness searches from those involving incidence structures, and identifies the six malformed statements as generated tests rather than library declarations.

11. **D11 (F11: addressed).** Layer 13 now reports agreement of conclusion formulas by inspection, not equivalence of theorems under the two sets of hypotheses or an independent proof.

12. **D12 (F12: addressed).** The paper defines the star at \(P_0\) as all lines through \(P_0\), with parameter \(1\); no manuscript correction was needed. Contrary to the disposition, the supplied delta packet does not print the full Lean declaration types.

13. **D13 (F13: addressed).** Section 10.3 separates the 98 one-sided instances from the 19,448 second-stage choices and 136 survivors, including the uncertified three-second probe. The verification record now distinguishes timeouts from instances not reached when a run stopped.

14. **D14 (F14: partly addressed).** The table references, subgroup distinction, simultaneous-complement convention, cube range and seven-input equality counts are corrected. Section 8.3 still says “these identity checks were repeated” immediately after describing checks on the classes “and their complements”; specify there that the independent run covered the five stored classes and only two complements.

15. **D15 (F15: addressed).** Section 10.1 and the verification record now use the same declaration counts and distinguish the gate’s 20 required declarations from the battery’s 75 audited statements.

**N1 (minor) - Proposition 2.2(e) and Table 3.** The new pattern-variable formula and its equivalence to the potential identity appear inside a proposition labelled wholly *Lean*, although the unchanged Lean inventory identifies only the potential and count forms. Mark the pattern translation as a prose consequence, or move it immediately after the proposition.