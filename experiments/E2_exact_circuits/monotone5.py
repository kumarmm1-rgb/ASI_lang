"""E7 at n = 5: does negation ever help a monotone function of 5 variables?

For each non-constant monotone f on 5 variables up to permutation of inputs
(208 classes), compute Cmon(f) (AND/OR gates) exactly, then ask whether a
full-B2 chain with Cmon(f) - 1 gates exists.

* A "gap" (SAT at Cmon - 1 over B2) is certified by the decoded circuit,
  re-simulated: no solver trust needed.
* "No gap" needs UNSAT over B2 for EVERY r in [ess - 1, Cmon - 1] with the
  symmetry-broken encoding (one UNSAT at Cmon - 1 is not enough: that
  encoding is not monotone in r).  Reported only when every query finishes
  within the time budget; not RUP-certified here.
* Cmon itself: SAT witness re-simulated; the UNSAT steps below it are not
  RUP-certified in this script (they are at n = 4 in monotone.py).

Usage: python3 monotone5.py [--budget SECONDS] [--procs P]
"""
import argparse
import itertools
import json
import os
import sys
import subprocess
import tempfile
import time
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from encode import Encoding, simulate  # noqa: E402

N = 5
MONO = [(0, 0, 1), (1, 1, 1)]
HERE = os.path.dirname(os.path.abspath(__file__))
BUDGET = 600


def monotone_functions(n):
    """All monotone truth tables on n variables; row t has x_j = (t >> j) & 1."""
    if n == 0:
        return [0, 1]
    prev = monotone_functions(n - 1)
    half = 1 << (n - 1)
    out = []
    for f0 in prev:
        for f1 in prev:
            if f0 & ~f1 == 0:        # f0 <= f1 pointwise: f = f0 when x_{n-1}=0, f1 when 1
                out.append(f0 | (f1 << half))
    return out


def perm_maps(n):
    maps = []
    for perm in itertools.permutations(range(n)):
        idx = []
        for t in range(1 << n):
            v = 0
            for j in range(n):
                if (t >> j) & 1:
                    v |= 1 << perm[j]
            idx.append(v)
        maps.append(idx)
    return maps


def canon(f, maps):
    best = None
    for idx in maps:
        g = 0
        for t, s in enumerate(idx):
            if (f >> s) & 1:
                g |= 1 << t
        best = g if best is None or g < best else best
    return best


def solve(enc, budget):
    """Return ('sat', model) / ('unsat', None) / ('unknown', None).

    Uses the CaDiCaL executable with its own time limit (-t), because the
    PySAT CaDiCaL binding cannot be interrupted.
    """
    with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as fh:
        fh.write(enc.dimacs())
        path = fh.name
    try:
        res = subprocess.run(["cadical", "-q", "-t", str(int(budget)), path],
                             stdout=subprocess.PIPE, text=True)
    finally:
        os.remove(path)
    if res.returncode == 10:
        model = [int(x) for line in res.stdout.splitlines() if line.startswith("v")
                 for x in line[1:].split() if x != "0"]
        return "sat", model
    if res.returncode == 20:
        return "unsat", None
    return "unknown", None


def essential(f, n):
    return sum(1 for j in range(n)
               if any(((f >> t) & 1) != ((f >> (t ^ (1 << j))) & 1) for t in range(1 << n)))


def b2_sweep(f, ess, lo, hi):
    """Query the symmetry-broken B2 encoding at every r in [lo, hi], ascending.

    Soundness: by L-004 Claim B the instance is SAT at r = C(f).  So if every
    r in [ess - 1, Cmon - 1] is UNSAT, then C(f) is not below Cmon (it is at
    least ess - 1 by L-006(a), applied to the essential variables).  A single
    UNSAT at Cmon - 1 would NOT suffice: the symmetry-broken instance is not
    monotone in r (session-1 second review).
    Returns (status, r, circuit) with status in {'gap', 'all_unsat', 'unknown'}.
    """
    for r in range(lo, hi + 1):
        enc = Encoding(N, r, f)
        st, model = solve(enc, BUDGET)
        if st == "sat":
            gates = enc.decode(model)
            assert simulate(N, gates) == f
            return "gap", r, gates
        if st == "unknown":
            return "unknown", r, None
    return "all_unsat", hi, None


def finish(out, f, ess, cmon, lo):
    """Fill in the gap status for a class whose Cmon is known."""
    if cmon - 1 < ess - 1:
        out.update(gap=False, status="no gap (Cmon = trivial bound)", format=2)
        return out
    st, r, gates = b2_sweep(f, ess, lo, cmon - 1)
    if st == "gap":
        out.update(gap=True, C=r, b2_circuit=gates,
                   status="GAP: B2 circuit with %d < Cmon gates" % r)
    elif st == "unknown":
        out.update(gap=None, refuted_below=r,
                   status="unknown (B2 query at r=%d timed out; r < %d refuted)" % (r, r))
    else:
        out.update(gap=False, status="no gap (B2 UNSAT for every r in [%d, %d], solver only)" % (ess - 1, cmon - 1))
    out["format"] = 2
    return out


