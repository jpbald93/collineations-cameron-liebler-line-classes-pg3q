#!/usr/bin/env python3
"""Build the r7 full-remit review prompt (Astra, round: full review of r7).

Uses the frozen r7 text: PAPER.md, VERIFICATION.md, STATEMENT_SHEET.md and
the Lean declaration signatures of Potentials.lean and Model.lean.
"""
from pathlib import Path
import re

root = Path('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLPG3Q')
paper = (root / 'PAPER.md').read_text()
verif = (root / 'VERIFICATION.md').read_text()
sheet = (root / 'STATEMENT_SHEET.md').read_text()


def blocks(lean_text):
    lines = lean_text.splitlines()
    out = []
    i = 0
    while i < len(lines):
        m = re.match(r'^(theorem|lemma|def|noncomputable def|structure|@\[simp\])\s*(theorem|lemma|def)?\s*([A-Za-z0-9_\']*)', lines[i])
        if re.match(r'^(theorem|lemma)\s+([A-Za-z0-9_\']+)', lines[i]):
            m = re.match(r'^(theorem|lemma)\s+([A-Za-z0-9_\']+)', lines[i])
            buf = [lines[i]]; j = i
            while ':=' not in lines[j] and j + 1 < len(lines):
                j += 1; buf.append(lines[j])
            out.append(m.group(2) + ' : ' + ' '.join(x.strip() for x in buf[:1] + buf[1:-1]) + ' ' + lines[j].split(':=')[0].strip())
            i = j + 1
        else:
            i += 1
    return out


sig_txt = '\n'.join('* ' + b for b in blocks((root / 'lean/CLPG3Q/Potentials.lean').read_text()))
model = (root / 'lean/CLPG3Q/Model.lean').read_text()
model_decls = '\n'.join(l for l in model.splitlines() if re.match(r'^(theorem|lemma|def|abbrev|structure|noncomputable def|instance)\b', l))

intro = ("You are reviewing a mathematics paper for a strict, careful referee report. "
         "Read everything below and then write the report only (no preamble).\n\n"
         "This is a full review of the current revision (r7) of the paper: the whole text below is the "
         "revision under review, not a delta.\n\n"
         "THE PAPER (Markdown, house format; Tables 1 and 2):\n\n")
