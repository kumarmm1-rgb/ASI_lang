"""E8 (RQ-18): exact B2 formula size of every 4-variable function.

Formula size L(f) here = minimum number of binary gates in a chain where every
gate has fan-out at most 1 (a tree over the inputs; inputs may repeat).  Leaf
count is L(f) + 1.  Compared with circuit size C(f) from E2.

Soundness of the symmetry breaking for formulas is argued in
docs/07_experiments.md (E8).  Lower bounds are RUP-certified with
lib/rupcheck.cpp; upper bounds are re-simulated and the fan-out is re-checked.

Usage: python3 formula_size.py results_n4_ordered.json [--procs P]
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from collections import Counter
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from boolfn import npn_classes  # noqa: E402
from encode import Encoding, simulate  # noqa: E402
from pysat.solvers import Solver  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKER = None


def fanout_ok(n, gates):
    reads = Counter()
    for j, k, _ in gates:
        reads[j] += 1
        reads[k] += 1
    return all(reads[g] <= 1 for g in range(n, n + len(gates)))


def work(task):
    n, f, c = task
    if c == 0:
        return f, 0, 0, 0
    work_dir = tempfile.mkdtemp(prefix="e8_")
    lemmas = 0
    r = c                      # L(f) >= C(f): a formula is a circuit
    while True:
        enc = Encoding(n, r, f, formula=True)
        with Solver(name="cadical153", bootstrap_with=enc.clauses) as s:
            if s.solve():
                gates = enc.decode(s.get_model())
                assert simulate(n, gates) == f and fanout_ok(n, gates)
                return f, r, lemmas, r - c
        cnf, prf = os.path.join(work_dir, "a.cnf"), os.path.join(work_dir, "a.drat")
        open(cnf, "w").write(enc.dimacs())
        assert subprocess.run(["cadical", "-q", "--no-binary", cnf, prf],
                              stdout=subprocess.DEVNULL).returncode == 20
        out = subprocess.run([CHECKER, cnf, prf], stdout=subprocess.PIPE, text=True).stdout
        assert "VERIFIED" in out, out
        lemmas += int(out.split(",")[1].split()[0])
        r += 1


def main():
    global CHECKER
    ap = argparse.ArgumentParser()
    ap.add_argument("results")
    ap.add_argument("--procs", type=int, default=1)
    args = ap.parse_args()
    import multiprocessing
    multiprocessing.set_start_method("fork", force=True)
    data = json.load(open(args.results))
    n = data["n"]
    CHECKER = os.path.join(tempfile.mkdtemp(prefix="e8c_"), "rupcheck")
    subprocess.run(["g++", "-O2", "-o", CHECKER, os.path.join(HERE, "..", "lib", "rupcheck.cpp")], check=True)
    _, classes = npn_classes(n)
    tasks = [(n, c["rep"], c["C"]) for c in data["classes"]]
    with Pool(args.procs) as pool:
        out = pool.map(work, tasks, chunksize=1)
    distL, gap, joint = Counter(), Counter(), Counter()
    c_of = {c["rep"]: c["C"] for c in data["classes"]}
    for f, L, _, g in out:
        w = len(classes[f])
        distL[L] += w
        gap[g] += w
        joint[(c_of[f], L)] += w
    print("formula size L(f) over all %d functions:" % sum(distL.values()), dict(sorted(distL.items())))
    print("L(f) - C(f) over all functions:", dict(sorted(gap.items())))
    print("joint (C, L) -> #functions:", dict(sorted(joint.items())))
    print("max L:", max(distL), " lower bounds RUP-certified, lemmas replayed:", sum(x[2] for x in out))
    json.dump([{"rep": f, "C": c_of[f], "L": L} for f, L, _, _ in out],
              open(os.path.join(HERE, "results_formula_n%d.json" % n), "w"))


if __name__ == "__main__":
    main()
