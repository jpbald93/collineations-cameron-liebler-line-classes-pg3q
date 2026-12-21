#!/usr/bin/env bash
# Build the v0.7 package: notes, paper draft, code and logs.
set -e
cd /home/claude/acl/proj
(cd notes && pdflatex -interaction=nonstopmode proj_collineations_notes.tex >/dev/null && pdflatex -interaction=nonstopmode proj_collineations_notes.tex >/dev/null)
(cd paper && pdflatex -interaction=nonstopmode collineations_pg3q.tex >/dev/null && pdflatex -interaction=nonstopmode collineations_pg3q.tex >/dev/null)
cp notes/proj_collineations_notes.tex notes/proj_collineations_notes_v0.7.tex
rm -rf /tmp/pcv7 && mkdir -p /tmp/pcv7/projective-collineations-v0.7/notes /tmp/pcv7/projective-collineations-v0.7/paper
cp README.md *.py *.sh *.log *.json /tmp/pcv7/projective-collineations-v0.7/
cp notes/proj_collineations_notes.tex notes/proj_collineations_notes.pdf /tmp/pcv7/projective-collineations-v0.7/notes/
cp paper/collineations_pg3q.tex paper/collineations_pg3q.pdf /tmp/pcv7/projective-collineations-v0.7/paper/
rm -f /home/claude/out/projective-collineations-v0.7.zip
(cd /tmp/pcv7 && zip -q -r /home/claude/out/projective-collineations-v0.7.zip projective-collineations-v0.7)
cp notes/proj_collineations_notes.pdf "/home/claude/out/Projective collineations - working notes v0.7.pdf"
cp paper/collineations_pg3q.pdf "/home/claude/out/Collineations of CL line classes of PG(3,q) - paper draft.pdf"
unzip -l /home/claude/out/projective-collineations-v0.7.zip | tail -1
