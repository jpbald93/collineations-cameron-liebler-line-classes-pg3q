"""Split a hard OPB instance into two by fixing one variable: an instance is UNSAT iff both halves are.
usage: python3 cert/split_instance.py FILE.opb VAR      (VAR: a variable number, e.g. 17 for x17)
writes FILE_x17=0.opb and FILE_x17=1.opb next to it; certify both (e.g. with roundingsat + veripb)."""
import sys
path, v = sys.argv[1], int(sys.argv[2])
lines = open(path).read().splitlines()
head = lines[0]; assert head.startswith('* #variable=')
nv, nc = head.split('#variable=')[1].split()[0], int(head.split('#constraint=')[1].split()[0])
for b in (0, 1):
    out = path[:-4] + f'_x{v}={b}.opb'
    with open(out, 'w') as f:
        f.write(f'* #variable= {nv} #constraint= {nc + 1}\n')
        f.write('\n'.join(lines[1:]) + f'\n+1 x{v} = {b} ;\n')
    print('wrote', out)
