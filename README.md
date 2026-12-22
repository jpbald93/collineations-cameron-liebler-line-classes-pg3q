# PaperCLPG3Q deposit

*Collineations of Cameron–Liebler line classes of PG(3, q), with a Lean 4 arithmetic core* (draft v1, 20 December 2026).

* `PAPER.md`, `paper.pdf`, `paper.tex` — the paper (house format) and its LaTeX source.
* `GATE.md`, `SCOUT.md` — the stage-0 prior-art gate on the frozen 44-row claim sheet and its search log.
* `STATEMENT_SHEET.md` — every numbered result and its label (Lean, certified computation, solver result, checked computation, prose, open).
* `VERIFICATION.md` — the Lean battery (layers 1–9), layers 10–15, the fresh checks, the certificate outcomes, what was not re-run.
* `LAYER13_BLIND.md`, `layer13/` — the blind re-formalization: extract, leak check, writer prompt, reply, timing.
* `LAYER14.md`, `LAYER15_CLAIMS.md` — the layer-14 restatement audit and the layer-15 claim-by-claim table from `GATE.md` (added 2026-12-22 on the r9 text).
* `REVIEW_TRIAGE.md` — the reviewer reports and the disposition of every finding.
* `reviews/` — the reviewer reports, prompts and logs.
* `lean/` — the Lean 4 sources at the pinned commit: `CLPG3Q/Potentials.lean`, `CLPG3Q/Model.lean` (`pg2 : Proj3 2`, `pg2Empty`, `pg2Star`, `exists_proj3`, `exists_class`, `pg2Star_x`, `pg2Star_line`, `exists_star_class`), `CLPG3Q.lean`; the repository files (gate.sh, tests/tamper.sh, lakefile, manifest) live in the pinned repository.
* `checks/` — the fresh checkers: `fresh_ids.py` (Lemma 2.1, Proposition 2.2, Lemma 3.2, Proposition 3.3 from the
  definition, own GF arithmetic), `spotchecks.py` (Section 7 arithmetic), `cert_receipt.py` (per-instance sha256),
  `cert_runner/` (the kit with the OPB header fix), `split_certify.py` (case-splitting driver, experiment).
* `records/` — battery reports (`records/battery_db65001/`, earlier `records/battery_d4c9ac8/`), layer-8 notes, the vacuity proof (`records/proj3_vacuity.lean`),
  precheck spot checks, fresh-check output, certificate receipts and result tables (`records/cert_runs/`), the blind Lean file.
* `supplement_certkit/` — the shipped certificate kit, unchanged.
* `supplement_search/` — the shipped search package (scripts and logs), unchanged.

Verify from a fresh unpack:

```
sha256sum -c SHA256SUMS
cd lean && bash gate.sh && bash tests/tamper.sh     # needs Lean 4.25.0 + Mathlib at the pinned rev
cd ../checks && python3 fresh_ids.py
```
