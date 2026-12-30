"""E3: hard for a proof system is not the same as hard to compute.

Two families of unsatisfiable CNFs with known exponential lower bounds for
resolution (Haken 1985 for the pigeonhole principle; Urquhart 1987 for Tseitin
parity formulas on expanders).  CDCL solvers produce resolution refutations,
so their conflict counts must grow exponentially on these families -- yet
both families are decided in polynomial time by a different algorithm:

  * PHP(n+1 -> n): compare two integers (pigeons vs holes).
  * Tseitin(G, charge): Gaussian elimination over GF(2).

So "the best solvers take exponential time here" is fully compatible with
"the problem is easy".  This is the reason slow algorithms are not evidence
for P != NP (mission rule 12).

Usage: python3 proof_hardness.py [--budget CONFLICTS] [--out results.json]
"""
import argparse
import itertools
import json
import math
import random
import time

import networkx as nx
from pysat.solvers import Solver


def php(holes):
    """Pigeonhole principle: holes+1 pigeons into `holes` holes (unsatisfiable)."""
    pigeons = holes + 1
    var = lambda p, h: p * holes + h + 1
    cnf = [[var(p, h) for h in range(holes)] for p in range(pigeons)]
    for h in range(holes):
        for p, q in itertools.combinations(range(pigeons), 2):
            cnf.append([-var(p, h), -var(q, h)])
    return cnf


def tseitin(graph, charge):
    """One XOR constraint per vertex: sum of incident edge variables = charge[v] (mod 2)."""
    edge_var = {frozenset(e): i + 1 for i, e in enumerate(graph.edges())}
    cnf = []
    rows = []
    for v in graph.nodes():
        vs = [edge_var[frozenset((v, u))] for u in graph.neighbors(v)]
        rows.append((vs, charge[v]))
        for signs in itertools.product((0, 1), repeat=len(vs)):
            # forbid assignments x_i = signs_i with the wrong parity
            if sum(signs) % 2 != charge[v]:
                cnf.append([-x if s else x for x, s in zip(vs, signs)])
    return cnf, rows, len(edge_var)


def gf2_solvable(rows, nvars):
    """Gaussian elimination over GF(2) on bitmask rows; True iff consistent."""
    pivots = {}
    for vs, rhs in rows:
        r = rhs << nvars  # top bit holds the right-hand side
        for x in vs:
            r ^= 1 << (x - 1)
        while True:
            low = r & ((1 << nvars) - 1)
            if low == 0:
                break
            p = low.bit_length() - 1
            if p in pivots:
                r ^= pivots[p]
            else:
                pivots[p] = r
                break
        if r == (1 << nvars):   # 0 = 1
            return False
    return True


def cdcl(cnf, budget):
    with Solver(name="minisat22", bootstrap_with=cnf) as s:
        s.conf_budget(budget)
        t0 = time.time()
        res = s.solve_limited()
        dt = time.time() - t0
        return res, s.accum_stats()["conflicts"], dt


def fit_exponent(xs, ys):
    """Least-squares slope of log2(y) against x."""
    n = len(xs)
    lx = xs
    ly = [math.log2(y) for y in ys]
    mx, my = sum(lx) / n, sum(ly) / n
    return sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=20_000_000)
    ap.add_argument("--out", default=None)
    ap.add_argument("--seed", type=int, default=20261230)
    args = ap.parse_args()
    out = {"php": [], "tseitin": []}

    print("Pigeonhole PHP(n+1 -> n): CDCL (MiniSat) conflicts")
    print("%6s %8s %10s %12s %9s" % ("holes", "vars", "clauses", "conflicts", "seconds"))
    for holes in range(3, 12):
        cnf = php(holes)
        res, conflicts, dt = cdcl(cnf, args.budget)
        status = "UNSAT" if res is False else "BUDGET"
        out["php"].append({"holes": holes, "clauses": len(cnf), "conflicts": conflicts,
                           "seconds": round(dt, 3), "status": status})
        print("%6d %8d %10d %12d %9.2f  %s" % (holes, holes * (holes + 1), len(cnf), conflicts, dt, status),
              flush=True)
        if status == "BUDGET":
            break
    done = [r for r in out["php"] if r["status"] == "UNSAT" and r["holes"] >= 5]
    if len(done) >= 3:
        slope = fit_exponent([r["holes"] for r in done], [r["conflicts"] for r in done])
        out["php_log2_slope"] = slope
        print("  least-squares fit (holes >= 5): conflicts ~ 2^(%.2f * holes)" % slope)
    print("  polynomial-time decision: %d pigeons > %d holes -> unsatisfiable (one comparison)\n"
          % (holes + 1, holes))

    rng = random.Random(args.seed)
    print("Tseitin parity formulas on random 3-regular graphs, odd total charge (unsatisfiable)")
    print("%6s %6s %8s %14s %12s %12s" % ("verts", "vars", "clauses", "med conflicts", "cdcl sec", "gauss sec"))
    stop = False
    for nverts in range(10, 80, 4):
        confl, tc, tg = [], [], []
        for _ in range(7):
            g = nx.random_regular_graph(3, nverts, seed=rng.randrange(1 << 30))
            while not nx.is_connected(g):
                g = nx.random_regular_graph(3, nverts, seed=rng.randrange(1 << 30))
            charge = {v: 0 for v in g.nodes()}
            charge[0] = 1
            cnf, rows, nvars = tseitin(g, charge)
            t0 = time.time()
            consistent = gf2_solvable(rows, nvars)
            tg.append(time.time() - t0)
            assert consistent is False
            res, conflicts, dt = cdcl(cnf, args.budget // 4)
            if res is not False:
                stop = True
                break
            confl.append(conflicts)
            tc.append(dt)
        if stop:
            print("%6d   CDCL exceeded the conflict budget; Gaussian elimination: %.5f s"
                  % (nverts, sum(tg) / len(tg)))
            break
        confl.sort()
        med = confl[len(confl) // 2]
        out["tseitin"].append({"vertices": nverts, "vars": nvars, "clauses": len(cnf),
                               "median_conflicts": med, "cdcl_seconds": sum(tc) / len(tc),
                               "gauss_seconds": sum(tg) / len(tg)})
        print("%6d %6d %8d %14d %12.3f %12.5f" % (nverts, nvars, len(cnf), med,
              sum(tc) / len(tc), sum(tg) / len(tg)), flush=True)
    rows_fit = [r for r in out["tseitin"] if r["vertices"] >= 18]
    if len(rows_fit) >= 3:
        slope = fit_exponent([r["vertices"] for r in rows_fit], [r["median_conflicts"] for r in rows_fit])
        out["tseitin_log2_slope"] = slope
        print("  least-squares fit (verts >= 18): median conflicts ~ 2^(%.3f * vertices)" % slope)
    if args.out:
        with open(args.out, "w") as fh:
            json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
