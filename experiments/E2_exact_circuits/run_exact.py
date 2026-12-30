"""E2: exact B2-circuit complexity of every Boolean function on n variables.

For each NPN class representative f (normal), find the least r such that the
SAT instance "f has a circuit with exactly r gates" is satisfiable.  Every
satisfying model is decoded and re-simulated independently of the encoding.

Usage: python3 run_exact.py N [--no-order] [--plain] [--out results.json]
"""
import argparse
import json
import os
import sys
import time
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from boolfn import npn_classes, var_tt  # noqa: E402
from encode import Encoding, simulate  # noqa: E402
from pysat.solvers import Solver  # noqa: E402

ARGS = None


def complexity(task):
    n, f = task
    rows = 1 << n
    full = (1 << rows) - 1
    trivial = {0} | {var_tt(n, j) for j in range(n)}
    if f in trivial or (f ^ full) in trivial:
        return f, 0, [], []
    log = []
    r = 1
    while True:
        enc = Encoding(n, r, f, plain=ARGS.plain, ordered=not ARGS.no_order)
        t0 = time.time()
        with Solver(name="cadical153", bootstrap_with=enc.clauses) as s:
            sat = s.solve()
            model = s.get_model() if sat else None
        log.append((r, sat, round(time.time() - t0, 3)))
        if sat:
            gates = enc.decode(model)
            assert simulate(n, gates) == f, "decoded circuit does not compute f"
            return f, r, gates, log
        r += 1


def main():
    global ARGS
    ap = argparse.ArgumentParser()
    ap.add_argument("n", type=int)
    ap.add_argument("--no-order", action="store_true")
    ap.add_argument("--plain", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--procs", type=int, default=4)
    ARGS = ap.parse_args()
    n = ARGS.n
    rep_of, classes = npn_classes(n)
    reps = sorted(classes)
    t0 = time.time()
    with Pool(ARGS.procs) as pool:
        results = pool.map(complexity, [(n, f) for f in reps], chunksize=1)
    dist = {}
    out = {"n": n, "mode": "plain" if ARGS.plain else ("unordered" if ARGS.no_order else "ordered"),
           "classes": []}
    for f, c, gates, log in results:
        dist[c] = dist.get(c, 0) + len(classes[f])
        out["classes"].append({"rep": f, "orbit": len(classes[f]), "C": c,
                               "circuit": gates, "log": log})
    out["distribution"] = {str(k): dist[k] for k in sorted(dist)}
    out["seconds"] = round(time.time() - t0, 1)
    print("NPN classes:", len(reps))
    print("distribution of C(f) over all %d functions:" % (1 << (1 << n)))
    for k in sorted(dist):
        print("  C = %d : %d" % (k, dist[k]))
    print("wall seconds:", out["seconds"])
    if ARGS.out:
        with open(ARGS.out, "w") as fh:
            json.dump(out, fh)


if __name__ == "__main__":
    main()