def work(task):
    f, prior = task
    t0 = time.time()
    ess = essential(f, N)
    if prior is not None:
        # Old-format entry: Cmon known; old status tells what is known at Cmon - 1.
        out = dict(prior)
        cmon = out["Cmon"]
        old = out["status"]
        if cmon - 1 < ess - 1 or old.startswith("trivial") or old.startswith("GAP"):
            out["seconds"] = round(time.time() - t0, 1)
            return out
        if old.startswith("no gap (B2 UNSAT at Cmon-1"):
            # Cmon - 1 already UNSAT: sweep only [ess - 1, Cmon - 2].
            if cmon - 2 >= ess - 1:
                st, r, gates = b2_sweep(f, ess, ess - 1, cmon - 2)
            else:
                st, r, gates = "all_unsat", None, None
            if st == "gap":
                out.update(gap=True, C=r, b2_circuit=gates, status="GAP: B2 circuit with %d < Cmon gates" % r)
            elif st == "unknown":
                out.update(gap=None, status="unknown (B2 query at r=%d timed out; Cmon-1 UNSAT)" % r)
            else:
                out.update(gap=False, status="no gap (B2 UNSAT for every r in [%d, %d], solver only)" % (ess - 1, cmon - 1))
        else:  # old 'unknown' at Cmon - 1: sweep below it, where a gap is still possible
            st, r, gates = b2_sweep(f, ess, ess - 1, cmon - 2) if cmon - 2 >= ess - 1 else ("all_unsat", None, None)
            if st == "gap":
                out.update(gap=True, C=r, b2_circuit=gates, status="GAP: B2 circuit with %d < Cmon gates" % r)
            elif st == "unknown":
                out.update(gap=None, status="unknown (B2 query at r=%d timed out)" % r)
            else:
                out.update(gap=None, status="unknown (r < %d refuted; B2 query at Cmon-1 timed out)" % (cmon - 1))
        out["format"] = 2
        out["seconds"] = round((out.get("seconds") or 0) + time.time() - t0, 1)
        return out
    if ess <= 1:
        return {"f": f, "Cmon": 0, "gap": False, "status": "trivial", "format": 2}
    r = ess - 1                       # L-006(a) on the essential variables
    while True:
        st, model = solve(Encoding(N, r, f, basis=MONO), BUDGET)
        if st == "sat":
            gates = Encoding(N, r, f, basis=MONO).decode(model)
            assert simulate(N, gates) == f
            cmon, mono_circ = r, gates
            break
        if st == "unknown":
            return {"f": f, "Cmon": None, "status": "timeout in monotone search at r=%d" % r}
        r += 1
    out = {"f": f, "Cmon": cmon, "mono_circuit": mono_circ, "format": 2}
    finish(out, f, ess, cmon, ess - 1)
    out["seconds"] = round(time.time() - t0, 1)
    return out


def main():
    global BUDGET
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=600)
    ap.add_argument("--procs", type=int, default=3)
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()
    BUDGET = args.budget
    full = (1 << (1 << N)) - 1
    mono = [f for f in monotone_functions(N) if f not in (0, full)]
    maps = perm_maps(N)
    reps = sorted({canon(f, maps) for f in mono})
    print("non-constant monotone functions: %d; classes under permutation: %d" % (len(mono), len(reps)), flush=True)
    out_path = os.path.join(HERE, "results_monotone_n5.json")
    results = []
    tasks = [(f, None) for f in reps]
    if args.resume and os.path.exists(out_path):
        old = [r for r in json.load(open(out_path)) if r.get("Cmon") is not None]
        final = [r for r in old if r.get("format") == 2 or r["status"].startswith(("trivial", "GAP"))
                 or r["status"].startswith("no gap (Cmon = trivial")]
        redo = [r for r in old if r not in final]
        results = final
        done = {r["f"] for r in old}
        tasks = [(r["f"], r) for r in redo] + [(f, None) for f in reps if f not in done]
        print("resuming: %d final, %d old-format to upgrade, %d new" %
              (len(final), len(redo), len(tasks) - len(redo)), flush=True)
    with Pool(args.procs) as pool:
        for res in pool.imap_unordered(work, tasks):
            results.append(res)
            print("0x%08x  Cmon=%s  %s  (%ss)" % (res["f"], res.get("Cmon"), res["status"], res.get("seconds")), flush=True)
            json.dump(results, open(out_path, "w"))
    from collections import Counter
    print("Cmon distribution over classes:", sorted(Counter(r.get("Cmon") for r in results).items(), key=str))
    print("status counts:", Counter(r["status"].split(" (")[0].split(":")[0] for r in results))


if __name__ == "__main__":
    main()
