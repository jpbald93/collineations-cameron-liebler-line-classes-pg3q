#!/usr/bin/env python3
"""Delta check prompt for revision r9 (after the Argon full review of r8)."""
from pathlib import Path
root = Path('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLPG3Q')
paper = (root / 'PAPER.md').read_text()
verif = (root / 'VERIFICATION.md').read_text()
sheet = (root / 'STATEMENT_SHEET.md').read_text()
prev = (root / 'reviews/REVIEW_FULL_R8_ARGON.md').read_text()
changes = (root / 'REVIEW_TRIAGE.md').read_text().split('## Round: full review of r8 (Argon)')[1]

head = """You are a strict referee. In your full review of revision r8 of this paper you gave the verdict
"minor revision" with findings F1-F5 (F1-F4 minor, F5 informational). The authors have revised the paper
to revision r9. Below are (1) your previous report, (2) the authors' disposition record, (3) the complete
revised paper (r9), (4) the revised verification record and the statement sheet. This is a short delta
check: for each of F1-F5 say whether it is addressed, partly addressed or not addressed (with one or two
sentences), confirm that none of your earlier points has regressed, and report only new errors or
inconsistencies introduced by these edits. Do not re-raise points you accept.

OUTPUT: first line "**Verdict: <accept | minor revision | major revision>**" and one sentence. Then a
numbered list "**D<n> (F<k>: addressed | partly addressed | not addressed).** <one or two sentences>",
then any new findings "**N<n> (<major|minor|informational>) - <section>.** ...". Do not invent problems;
do not praise.

YOUR PREVIOUS REPORT (full review of r8):
"""
mid = "\n\nDISPOSITIONS RECORDED FOR r9:\n"
out = head + prev.strip() + mid + changes.strip() + "\n\nREVISED PAPER (r9, Markdown):\n\n" + paper.rstrip('\n') + \
      "\n\nREVISED VERIFICATION RECORD:\n\n" + verif + "\n\nREVISED STATEMENT SHEET:\n\n" + sheet + "\n"
(root / 'reviews/prompt_delta_r9_argon.txt').write_text(out)
print('prompt chars', len(out))
