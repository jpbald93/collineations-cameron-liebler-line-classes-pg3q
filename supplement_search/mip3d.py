#!/usr/bin/env python3
"""Experiment: the same 3D orbit model as ext3d.py (e3/e3_int.py build(), k fixed on the plane), translated from the
CP-SAT proto to a MIP and solved with HiGHS.  Integer variables that occur in products, element or table constraints
get a one-hot encoding.
usage: python3 mip3d.py REPS_FILE N SECONDS"""
import sys, os, json, time
_here = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [_here, os.path.join(_here, '..', 'e3'), os.path.join(_here, '..', 'cnf')]
try:
    from ext3d import kmap
except ImportError:
    kmap = None
import highspy

FAMS = 'line,plane,dir,global,flag,lineid,point,sieve,cong,plane2,star'.split(',')

def to_mip(proto, secs):
    h = highspy.Highs(); h.setOptionValue('output_flag', False); h.setOptionValue('time_limit', float(secs))
    inf = highspy.kHighsInf
    ncol = 0; dom = []
    def addcol(lo, hi, integer=True):
        nonlocal ncol
        h.addCol(0.0, float(lo), float(hi), 0, [], [])
        if integer and not os.environ.get('LPONLY'): h.changeColIntegrality(ncol, highspy.HighsVarType.kInteger)
        ncol += 1; return ncol - 1
    for v in proto.variables:
        d = list(v.domain)
        if len(d) != 2: raise ValueError('multi-interval domain')
        dom.append((d[0], d[1])); addcol(d[0], d[1])
    def row(lo, hi, terms):
        idx = [i for i, _ in terms]; val = [float(c) for _, c in terms]
        h.addRow(float(lo), float(hi), len(idx), idx, val)
    onehot = {}; tables = []
    def oh(v):                                   # one-hot binaries of variable v: {value: column}
        if v not in onehot:
            lo, hi = dom[v]; z = {a: addcol(0, 1) for a in range(lo, hi + 1)}
            row(1, 1, [(c, 1) for c in z.values()]); row(0, 0, [(v, 1)] + [(c, -a) for a, c in z.items()])
            onehot[v] = z
        return onehot[v]
    def ref(i):                                  # proto literal/variable index -> (column, sign)
        return (i, 1) if i >= 0 else (-i - 1, -1)
    def lin_expr(e):                             # LinearExpressionProto -> (terms, offset)
        return [(ref(v)[0], c * ref(v)[1]) for v, c in zip(e.vars, e.coeffs)], e.offset
    for ct in proto.constraints:
        if ct.enforcement_literal: raise ValueError('enforcement literal')
        kind = ct.WhichOneof('constraint')
        if kind == 'linear':
            d = list(ct.linear.domain)
            if len(d) != 2: raise ValueError('linear multi-domain')
            terms = [(ref(v)[0], c * ref(v)[1]) for v, c in zip(ct.linear.vars, ct.linear.coeffs)]
            row(d[0] if d[0] > -2**62 else -inf, d[1] if d[1] < 2**62 else inf, terms)
        elif kind == 'int_prod':
            ex = list(ct.int_prod.exprs); tg = ct.int_prod.target
            if len(ex) != 2 or list(ex[0].vars) != list(ex[1].vars) or len(ex[0].vars) != 1: raise ValueError('prod')
            v = ex[0].vars[0]; a0, b0 = ex[0].coeffs[0], ex[0].offset; a1, b1 = ex[1].coeffs[0], ex[1].offset
            z = oh(v); tt, to = lin_expr(tg)
            row(-to, -to, tt + [(c, -(a0 * a + b0) * (a1 * a + b1)) for a, c in z.items()])
        elif kind == 'element':
            el = ct.element
            if not el.HasField('linear_index'): raise ValueError('old element')
            ie = el.linear_index
            if len(ie.vars) != 1: raise ValueError('element index')
            v = ie.vars[0]; z = oh(v); tt, to = lin_expr(el.linear_target)
            terms = list(tt); rhs = -to
            for a, c in z.items():
                i = ie.coeffs[0] * a + ie.offset
                if 0 <= i < len(el.exprs):
                    e = el.exprs[i]
                    if e.vars: raise ValueError('element with variable entries')
                    terms.append((c, -e.offset))
                else:
                    row(0, 0, [(c, 1)])                       # index out of range: value forbidden
            row(rhs, rhs, terms)
        elif kind == 'table':
            tb = ct.table
            if tb.exprs:
                cols = []
                for e in tb.exprs:
                    if len(e.vars) != 1 or e.coeffs[0] != 1 or e.offset != 0: raise ValueError('table expr')
                    cols.append(e.vars[0])
            else:
                cols = list(tb.vars)
            n = len(cols); tups = [tuple(tb.values[i:i + n]) for i in range(0, len(tb.values), n)]
            if tb.negated: raise ValueError('negated table')
            if n == 1:
                z = oh(cols[0]); ok = {t[0] for t in tups}
                for a, c in z.items():
                    if a not in ok: row(0, 0, [(c, 1)])
            else:
                ts = [addcol(0, 1) for _ in tups]; row(1, 1, [(c, 1) for c in ts]); tables.append((cols, tups, ts))
                for p, v in enumerate(cols): row(0, 0, [(v, 1)] + [(c, -t[p]) for c, t in zip(ts, tups)])
        else:
            raise ValueError('unsupported constraint ' + kind)
    h._meta = (onehot, tables)
    return h, ncol

if __name__ == '__main__':
    if sys.argv[1] == '--partial':          # python3 mip3d.py --partial FILE.json SECONDS  (e.g. a cube of plane types)
        os.environ['PARTIAL'] = sys.argv[2]; n = sys.argv[2]; secs = float(sys.argv[3])
    else:
        reps, n, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
        O = [int(v) for v in [l for l in open(reps) if l.startswith('REP')][n].split('O =')[1].split('copies')[0].split()]
        j, k = kmap(O); fn = f'/tmp/mip3d_{os.getpid()}.json'; json.dump({'k': k}, open(fn, 'w')); os.environ['PARTIAL'] = fn
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        import e3_int
        m = e3_int.build('homology', 36, FAMS)[0]
    from ortools.sat import cp_model_pb2
    pf = f'/tmp/mip3d_{os.getpid()}.pb'; m.ExportToFile(pf); pr = cp_model_pb2.CpModelProto(); pr.ParseFromString(open(pf, 'rb').read())
    t0 = time.time(); h, ncol = to_mip(pr, secs); tb = time.time() - t0
    h.run(); st = h.modelStatusToString(h.getModelStatus())
    info = h.getInfo()
    print(f'config {n}: MIP {st}  cols {ncol} rows {h.getNumRow()} build {tb:.1f}s solve {time.time() - t0 - tb:.1f}s nodes {info.mip_node_count}', flush=True)
