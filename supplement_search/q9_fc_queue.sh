#!/usr/bin/env bash
# PG(3,9), x = 36, 37: the open element types, with the flag-inequality cuts (FLAGCUTS=1).
# usage: ./q9_fc_queue.sh SECONDS LIST   (LIST: a or b, to split the work over two cores)
SECS=${1:-900}
if [ "${2:-a}" = a ]; then
  SPECS=("ord5 C1:36:$SECS" "ord3 elation:36:$SECS" "ord3 unip(2,2):36:$SECS" "ord3 unip(3,1):36:$SECS" "ord2 homology:36:$SECS" "ord2 biaxial:36:$SECS" "ord2 fpf:36:$SECS")
else
  SPECS=("ord5 C1:37:$SECS" "ord3 elation:37:$SECS" "ord3 unip(2,2):37:$SECS" "ord3 unip(3,1):37:$SECS" "ord2 homology:37:$SECS" "ord2 biaxial:37:$SECS" "ord2 fpf:37:$SECS")
fi
for s in "${SPECS[@]}"; do FLAGCUTS=1 python3 q9_strong.py "$s"; done
