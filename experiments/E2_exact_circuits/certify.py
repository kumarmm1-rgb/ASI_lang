"""Certify the lower bounds of E2 with independently checked proofs.

For every NPN class with claimed complexity C and every r < C, write the CNF
"f has a circuit with exactly r gates", let CaDiCaL refute it while emitting a
clausal proof, and replay that proof with experiments/lib/rupcheck.cpp (a
checker that shares no code with the solver).  The claimed upper bound is
re-checked by simulating the stored circuit.

Usage: python3 certify.py results.json [--plain] [--workdir DIR]
  default   symmetry-broken encoding at every r = 1..C-1   (needs lemma L-004)
  --plain   plain encoding at r = C-1 only                 (needs only L-003)
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from boolfn import var_tt  # noqa: E402
from encode import Encoding, simulate  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = None
ARGS = None


def certify(task):
    n, f, c, circuit, workdir = task
    full = (1 << (1 << n)) - 1
    if c == 0:
        trivial = {0} | {var_tt(n, j) for j in range(n)}
        if f not in trivial and (f ^ full) not in trivial:
            return f, False, "claimed C = 0 but f is not trivial", 0
    if c > 0:
        assert simulate(n, [(j, k, tuple(op)) for j, k, op in circuit]) == f
        assert len(circuit) == c
    lemmas = 0
    refuted = 0
    sizes = range(c - 1, c) if ARGS.plain else range(1, c)
    for r in sizes:
        if r < 1:
            continue
        enc = Encoding(n, r, f, plain=ARGS.plain)
        cnf = os.path.join(workdir, "f%d_r%d.cnf" % (f, r))
        prf = os.path.join(workdir, "f%d_r%d.drat" % (f, r))
        with open(cnf, "w") as fh:
            fh.write(enc.dimacs())
        res = subprocess.run(["cadical", "-q", "--no-binary", cnf, prf],
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if res.returncode != 20:
            return f, False, "solver did not report UNSAT at r=%d (rc=%d)" % (r, res.returncode), refuted
        chk = subprocess.run([CHECKER, cnf, prf], stdout=subprocess.PIPE, text=True)
        if chk.returncode != 0 or "VERIFIED" not in chk.stdout:
            return f, False, "checker rejected r=%d: %s" % (r, chk.stdout.strip()), refuted
        lemmas += int(chk.stdout.split(",")[1].split()[0])
        refuted += 1
        os.remove(cnf)
        os.remove(prf)
    return f, True, lemmas, refuted


def main():
    global CHECKER, ARGS
    ap = argparse.ArgumentParser()
    ap.add_argument("results")
    ap.add_argument("--plain", action="store_true")
    ap.add_argument("--workdir", default=None)
    ap.add_argument("--procs", type=int, default=4)
    ARGS = ap.parse_args()
    # Workers read the module globals ARGS and CHECKER, which requires fork.
    import multiprocessing
    multiprocessing.set_start_method("fork", force=True)
    workdir = ARGS.workdir or tempfile.mkdtemp(prefix="e2cert_")
    os.makedirs(workdir, exist_ok=True)
    CHECKER = os.path.join(workdir, "rupcheck")
    subprocess.run(["g++", "-O2", "-o", CHECKER,
                    os.path.join(HERE, "..", "lib", "rupcheck.cpp")], check=True)
    data = json.load(open(ARGS.results))
    n = data["n"]
    covered = sum(c["orbit"] for c in data["classes"])
    if covered != 1 << (1 << n):
        print("FAILED: class orbits cover %d functions, expected %d" % (covered, 1 << (1 << n)))
        sys.exit(1)
    tasks = [(n, c["rep"], c["C"], c["circuit"], workdir) for c in data["classes"]]
    with Pool(ARGS.procs) as pool:
        out = pool.map(certify, tasks, chunksize=1)
    bad = [(f, msg) for f, ok, msg, _ in out if not ok]
    total = sum(msg for f, ok, msg, _ in out if ok)
    refuted = sum(k for _, _, _, k in out)
    print("mode:", "plain (r = C-1)" if ARGS.plain else "symmetry-broken (all r < C)")
    print("class orbits cover all %d functions" % covered)
    print("classes certified: %d / %d" % (len(out) - len(bad), len(out)))
    print("UNSAT instances refuted and checked:", refuted)
    print("total RUP lemmas replayed:", total)
    for f, msg in bad:
        print("  FAILED rep=%d: %s" % (f, msg))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