what = ("\n\nVERIFICATION RECORD (verbatim):\n\n" + verif +
        "\n\nSTATEMENT SHEET (labels):\n\n" + sheet +
        "\n\nLEAN DECLARATION SIGNATURES (Potentials.lean: one file of 64 lemmas/theorems plus definitions in an abstract finite incidence model):\n\n" + sig_txt +
        "\n\nLEAN MODEL SIGNATURES (Model.lean: the concrete PG(3,2) model, the empty class, and the star class of a point):\n\n" + model_decls +
        """

CHANGES SINCE THE ROUND-1 FULL REVIEW (r1 -> r7), from the review records:
- r2/r3 applied the round-1 findings of Astra and Argon and the round-2 delta findings.
- r4 recorded the layer-8 (satisfiability) battery run.
- r5 fixed a vacuity defect (the `plane_convex` field of `Proj3` lacked `P != Q`, so `Proj3` was
  uninhabited in r1-r4), adding `CLPG3Q/Model.lean` with `pg2 : Proj3 2`, the empty class and the
  existence theorems; the full battery was re-run on the new commit (d4c9ac8).
- r6 applied the third reviewer family's report (Opus 5.5, 14 findings), fixing counts in Section 10.1
  (70 lemmas/theorems = 64 + 6 simp, 72 audited, 13 definitions) and other points.
- r7 added to `CLPG3Q/Model.lean` the star class of a point `P0` (`pg2Star P0 : CLData pg2`, x = 1,
  weights the indicator of P0), with `pg2Star_x`, `pg2Star_line`, `exists_star_class`; Lean commit
  db65001; the full battery was re-run and Section 10.1 / VERIFICATION.md / Table 3 updated. No
  statement, proof or label in Sections 1-9 changed in r7.
You should still check the whole paper as it now stands; the history above is only orientation.

YOUR REMIT — check all of it, and report findings:

(A) Mathematics. Is every numbered statement TRUE as stated, with its hypotheses? Attack the proofs of Lemma 2.1, Proposition 2.2, Lemma 3.2, Proposition 3.3, Lemma 3.5, Theorems 4.1-4.5 (as they exist), Corollary 4.6, Theorem 5.2, Lemma 5.3, Theorem 5.4, Lemma 6.1, Theorems 6.2-6.5, Corollary 6.6, and the arithmetic reductions of Section 7 (the q=7 and q=9 case lists, the Table 1 entries). Look for missing hypotheses, wrong quantifiers, silently assumed non-degeneracy (q odd, q >= 5, x non-trivial), sign or parity slips, and unsupported steps.
(B) The Lean <-> paper correspondence. Do the Lean declarations say exactly what the paper's Lemma 2.1, Proposition 2.2(a)-(e), Lemma 3.2, Proposition 3.3, Lemma 5.1 and the congruence parts of Theorems 6.2/6.3 say? Note any mismatch of domain (Z vs Q), of hypotheses, or of conclusion. The Lean statements are the authority for what is *proved*; the paper must not claim more. Also check the r7 Model.lean additions (pg2, pg2Star, exists_star_class) against what Sections 1.2, 10.1 and Table 3 say about them.
(C) Labelling and certificates. Every numbered result carries a label (Lean, certified computation, solver result, prose, open) in Table 3 and in the text. Is any label wrong or missing? Is any solver result presented as if certified? Is the certificate outcome in Section 10 and Table 2 stated exactly as the records say (per-family verified counts and timeouts)? Does Section 8 avoid claiming certification it does not have?
(D) Numbers and the two-inventory check. Inventory 1: every numbered result against every numbered cross-reference (all references resolve to a printed statement of that number and kind; no two statements share a number; Table 1 and Table 2 and Table 3 agree with the text; no stale numbering). Inventory 2: the records against the paper (battery counts, certified counts, the check results). Does any sentence claim more than the records support?
(E) Prior art. Is the Prior art section correctly scoped? Is any novelty claim too strong given the cited sources ([GM14], [Pe91], [B7a], [B7c], [B9], [B-aff], [BD99], [CP19], [FMX15], [DDMR16], [FMRXZ21], [Ihr24])? Is the coverage-limits paragraph honest? Remember the gate marked the mod-(q+1) congruence and the PG(3,7) hand restrictions as EXISTS-FULL.
(F) Consistency and presentation. Cross-references, table numbering (Tables 1-3), abstract against the body, open problems against the body, and the section on what is not claimed.
(G) The computer results and the hand reductions of Section 8. Are the stated subproblem counts (4, 1, 2, 9438+9438, 13, 8, 98, 19448, 136; 8823 and 8345 eliminated), the planar/pencil check descriptions and the certification statements coherent with Section 10 and Table 2? Does the paper overstate what the prechecks eliminate?
(H) The r7 star-class addition. Does the paper describe `pg2Star` correctly (a star of a point: the q+1 = 3 lines through P0, parameter x = 1, weights the indicator of P0; called trivial in the paper's terminology)? Does Section 10.1's statement of the battery results on commit db65001 (75 statements, 7/75 layer-8 certified, mutation counts, etc.) agree with the VERIFICATION record and with itself? Any new inconsistency anywhere in the paper caused by r6/r7 edits?

OUTPUT FORMAT. Start with one line: "**Verdict: <accept | minor revision | major revision>**" and one sentence. Then a numbered list of findings, each: "**F<n> (<major|minor|informational>) — <section>.** <what is wrong> <why it matters> <the concrete fix>". Be specific and terse; quote the offending phrase. If you find no issue in a category, say so in one line at the end ("Checked: ...; no issue."). Do not invent problems; do not praise.
""")
out = intro + paper.rstrip('\n') + what
(root / 'reviews/prompt_full_r7.txt').write_text(out)
print('prompt chars', len(out))
