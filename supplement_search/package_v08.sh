#!/usr/bin/env bash
# Build the v0.8 package: notes, paper draft, code and logs.
set -e
cd /home/claude/acl/proj
(cd notes && pdflatex -interaction=nonstopmode proj_collineations_notes.tex >/dev/null && pdflatex -interaction=nonstopmode proj_collineations_notes.tex >/dev/null)
(cd paper && pdflatex -interaction=nonstopmode collineations_pg3q.tex >/dev/null && pdflatex -interaction=nonstopmode collineations_pg3q.tex >/dev/null)
cp notes/proj_collineations_notes.tex notes/proj_collineations_notes_v0.8.tex
rm -rf /tmp/pcv8 && mkdir -p /tmp/pcv8/projective-collineations-v0.8/notes /tmp/pcv8/projective-collineations-v0.8/paper
cp README.md *.py *.sh *.log *.json /tmp/pcv8/projective-collineations-v0.8/
cp notes/proj_collineations_notes.tex notes/proj_collineations_notes.pdf /tmp/pcv8/projective-collineations-v0.8/notes/
cp paper/collineations_pg3q.tex paper/collineations_pg3q.pdf /tmp/pcv8/projective-collineations-v0.8/paper/
rm -f /home/claude/out/projective-collineations-v0.8.zip
(cd /tmp/pcv8 && zip -q -r /home/claude/out/projective-collineations-v0.8.zip projective-collineations-v0.8)
cp notes/proj_collineations_notes.pdf "/home/claude/out/Projective collineations - working notes v0.8.pdf"
cp paper/collineations_pg3q.pdf "/home/claude/out/Collineations of CL line classes of PG(3,q) - paper draft.pdf"
unzip -l /home/claude/out/projective-collineations-v0.8.zip | tail -1
