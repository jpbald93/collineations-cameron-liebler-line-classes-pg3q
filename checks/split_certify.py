#!/usr/bin/env python3
"""Certify an OPB instance by recursive case-splitting on variables.

A split on x_v (both x_v = 0 and x_v = 1) is a propositional tautology: if both halves are
refuted (each by a RoundingSat proof checked by VeriPB), the root instance is refuted.
usage: split_certify.py ROOT.opb WORKDIR [--timeout S] [--maxleaves N] [--maxdepth D]
Env: ROUNDINGSAT, VERIPB, and LD_LIBRARY_PATH as for the kit.
Writes WORKDIR/leaves.tsv (leaf, status, check, seconds) and WORKDIR/tree.json.
"""
import sys, os, subprocess, time, json, argparse, threading, itertools

def fix_head(text, extra=0):
    lines = text.split("\n"); h = lines[0]
    assert h.startswith("* #variable= ")
    v = h.split("#variable=")[1].split()[0].strip()
    m = int(h.split("#constraint=")[1].split()[0].strip())
    lines[0] = f"* #variable= {v} #constraint= {2*(m+extra)} #equal= 0 intsize= 64"
    return "\n".join(lines)

def add_fix(text, var, val, extra_before):
    """append +1 x{var} = {val} ; and adjust header count"""
    lines = text.rstrip("\n").split("\n")
    h = lines[0]
    v = h.split("#variable=")[1].split()[0].strip()
    m = int(h.split("#constraint=")[1].split()[0].strip())
    lines[0] = f"* #variable= {v} #constraint= {2*(m//2 + 1)} #equal= 0 intsize= 64"
    return "\n".join(lines + [f"+1 x{var} = {val} ;"])

def run_one(path, timeout, RS, VP):
    base = path[:-4]; t0 = time.time()
    try:
        r = subprocess.run([RS, path, f"--proof-log={base}.pbp"], capture_output=True, text=True, timeout=timeout)
        out = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        return "TIMEOUT", "NOT_CHECKED", time.time() - t0, None
    st = next((l[2:].strip() for l in out.splitlines() if l.startswith("s ")), "NONE")
    proof = base + ".pbp"
    if st == "UNSATISFIABLE" and os.path.exists(proof):
        try:
            v = subprocess.run(VP + [path, proof], capture_output=True, text=True, timeout=max(600, timeout))
            vout = v.stdout + v.stderr
            ok = v.returncode == 0 and "succeed" in vout.lower()
            return "UNSATISFIABLE", ("VERIFIED" if ok else "VERIFY_FAILED"), time.time() - t0, proof
        except subprocess.TimeoutExpired:
            return "UNSATISFIABLE", "VERIFY_TIMEOUT", time.time() - t0, proof
    return st, "NOT_CHECKED", time.time() - t0, None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root"); ap.add_argument("workdir")
    ap.add_argument("--timeout", type=int, default=30)
    ap.add_argument("--maxleaves", type=int, default=200)
    ap.add_argument("--maxdepth", type=int, default=20)
    ap.add_argument("--varstep", type=int, default=1)
    a = ap.parse_args()
    RS = os.environ.get("ROUNDINGSAT", "roundingsat")
    VP = os.environ.get("VERIPB", "veripb").split()
    os.makedirs(a.workdir, exist_ok=True)
    leaves = []; nodes = []
    root_text = fix_head(open(a.root).read())
    root_name = os.path.basename(a.root)
    rp = os.path.join(a.workdir, root_name)
    open(rp, "w").write(root_text)
    counter = itertools.count(1)
    lock = threading.Lock()
    leaf_count = [0]; stop = [False]

    def rec(path, text, depth, fixed, name):
        if stop[0]: return False
        st, chk, secs, proof = run_one(path, a.timeout, RS, VP)
        with lock:
            nodes.append(dict(name=name, depth=depth, status=st, check=chk, seconds=round(secs, 1)))
        if chk == "VERIFIED":
            with lock:
                leaf_count[0] += 1
                with open(os.path.join(a.workdir, "leaves.tsv"), "a") as f:
                    f.write(f"{name}\t{st}\t{chk}\t{secs:.0f}\n")
                if os.environ.get("KEEP") is None:
                    try: os.remove(proof)
                    except Exception: pass
                if leaf_count[0] >= a.maxleaves: stop[0] = True
            print(f"LEAF {name} depth {depth} VERIFIED {secs:.0f}s (leaves {leaf_count[0]})", flush=True)
            return True
        if depth >= a.maxdepth: return False
        # choose next variable not yet fixed
        v = a.varstep
        while v in fixed: v += a.varstep
        ok = True
        for val in (0, 1):
            txt = add_fix(text, v, val, len(fixed))
            nm = f"{name}_x{v}={val}"
            p = os.path.join(a.workdir, nm + ".opb")
            open(p, "w").write(txt)
            ok = rec(p, txt, depth + 1, fixed | {v}, nm) and ok
            if stop[0]: break
        return ok

    # concurrent DFS trees: split root into both halves in parallel threads at the top
    v = a.varstep
    results = {}
    def branch(val):
        txt = add_fix(root_text, v, val, 0)
        nm = f"root_x{v}={val}"
        p = os.path.join(a.workdir, nm + ".opb")
        open(p, "w").write(txt)
        results[val] = rec(p, txt, 1, {v}, nm)
    ts = [threading.Thread(target=branch, args=(val,)) for val in (0, 1)]
    for t in ts: t.start()
    for t in ts: t.join()
    json.dump(dict(root=a.root, var=v, leaves=leaves, nodes=nodes, leaf_count=leaf_count[0]),
              open(os.path.join(a.workdir, "tree.json"), "w"))
    print(f"DONE {a.root}: leaves={leaf_count[0]} nodes={len(nodes)} ok={all(results.values()) and not stop[0]}", flush=True)

if __name__ == "__main__":
    main()
