#!/usr/bin/env bash
# Build the v0.9 package: notes, paper draft, code and logs.
set -e
cd /home/claude/acl/proj
(cd notes && pdflatex -interaction=nonstopmode proj_collineations_notes.tex >/dev/null && pdflatex -interaction=nonstopmode proj_collineations_notes.tex >/dev/null)
(cd paper && pdflatex -interaction=nonstopmode collineations_pg3q.tex >/dev/null && pdflatex -interaction=nonstopmode collineations_pg3q.tex >/dev/null)
cp notes/proj_collineations_notes.tex notes/proj_collineations_notes_v0.9.tex
rm -rf /tmp/pcv9 && mkdir -p /tmp/pcv9/projective-collineations-v0.9/notes /tmp/pcv9/projective-collineations-v0.9/paper
cp README.md *.py *.sh *.log *.json /tmp/pcv9/projective-collineations-v0.9/
mkdir -p /tmp/pcv9/projective-collineations-v0.9/cert && cp cert/*.py cert/README.md /tmp/pcv9/projective-collineations-v0.9/cert/
# stand-alone certificate kit: the kit plus the modules and data it imports
rm -rf /tmp/ckit && mkdir -p /tmp/ckit/cl-certificate-kit/cert
cp pg3q.py pg3group.py elementsq.py q9_ord7_cubes.py q9_biax2.py q17_x85_2s.log class_q3_x5.json class_q5_x10.json class_q5_x12.json class_q5_x13.json class_q5_x10_type4.json /tmp/ckit/cl-certificate-kit/
cp cert/*.py cert/README.md /tmp/ckit/cl-certificate-kit/cert/
cp cert/README.md /tmp/ckit/cl-certificate-kit/README.md
rm -f /home/claude/out/cl-certificate-kit.zip
(cd /tmp/ckit && zip -q -r /home/claude/out/cl-certificate-kit.zip cl-certificate-kit)
cp notes/proj_collineations_notes.tex notes/proj_collineations_notes.pdf /tmp/pcv9/projective-collineations-v0.9/notes/
cp paper/collineations_pg3q.tex paper/collineations_pg3q.pdf /tmp/pcv9/projective-collineations-v0.9/paper/
rm -f /home/claude/out/projective-collineations-v0.9.zip
(cd /tmp/pcv9 && zip -q -r /home/claude/out/projective-collineations-v0.9.zip projective-collineations-v0.9)
cp notes/proj_collineations_notes.pdf "/home/claude/out/Projective collineations - working notes v0.9.pdf"
cp paper/collineations_pg3q.pdf "/home/claude/out/Collineations of CL line classes of PG(3,q) - paper draft.pdf"
unzip -l /home/claude/out/projective-collineations-v0.9.zip | tail -1
