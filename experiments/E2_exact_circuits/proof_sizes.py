"""E6 (RQ-08): size of clausal refutations of "f has a chain with exactly r gates".

For every NPN class of 4-variable functions and every r < C(f), CaDiCaL refutes
the symmetry-broken instance; we count the lemmas (non-deletion lines) in its
proof.  These are sizes of the proofs ONE solver happened to find, i.e. upper
bounds on the shortest RUP refutation -- not lower bounds on proof size.

Usage: python3 proof_sizes.py results_n4_ordered.json
"""
import json
import os
import statistics
import subprocess
import sys
import tempfile
from collections import defaultdict
from multiprocessing import Pool

from encode import Encoding

N = None


def measure(task):
    f, c = task
    out = []
    with tempfile.TemporaryDirectory() as d:
        for r in range(1, c):
            enc = Encoding(N, r, f)
            cnf, prf = os.path.join(d, "a.cnf"), os.path.join(d, "a.drat")
            open(cnf, "w").write(enc.dimacs())
            rc = subprocess.run(["cadical", "-q", "--no-binary", cnf, prf],
                                stdout=subprocess.DEVNULL).returncode
            assert rc == 20
            lemmas = sum(1 for line in open(prf) if line.strip() and not line.startswith("d"))
            out.append((c, r, enc.nvars, len(enc.clauses), lemmas))
    return out


def main():
    global N
    data = json.load(open(sys.argv[1]))
    N = data["n"]
    tasks = [(c["rep"], c["C"]) for c in data["classes"] if c["C"] >= 2]
    with Pool(3) as pool:
        rows = [row for part in pool.map(measure, tasks, chunksize=1) for row in part]
    by_gap = defaultdict(list)
    for c, r, nv, nc, lem in rows:
        by_gap[(r, c - r)].append((nv, nc, lem))
    print("Refuting 'exactly r gates' for functions of complexity C (n = %d)" % N)
    print("%3s %8s %9s %6s %9s %14s %12s" % ("r", "C - r", "classes", "vars", "clauses", "median lemmas", "max lemmas"))
    table = []
    for (r, gap) in sorted(by_gap):
        v = by_gap[(r, gap)]
        lem = [x[2] for x in v]
        table.append({"r": r, "gap": gap, "classes": len(v), "vars": v[0][0], "clauses": v[0][1],
                      "median_lemmas": statistics.median(lem), "max_lemmas": max(lem)})
        print("%3d %8d %9d %6d %9d %14.1f %12d" % (r, gap, len(v), v[0][0], v[0][1],
                                                  statistics.median(lem), max(lem)))
    json.dump(table, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "proof_sizes.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
