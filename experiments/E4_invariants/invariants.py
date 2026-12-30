"""E4: which cheap invariants of a truth table predict exact circuit complexity?

Ground truth: C(f) for all 65536 functions of 4 variables, from E2.

Every invariant below is computable in time polynomial in the truth-table
length N = 2^n and is invariant under NPN equivalence (permuting inputs,
negating inputs, negating the output), as C(f) itself is.

For a property P = {f : mu(f) >= theta} we report
    usefulness  = min { C(f) : f in P }      (what P certifies)
    density     = |P| / 2^(2^n)              ("largeness")
This is the n = 4 shadow of a Razborov-Rudich natural property.  n = 4 says
nothing about asymptotics; the experiment is a microscope, not a proof.

Usage: python3 invariants.py ../E2_exact_circuits/results_n4_ordered.json
"""
import itertools
import json
import os
import sys
from collections import defaultdict
from functools import lru_cache

import numpy as np
from scipy.stats import spearmanr

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from boolfn import npn_classes  # noqa: E402

N = 4
ROWS = 1 << N
NF = 1 << ROWS


def truth_matrix():
    f = np.arange(NF, dtype=np.int64)
    return ((f[:, None] >> np.arange(ROWS)) & 1).astype(np.int64)  # shape (NF, 16)


def walsh(tm):
    """Walsh-Hadamard spectrum of (-1)^f, integer valued, shape (NF, 16)."""
    w = 1 - 2 * tm
    h = 1
    while h < ROWS:
        w = w.reshape(NF, -1, 2, h)
        a, b = w[:, :, 0, :], w[:, :, 1, :]
        w = np.stack([a + b, a - b], axis=2).reshape(NF, ROWS)
        h *= 2
    return w


def anf(tm):
    """Algebraic normal form coefficients over GF(2) (Moebius transform)."""
    a = tm.copy()
    for j in range(N):
        bit = 1 << j
        hi = [t for t in range(ROWS) if t & bit]
        lo = [t ^ bit for t in hi]
        a[:, hi] ^= a[:, lo]
    return a


def sensitivities(tm):
    """Per-row sensitivity: number of single-bit flips that change f."""
    s = np.zeros_like(tm)
    for j in range(N):
        flipped = tm[:, [t ^ (1 << j) for t in range(ROWS)]]
        s += tm ^ flipped
    return s


@lru_cache(maxsize=None)
def dt_depth(tt, free):
    """Deterministic decision-tree depth of the subfunction on rows `free`.

    `tt` is the 16-bit truth table; `free` is a tuple (mask, value) giving the
    subcube {t : t & mask == value}.
    """
    mask, value = free
    rows = [t for t in range(ROWS) if t & mask == value]
    vals = {(tt >> t) & 1 for t in rows}
    if len(vals) == 1:
        return 0
    best = N
    for j in range(N):
        bit = 1 << j
        if mask & bit:
            continue
        d = 1 + max(dt_depth(tt, (mask | bit, value)), dt_depth(tt, (mask | bit, value | bit)))
        best = min(best, d)
    return best


