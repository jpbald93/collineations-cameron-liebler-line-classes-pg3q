"""Status of the hard x=37 biaxial subproblems (config, n-hat, e, s) over all q9_biax2 logs; INFEASIBLE wins."""
import glob, re
st = {}
for fn in sorted(glob.glob('q9_biax2_x37_*.log') + glob.glob('biax_mom_x37_*.log') + glob.glob('biax_mom_c*.log')):
    pend = []
    for l in open(fn):
        m = re.match(r'\s+sub nh=(\d+) e=(\d+)(?: s=(\d+))?: (\w+)', l)
        if m: pend.append((int(m.group(1)), int(m.group(2)), int(m.group(3)) if m.group(3) else None, m.group(4))); continue
        m = re.match(r'cube (\d+) ', l)
        if m:
            c = int(m.group(1))
            for nh, e, s, v in pend:
                k = (c, nh, e, s)
                if st.get(k) != 'INFEASIBLE': st[k] = v
            pend = []
    if pend:
        m = re.search(r'biax_mom_x37_c(\d)', fn)
        if m:
            c = int(m.group(1))
            for nh, e, s_, v in pend:
                k = (c, nh, e, s_)
                if st.get(k) != 'INFEASIBLE': st[k] = v
        else: print('unfinished cube in', fn, pend)
hard = {(0, 1, 1), (1, 1, 1), (2, 6, 1), (3, 6, 1)}
for c, nh, e in sorted(hard):
    whole = st.get((c, nh, e, None))
    ss = {k[3]: v for k, v in st.items() if k[:3] == (c, nh, e) and k[3] is not None}
    print(f'config {c} nh={nh} e={e}: whole={whole}; by s: {dict(sorted(ss.items()))}')
