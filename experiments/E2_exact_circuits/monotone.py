"""E7 (RQ-17): monotone versus general circuit complexity of monotone functions.

For every monotone f on n variables (non-constant, so f(0) = 0 is normal), find
the minimum number of fan-in-2 AND/OR gates (inputs uncomplemented) and
compare with C(f) over the full binary basis from E2.  Lower bounds for the
monotone basis are certified with RUP proofs checked by lib/rupcheck.cpp.

Soundness of using the symmetry-broken encoding with a restricted basis:
docs/lemmas.md L-004 carries over because deletions only compose with the
identity and the reordering step only transposes arguments of AND/OR, which
are symmetric; see the note under E7 in docs/07_experiments.md.

Usage: python3 monotone.py ../E2_exact_circuits/results_n4_ordered.json
"""
import json
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from boolfn import npn_classes, var_tt  # noqa: E402
from encode import Encoding, simulate  # noqa: E402
from pysat.solvers import Solver  # noqa: E402

MONO = [(0, 0, 1), (1, 1, 1)]  # AND, OR
HERE = os.path.dirname(os.path.abspath(__file__))


def is_monotone(f, n):
    for t in range(1 << n):
        if (f >> t) & 1:
            for j in range(n):
                if not (t >> j) & 1 and not (f >> (t | (1 << j))) & 1:
                    return False
    return True


def mono_complexity(n, f, checker, workdir):
    if f in {var_tt(n, j) for j in range(n)}:
        return 0, []
    r = 1
    while True:
        enc = Encoding(n, r, f, basis=MONO)
        with Solver(name="cadical153", bootstrap_with=enc.clauses) as s:
            if s.solve():
                gates = enc.decode(s.get_model())
                assert simulate(n, gates) == f
                assert all(op in MONO for _, _, op in gates)
                return r, gates
        cnf, prf = os.path.join(workdir, "m.cnf"), os.path.join(workdir, "m.drat")
        open(cnf, "w").write(enc.dimacs())
        assert subprocess.run(["cadical", "-q", "--no-binary", cnf, prf],
                              stdout=subprocess.DEVNULL).returncode == 20
        out = subprocess.run([checker, cnf, prf], stdout=subprocess.PIPE, text=True).stdout
        assert "VERIFIED" in out, out
        r += 1


def main():
    data = json.load(open(sys.argv[1]))
    n = data["n"]
    rep_of, classes = npn_classes(n)
    c_of = {c["rep"]: c["C"] for c in data["classes"]}
    full = (1 << (1 << n)) - 1
    work = tempfile.mkdtemp(prefix="e7_")
    checker = os.path.join(work, "rupcheck")
    subprocess.run(["g++", "-O2", "-o", checker, os.path.join(HERE, "..", "lib", "rupcheck.cpp")], check=True)
    mono = [f for f in range(1, full) if is_monotone(f, n)]   # exclude constants
    rows = []
    for f in mono:
        m, gates = mono_complexity(n, f, checker, work)
        rows.append({"f": f, "C": c_of[rep_of[f]], "Cmon": m, "circuit": gates})
    print("non-constant monotone functions of %d variables: %d (Dedekind number minus 2)" % (n, len(mono)))
    gaps = {}
    for r in rows:
        gaps[r["Cmon"] - r["C"]] = gaps.get(r["Cmon"] - r["C"], 0) + 1
    print("distribution of Cmon - C:", dict(sorted(gaps.items())))
    print("max Cmon:", max(r["Cmon"] for r in rows))
    best = sorted(rows, key=lambda r: (-(r["Cmon"] - r["C"]), r["C"], r["f"]))
    print("largest gaps (truth table hex, C, Cmon):")
    for r in best[:8]:
        print("   0x%04x  C=%d  Cmon=%d" % (r["f"], r["C"], r["Cmon"]))
    smallest = [r for r in rows if r["Cmon"] > r["C"]]
    if smallest:
        m = min(smallest, key=lambda r: (r["C"], r["Cmon"], r["f"]))
        print("a gap function of least general complexity: 0x%04x  C=%d Cmon=%d" % (m["f"], m["C"], m["Cmon"]))
    json.dump(rows, open(os.path.join(HERE, "results_monotone_n%d.json" % n), "w"))


if __name__ == "__main__":
    main()