def main():
    data = json.load(open(sys.argv[1]))
    assert data["n"] == N
    rep_of, classes = npn_classes(N)
    c_of_rep = {c["rep"]: c["C"] for c in data["classes"]}
    C = np.array([c_of_rep[rep_of[f]] for f in range(NF)])

    tm = truth_matrix()
    w = walsh(tm)
    a = anf(tm)
    sens = sensitivities(tm)
    popc = np.array([bin(t).count("1") for t in range(ROWS)])

    inv = {}
    inv["essential_vars"] = np.zeros(NF, dtype=np.int64)
    for j in range(N):
        flipped = tm[:, [t ^ (1 << j) for t in range(ROWS)]]
        inv["essential_vars"] += (tm != flipped).any(axis=1)
    inv["gf2_degree"] = np.where(a.any(axis=1), (a * popc[None, :]).max(axis=1), 0)
    inv["nonlinearity"] = (ROWS - np.abs(w).max(axis=1)) // 2
    inv["fourier_sparsity"] = (w != 0).sum(axis=1)
    inv["fourier_L1_x16"] = np.abs(w).sum(axis=1)          # 16 * spectral norm
    inv["max_sensitivity"] = sens.max(axis=1)
    inv["total_influence_x16"] = sens.sum(axis=1)          # 16 * average sensitivity
    weight = tm.sum(axis=1)
    inv["balance"] = np.minimum(weight, ROWS - weight)
    inv["dt_depth"] = np.array([dt_depth(f, (0, 0)) for f in range(NF)])
    # ANF sparsity is not invariant under input negation: take the class minimum.
    sp = a.sum(axis=1)
    sp_min = np.zeros(NF, dtype=np.int64)
    for rep, members in classes.items():
        m = min(sp[g] for g in members)
        for g in members:
            sp_min[g] = m
    inv["anf_sparsity_npn_min"] = sp_min

    # sanity: every invariant must be constant on NPN classes
    for name, v in inv.items():
        for rep, members in classes.items():
            assert len({int(v[g]) for g in members}) == 1, name

    out = {"mean_C": float(C.mean()), "invariants": {}}
    print("mean C(f) over all functions: %.4f   max: %d" % (C.mean(), C.max()))
    trivial = np.maximum(inv["essential_vars"] - 1, 0)
    print("trivial bound C >= essential_vars - 1: mean %.4f, tight for %.2f%% of functions"
          % (trivial.mean(), 100 * (trivial == C).mean()))
    print()
    print("%-24s %9s %10s %10s   best threshold property certifying C >= s (density)"
          % ("invariant", "spearman", "mean LB", "tight %"))
    for name, v in inv.items():
        rho = spearmanr(v, C).statistic
        fibre_min = defaultdict(lambda: 99)
        for val, c in zip(v.tolist(), C.tolist()):
            if c < fibre_min[val]:
                fibre_min[val] = c
        lb = np.array([fibre_min[val] for val in v.tolist()])
        cert = {}
        for s in (4, 5, 6, 7):
            best = 0.0
            for theta in sorted(set(v.tolist())):
                for mask in (v >= theta, v <= theta):
                    if mask.any() and C[mask].min() >= s:
                        best = max(best, float(mask.mean()))
            cert[s] = best
        out["invariants"][name] = {"spearman": float(rho), "mean_fibre_lb": float(lb.mean()),
                                   "tight_fraction": float((lb == C).mean()), "certify": cert}
        print("%-24s %9.3f %10.4f %9.2f%%   " % (name, rho, lb.mean(), 100 * (lb == C).mean())
              + "  ".join("s=%d: %.4f" % (s, cert[s]) for s in (4, 5, 6, 7)))

    # all invariants jointly: the finest partition these invariants can see
    keys = list(zip(*[inv[k].tolist() for k in inv]))
    fibre = defaultdict(list)
    for f, key in enumerate(keys):
        fibre[key].append(f)
    lb = np.zeros(NF, dtype=np.int64)
    for key, members in fibre.items():
        m = min(C[g] for g in members)
        for g in members:
            lb[g] = m
    print()
    print("joint vector of all %d invariants: %d distinct values (vs 222 NPN classes)"
          % (len(inv), len(fibre)))
    print("  sound lower bound from the joint vector: mean %.4f, tight for %.2f%% of functions"
          % (lb.mean(), 100 * (lb == C).mean()))
    true_density = {s: float((C >= s).mean()) for s in (4, 5, 6, 7)}
    joint_density = {s: float((lb >= s).mean()) for s in (4, 5, 6, 7)}
    print("  density of {C >= s} (truth)        : " + "  ".join("s=%d: %.4f" % kv for kv in true_density.items()))
    print("  density certified by joint vector  : " + "  ".join("s=%d: %.4f" % kv for kv in joint_density.items()))
    out["joint"] = {"fibres": len(fibre), "mean_lb": float(lb.mean()),
                    "tight_fraction": float((lb == C).mean()),
                    "true_density": true_density, "certified_density": joint_density}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"), "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
