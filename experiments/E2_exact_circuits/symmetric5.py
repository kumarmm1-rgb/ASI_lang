"""E9 (RQ-01): exact B2 circuit complexity of selected symmetric 5-variable functions.

For r = (essential variables - 1), ... query the symmetry-broken encoding
"exactly r gates" with the CaDiCaL executable (time limit T seconds per query).
* UNSAT answers are certified: CaDiCaL writes a clausal proof, replayed by
  lib/rupcheck.cpp.  By L-004 Claim B, UNSAT at every r below the first SAT r
  proves C(f) = that r.
* The SAT answer is decoded and re-simulated.
* If a query times out, only the bound "C(f) > last certified r" is reported.

Usage: python3 symmetric5.py [--budget SECONDS]
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from encode import Encoding, simulate  # noqa: E402

N = 5
HERE = os.path.dirname(os.path.abspath(__file__))


def sym(pred):
    return sum(1 << t for t in range(1 << N) if pred(bin(t).count("1")))


FUNCS = [
    ("PARITY5 (sanity: C = 4)", sym(lambda w: w % 2 == 1)),
    ("MOD3_5 = [|x| = 0 mod 3]", sym(lambda w: w % 3 == 0)),
    ("EXACT2_5 = [|x| = 2]", sym(lambda w: w == 2)),
    ("MOD3_5 shifted = [|x| = 1 mod 3]", sym(lambda w: w % 3 == 1)),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=900)
    args = ap.parse_args()
    work = tempfile.mkdtemp(prefix="e9_")
    checker = os.path.join(work, "rupcheck")
    subprocess.run(["g++", "-O2", "-o", checker, os.path.join(HERE, "..", "lib", "rupcheck.cpp")], check=True)
    full = (1 << (1 << N)) - 1
    results = []
    for name, f in FUNCS:
        normal = f if not f & 1 else f ^ full     # C(not f) = C(f)
        r, certified_below, status, circuit, lemmas = N - 1, None, None, None, 0
        t0 = time.time()
        while True:
            enc = Encoding(N, r, normal)
            cnf, prf = os.path.join(work, "a.cnf"), os.path.join(work, "a.drat")
            open(cnf, "w").write(enc.dimacs())
            res = subprocess.run(["cadical", "-q", "-t", str(args.budget), "--no-binary", cnf, prf],
                                 stdout=subprocess.PIPE, text=True)
            if res.returncode == 10:
                model = [int(x) for line in res.stdout.splitlines() if line.startswith("v")
                         for x in line[1:].split() if x != "0"]
                circuit = enc.decode(model)
                assert simulate(N, circuit) == normal
                status = ("exact: C = %d (r < %d excluded by L-006(a); every r in [%d, %d] refuted, RUP-certified)"
                          % (r, N - 1, N - 1, r - 1)) if r > N - 1 else \
                         "exact: C = %d (matches the bound of L-006(a); no refutation needed)" % r
                break
            if res.returncode == 20:
                chk = subprocess.run([checker, cnf, prf], stdout=subprocess.PIPE, text=True).stdout
                assert "VERIFIED" in chk, chk
                lemmas += int(chk.split(",")[1].split()[0])
                certified_below = r
                print("  %s: r = %d refuted and certified (%.0f s so far)" % (name, r, time.time() - t0), flush=True)
                r += 1
                continue
            status = "bound only: C > %s (query at r = %d timed out after %d s)" % (certified_below, r, args.budget)
            break
        print("%-34s %s   [%.0f s, %d lemmas]" % (name, status, time.time() - t0, lemmas), flush=True)
        results.append({"name": name, "f": f, "status": status, "circuit": circuit,
                        "certified_unsat_up_to": certified_below, "lemmas": lemmas})
        json.dump(results, open(os.path.join(HERE, "results_symmetric_n5.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
