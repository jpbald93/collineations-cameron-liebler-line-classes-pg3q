#!/usr/bin/env python3
"""Build the frozen full-remit review prompt from the paper and records."""
from pathlib import Path
import re
root = Path('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLPG3Q')
paper = (root / 'PAPER.md').read_text()
verif = (root / 'VERIFICATION.md').read_text()
sheet = (root / 'STATEMENT_SHEET.md').read_text()
lean = (root / 'lean/CLPG3Q/Potentials.lean').read_text()
# signatures of declarations
sigs = []
cur = []
for line in lean.splitlines():
    if re.match(r'^(theorem|lemma|def|noncomputable def|structure) ', line) or (cur and not re.match(r'^(theorem|lemma|def|noncomputable def|structure) ', line) and cur and not line.startswith('  ') and line.strip() and not cur[-1].rstrip().endswith(':=')):
        pass
# simpler: extract blocks starting at theorem/lemma up to the line containing ':= by' or ':= '
blocks = []
lines = lean.splitlines()
i = 0
while i < len(lines):
    m = re.match(r'^(theorem|lemma)\s+([A-Za-z0-9_\']+)', lines[i])
    if m:
        buf = [lines[i]]; j = i
        while ':=' not in lines[j] and j + 1 < len(lines):
            j += 1; buf.append(lines[j])
        blocks.append(m.group(2) + ' : ' + ' '.join(x.strip() for x in buf[:1] + buf[1:-1]) + ' ' + lines[j].split(':=')[0].strip())
        i = j + 1
    else:
        i += 1
sig_txt = '\n'.join('* ' + b for b in blocks)
intro = ("You are reviewing a mathematics paper for a strict, careful referee report. "
         "Read everything below and then write the report only (no preamble).\n\n"
         "THE PAPER (Markdown, house format; Tables 1 and 2):\n\n")
what = ("\n\nVERIFICATION RECORD (verbatim):\n\n" + verif +
        "\n\nSTATEMENT SHEET (labels):\n\n" + sheet +
        "\n\nLEAN DECLARATION SIGNATURES (the whole formalisation is one file of 64 lemmas/theorems plus definitions in an abstract finite incidence model):\n\n" + sig_txt +
        """

YOUR REMIT — check all of it, and report findings:

(A) Mathematics. Is every numbered statement TRUE as stated, with its hypotheses? Attack the proofs of Lemma 2.1, Proposition 2.2, Lemma 3.2, Proposition 3.3, Lemma 3.5, Theorems 4.1–4.5, Corollary 4.6, Theorem 5.2, Lemma 5.3, Theorem 5.4, Lemma 6.1, Theorems 6.2–6.5, Corollary 6.6, and the arithmetic reductions of Section 7 (the q=7 and q=9 case lists, the Table 1 entries). Look for missing hypotheses, wrong quantifiers, silently assumed non-degeneracy (q odd, q ≥ 5, x non-trivial), sign or parity slips, and unsupported steps.
(B) The Lean ↔ paper correspondence. Do the Lean declarations say exactly what the paper's Lemma 2.1, Proposition 2.2(a)–(e), Lemma 3.2, Proposition 3.3, Lemma 5.1 and the congruence parts of Theorems 6.2/6.3 say? Note any mismatch of domain (ℤ vs ℚ), of hypotheses, or of conclusion. The Lean statements are the authority for what is *proved*; the paper must not claim more.
(C) Labelling and certificates. Every numbered result carries a label (Lean, certified computation, solver result, prose, open) in Table 3 and in the text. Is any label wrong or missing? Is any solver result presented as if certified? Is the certificate outcome in Section 10 and Table 2 stated exactly as the records say (per-family verified counts and timeouts)? Does Section 8 avoid claiming certification it does not have?
(D) Numbers and the two-inventory check. Inventory 1: every numbered result against every numbered cross-reference (all references resolve to a printed statement of that number and kind; no two statements share a number; Table 1 and Table 2 and Table 3 agree with the text; no stale numbering). Inventory 2: the records against the paper (battery counts, certified counts, the check results). Does any sentence claim more than the records support?
(E) Prior art. Is the Prior art section correctly scoped? Is any novelty claim too strong given the cited sources ([GM14], [Pe91], [B7a], [B7c], [B9], [B-aff], [BD99], [CP19], [FMX15], [DDMR16], [FMRXZ21], [Ihr24])? Is the coverage-limits paragraph honest? Remember the gate marked the mod-(q+1) congruence and the PG(3,7) hand restrictions as EXISTS-FULL.
(F) Consistency and presentation. Cross-references, table numbering (Tables 1–3), abstract against the body, open problems against the body, and the section on what is not claimed.
(G) The computer results and the hand reductions of Section 8. Are the stated subproblem counts (4, 1, 2, 9438+9438, 13, 8, 98, 19448, 136; 8823 and 8345 eliminated), the planar/pencil check descriptions and the certification statements coherent with Section 10 and Table 2? Does the paper overstate what the prechecks eliminate?

OUTPUT FORMAT. Start with one line: "**Verdict: <accept | minor revision | major revision>**" and one sentence. Then a numbered list of findings, each: "**F<n> (<major|minor|informational>) — <section>.** <what is wrong> <why it matters> <the concrete fix>". Be specific and terse; quote the offending phrase. If you find no issue in a category, say so in one line at the end ("Checked: ...; no issue."). Do not invent problems; do not praise.
""")
out = intro + paper.rstrip('\n') + what
(root / 'reviews/prompt_review1.txt').write_text(out)
print('prompt chars', len(out))
