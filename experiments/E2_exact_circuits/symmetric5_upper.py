"""E9b: upper bounds for the symmetric 5-variable functions of E9.

Plain encoding (satisfiable at r iff C(f) <= r, docs/lemmas.md L-004
Corollary), queried DOWNWARD from r = RMAX with a time limit: each circuit
found is decoded and re-simulated, and the search continues at r - 1 until a
query is UNSAT, times out, or r reaches the certified lower bound.  Gives an
upper bound (the exact value when it meets the lower bound from symmetric5.py).

Usage: python3 symmetric5_upper.py [--budget SECONDS] [--rmax R]
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from encode import Encoding, simulate  # noqa: E402
from symmetric5 import FUNCS, N  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=600)
    ap.add_argument("--rmax", type=int, default=13)
    args = ap.parse_args()
    full = (1 << (1 << N)) - 1
    out = []
    for name, f in FUNCS[1:]:
        normal = f if not f & 1 else f ^ full
        best = None
        for r in range(args.rmax, 7, -1):
            enc = Encoding(N, r, normal, plain=True)
            with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as fh:
                fh.write(enc.dimacs())
            res = subprocess.run(["cadical", "-q", "-t", str(args.budget), fh.name],
                                 stdout=subprocess.PIPE, text=True)
            os.remove(fh.name)
            if res.returncode != 10:
                print("%-34s r = %d: %s" % (name, r, "UNSAT (plain; solver only)" if res.returncode == 20 else "timeout"), flush=True)
                break
            model = [int(x) for line in res.stdout.splitlines() if line.startswith("v")
                     for x in line[1:].split() if x != "0"]
            gates = enc.decode(model)
            assert simulate(N, gates) == normal and len(gates) == r
            best = (r, gates)
            print("%-34s circuit with %d gates found (plain encoding)" % (name, r), flush=True)
        out.append({"name": name, "f": f, "upper": best[0] if best else None, "circuit": best[1] if best else None})
        json.dump(out, open(os.path.join(HERE, "results_symmetric_n5_upper.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
