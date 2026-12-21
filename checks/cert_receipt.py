#!/usr/bin/env python3
"""Per-instance receipt: instance name, sha256 of the OPB text (with the fixed new-format header),
solver status, verifier check and seconds, from cert_runs/FAMILY/results.tsv.
usage: cert_receipt.py FAMILY RESULTS.tsv OUT.tsv
"""
import sys, os, hashlib
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'supplement_certkit', 'cert'))
sys.path.insert(0, os.path.join(here, '..', 'supplement_certkit'))
from instances import family
fam, res, out = sys.argv[1], sys.argv[2], sys.argv[3]
best = {}
if os.path.exists(res):
    for line in open(res):
        f = line.rstrip('\n').split('\t')
        if len(f) < 4: continue
        if best.get(f[0], ('', ''))[1] != 'VERIFIED': best[f[0]] = (f[1], f[2], f[3])
rows = []
want = set(best)
for name, text in family(fam):
    if name not in want: continue
    lines = text.split('\n'); h = lines[0]
    v = h.split('#variable=')[1].split()[0].strip(); m = int(h.split('#constraint=')[1].split()[0].strip())
    lines[0] = f'* #variable= {v} #constraint= {2*m} #equal= 0 intsize= 64'
    sha = hashlib.sha256('\n'.join(lines).encode()).hexdigest()
    st, chk, sec = best.get(name, ('NOT_RUN', 'NOT_CHECKED', ''))
    rows.append(f'{name}\t{sha}\t{st}\t{chk}\t{sec}')
open(out, 'w').write('\n'.join(rows) + '\n')
print(fam, len(rows), 'instances hashed ->', out)
