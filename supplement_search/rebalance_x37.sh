#!/bin/sh
# when shard a (pid 474) ends, run the second half of shard c's unfinished cubes in reverse order
while kill -0 474 2>/dev/null; do sleep 20; done
python3 - <<'PY'
done_ = {int(l.split()[1].rstrip(':')) for l in open('split_x37_s4c.log') if l.startswith('cube')}
todo = [int(c) for c in open('x37_rem_b2.txt').read().split(',') if int(c) not in done_]
half = todo[len(todo)//2:][::-1]
open('x37_rem_d.txt','w').write(','.join(map(str, half)))
print(len(todo), len(half))
PY
SIDE=both CUBES=$(cat x37_rem_d.txt) python3 q9_ord7_cubes.py 37 56 21 45 > split_x37_s4d.log 2>&1
