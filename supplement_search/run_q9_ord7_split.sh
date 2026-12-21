#!/usr/bin/env bash
# Two-sided cube split for the open order-7 cases of PG(3,9) (notes, Section 8).
#   usage: ./run_q9_ord7_split.sh CASE [CORES] [SECONDS]
#   CASE = x36  (x = 36, s_P0 = 70, n_H0 = 56)   or   x37  (x = 37, s_P0 = 56, n_H0 = 21)
# The dual cases (56,70) and (21,56) need no run. Each case has 9438 cubes; one CP-SAT worker per cube, so run one
# shard per core. Output: split_CASE_i.log, one line per cube ("cube N: INFEASIBLE|UNKNOWN|FEASIBLE t s").
# A line "!!! FEASIBLE" would be a class with an element of order 7: keep that log.
# Second pass for undecided cubes, with a longer limit:
#   grep -h UNKNOWN split_x36_*.log | sed 's/cube \([0-9]*\):.*/\1/' | paste -sd, - > unknown_x36.txt
#   FLAGCUTS=1 SIDE=both CUBES=$(cat unknown_x36.txt) python3 q9_ord7_cubes.py 36 70 56 1800 > pass2_x36.log
# (FLAGCUTS=1 adds the flag-inequality constraints: slower on easy cubes, but it decided hard cubes 36 and 196 of x36
#  in 137 s and 230 s; keep it off for the first pass)
set -eu
case "${1:-}" in
  x36) X=36; S0=70; N0=56 ;;
  x37) X=37; S0=56; N0=21 ;;
  *) echo "usage: $0 x36|x37 [CORES] [SECONDS]"; exit 1 ;;
esac
CORES=${2:-$(nproc)}; SECS=${3:-60}; TOTAL=9438
for i in $(seq 0 $((CORES - 1))); do
  A=$((i * TOTAL / CORES)); Z=$(((i + 1) * TOTAL / CORES))
  SIDE=both python3 q9_ord7_cubes.py "$X" "$S0" "$N0" "$SECS" "$A" "$Z" > "split_$1_$i.log" 2>&1 &
done
wait
echo "cubes done: $(grep -h '^cube' split_$1_*.log | wc -l) of $TOTAL"
echo "infeasible: $(grep -h 'INFEASIBLE' split_$1_*.log | wc -l)"
echo "undecided:  $(grep -h 'UNKNOWN' split_$1_*.log | wc -l)"
grep -h 'FEASIBLE' split_$1_*.log | grep -v INFEASIBLE || echo "no feasible cube"
