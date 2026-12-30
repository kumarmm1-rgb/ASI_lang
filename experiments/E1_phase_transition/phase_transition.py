"""E1: satisfiability threshold and hardness peak of uniform random 3-SAT.

For each (n, alpha) draw `trials` formulas with m = round(alpha * n) clauses,
each clause on 3 distinct variables with independent random signs, and solve
with a CDCL solver (MiniSat 2.2 via PySAT).  Records the fraction satisfiable
and the median number of conflicts.

This measures the behaviour of ONE algorithm family on ONE distribution.  It
is evidence about neither worst-case complexity nor P vs NP.

Usage: python3 phase_transition.py [--out results.json]
"""
import argparse
import json
import random
import statistics

from pysat.solvers import Solver


def random_3sat(n, m, rng):
    clauses = []
    for _ in range(m):
        vs = rng.sample(range(1, n + 1), 3)
        clauses.append([v if rng.random() < 0.5 else -v for v in vs])
    return clauses


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--trials", type=int, default=200)
    ap.add_argument("--seed", type=int, default=20261230)
    args = ap.parse_args()
    rng = random.Random(args.seed)
    alphas = [3.0, 3.5, 3.8, 4.0, 4.1, 4.2, 4.27, 4.3, 4.4, 4.5, 4.7, 5.0, 5.5, 6.0]
    sizes = [50, 100, 150, 200, 250]
    rows = []
    print("%5s %6s %8s %12s %12s" % ("n", "alpha", "P(sat)", "med_confl", "mean_confl"))
    for n in sizes:
        for alpha in alphas:
            m = round(alpha * n)
            sat_count = 0
            conflicts = []
            for _ in range(args.trials):
                cnf = random_3sat(n, m, rng)
                with Solver(name="minisat22", bootstrap_with=cnf) as s:
                    sat_count += bool(s.solve())
                    conflicts.append(s.accum_stats()["conflicts"])
            row = {"n": n, "alpha": alpha, "m": m, "trials": args.trials,
                   "p_sat": sat_count / args.trials,
                   "median_conflicts": statistics.median(conflicts),
                   "mean_conflicts": statistics.mean(conflicts)}
            rows.append(row)
            print("%5d %6.2f %8.3f %12.1f %12.1f" % (n, alpha, row["p_sat"],
                  row["median_conflicts"], row["mean_conflicts"]), flush=True)
    if args.out:
        with open(args.out, "w") as fh:
            json.dump({"seed": args.seed, "solver": "minisat22", "rows": rows}, fh, indent=1)


if __name__ == "__main__":
    main()
