#!/usr/bin/env python3
"""Delta review prompt for revision r8 (after the full r7 review of Astra)."""
from pathlib import Path
root = Path('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLPG3Q')
paper = (root / 'PAPER.md').read_text()
verif = (root / 'VERIFICATION.md').read_text()
sheet = (root / 'STATEMENT_SHEET.md').read_text()
changes = (root / 'REVIEW_TRIAGE.md').read_text().split('## Round: full review of r7 (Astra)')[1]

head = """You are a strict referee. In your previous report (the full review of revision r7 of this paper)
you gave a verdict of major revision and 15 findings F1-F15. The authors have revised the paper to
revision r8. Below are (1) your dispositions as recorded by the authors, (2) the complete revised
paper (r8), (3) the revised verification record and the statement sheet. This is a delta review:
check whether each of F1-F15 is addressed (applied, partly applied, not applied), and report any new
error or inconsistency introduced by the revision. Do not re-raise a finding that is resolved.

OUTPUT: first line "**Verdict: <accept | minor revision | major revision>**" and one sentence. Then a
numbered list: "**D<n> (F<k>: addressed | partly addressed | not addressed).** <one or two sentences>"
for each finding you have anything to say about; then any new findings in the form
"**N<n> (<major|minor|informational>) - <section>.** ...". Do not invent problems; do not praise.

DISPOSITIONS RECORDED FOR r8:
"""
out = head + changes.strip() + "\n\nREVISED PAPER (r8, Markdown):\n\n" + paper.rstrip('\n') + \
      "\n\nREVISED VERIFICATION RECORD:\n\n" + verif + "\n\nREVISED STATEMENT SHEET:\n\n" + sheet + "\n"
(root / 'reviews/prompt_delta_r8.txt').write_text(out)
print('prompt chars', len(out))
