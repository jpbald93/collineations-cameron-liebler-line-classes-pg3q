"""Certify the computer claims: for every instance of a family, write the OPB file, run a proof-logging PB solver
(RoundingSat), check its proof with VeriPB, record the outcome, and delete the files of verified instances.
Builds the model once per family; runs JOBS instances in parallel; resumable (verified instances are skipped).

usage: python3 cert/run_certify.py FAMILY [START END]
env:   JOBS=<n> (default: number of cores)   TIMEOUT=<s> per solver / checker call (default 36000)
       ROUNDINGSAT=<path to roundingsat>     VERIPB=<veripb command>     WORK=<dir> (default cert_runs)
       KEEP=1 keeps OPB files and proofs of verified instances        CERT_MODEL=pure for the pure model
Results: WORK/FAMILY/results.tsv with columns  instance  solver-status  check  seconds
(check = VERIFIED, VERIFY_FAILED, or NOT_CHECKED when the solver did not report UNSATISFIABLE)."""
import sys, os, subprocess, time, threading
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from instances import family, FAMILIES
fam = sys.argv[1]; a, z = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 10 ** 9)
jobs = int(os.environ.get('JOBS', os.cpu_count() or 1)); TO = int(os.environ.get('TIMEOUT', '36000'))
RS = os.environ.get('ROUNDINGSAT', 'roundingsat'); VP = os.environ.get('VERIPB', 'veripb').split()
work = os.path.join(os.environ.get('WORK', 'cert_runs'), fam); os.makedirs(work, exist_ok=True)
res_path = os.path.join(work, 'results.tsv'); lock = threading.Lock()
done = set()
if os.path.exists(res_path):
    for line in open(res_path):
        f = line.rstrip('\n').split('\t')
        if len(f) >= 3 and f[2] == 'VERIFIED': done.add(f[0])

def run(name, path):
    base = path[:-4]; t0 = time.time()
    try:
        r = subprocess.run([RS, path, f'--proof-log={base}.pbp'], capture_output=True, text=True, timeout=TO)
        out = r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        out = 's TIMEOUT'
    open(base + '.rs.log', 'w').write(out)
    st = next((l[2:].strip() for l in out.splitlines() if l.startswith('s ')), 'NONE')
    proof = next((p for p in (base + '.pbp', base + '.pbp.proof', base + '.proof') if os.path.exists(p)), None)
    check = 'NOT_CHECKED'
    if st == 'UNSATISFIABLE' and proof:
        try:
            v = subprocess.run(VP + [path, proof], capture_output=True, text=True, timeout=TO)
            vout = v.stdout + v.stderr; open(base + '.vp.log', 'w').write(vout)
            check = 'VERIFIED' if v.returncode == 0 and 'succeed' in vout.lower() else 'VERIFY_FAILED'
        except subprocess.TimeoutExpired:
            check = 'VERIFY_TIMEOUT'
    with lock:
        with open(res_path, 'a') as f: f.write(f'{name}\t{st}\t{check}\t{time.time() - t0:.0f}\n')
    print(f'{name}: {st} {check} {time.time() - t0:.0f}s', flush=True)
    if check == 'VERIFIED' and not os.environ.get('KEEP'):
        for p in (path, proof): os.remove(p)

def fixhead(text):
    """Rewrite the kit's old-style OPB header for current RoundingSat (>= 2025):
    it requires '#variable= N #constraint= C #equal= E intsize= S'; every kit constraint is an
    equality and RoundingSat/VeriPB count each equality as two inequalities, so C = 2*M."""
    lines = text.split('\n')
    h = lines[0]
    assert h.startswith('* #variable= ') and '#constraint= ' in h
    v = h.split('#variable=')[1].split()[0].strip()
    m = int(h.split('#constraint=')[1].split()[0].strip())
    lines[0] = f'* #variable= {v} #constraint= {2 * m} #equal= 0 intsize= 64'
    return '\n'.join(lines)

sem = threading.Semaphore(2 * jobs)            # at most 2*JOBS instance files on disk at a time
def task(name, path):
    try: run(name, path)
    finally: sem.release()
print(f'{fam}: {FAMILIES[fam][0]} instances, running {a}..{min(z, FAMILIES[fam][0]) - 1} with {jobs} jobs; '
      f'{len(done)} already verified', flush=True)
with ThreadPoolExecutor(jobs) as ex:
    for i, (name, text) in enumerate(family(fam)):
        if i < a: continue
        if i >= z: break
        if name in done: continue
        sem.acquire()
        path = os.path.join(work, name + '.opb'); open(path, 'w').write(fixhead(text))
        ex.submit(task, name, path)
