import sys
from homology_full_check import I_of, D2X, type_ok
from fractions import Fraction as Fr
q = int(sys.argv[1])
for x in [int(v) for v in sys.argv[2].split(',')]:
    NH = q*q+q+1; cnt = {'I int>=0':0, 'has c=0 type':0, 'has c=1 type (if nh>0)':0}
    surv = []
    for nh in range(NH+1):
        for kC in range(-NH, NH+1):
            sC = x - nh + (q+1)*kC
            if not (0 <= sC <= NH): continue
            I = I_of(q, x, nh, kC)
            if I.denominator != 1 or I < 0 or I > min(sC, nh)*(q+1): continue
            cnt['I int>=0'] += 1
            t0 = [e for e in range(q+2) if type_ok(q, nh, e, 0, *D2X(q, x, nh, kC, I, e, 0))]
            t1 = [e for e in range(q+2) if type_ok(q, nh, e, 1, *D2X(q, x, nh, kC, I, e, 1))]
            if t0: cnt['has c=0 type'] += 1
            if t0 and (t1 or nh == 0): cnt['has c=1 type (if nh>0)'] += 1; surv.append((nh, kC, sC, int(I), t0, t1))
    print(q, x, cnt, surv[:4])
