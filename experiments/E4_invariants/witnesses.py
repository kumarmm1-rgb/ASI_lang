"""Numeric check of lemma L-006 (docs/lemmas.md).

For even n, the functions PAR_n (parity), AND_n and IP_n (x1x2 + x3x4 + ...)
attain the maximum possible value of nine invariants while having circuit
complexity n - 1.  This script computes the invariants of the three witnesses
for even n <= NMAX, compares with the theoretical maxima, and simulates the
(n-1)-gate circuits.  For n = 4 it also compares with the true maximum over
all 65536 functions.
"""
import sys
from functools import lru_cache

import numpy as np

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12


def walsh(f, n):
    w = (1 - 2 * f.astype(np.int64))
    h = 1
    while h < len(w):
        w = w.reshape(-1, 2, h)
        w = np.stack([w[:, 0, :] + w[:, 1, :], w[:, 0, :] - w[:, 1, :]], axis=1).reshape(-1)
        h *= 2
    return w


def anf_degree(f, n):
    a = f.astype(np.uint8).copy()
    for j in range(n):
        a = a.reshape(-1, 2, 1 << j)
        a[:, 1, :] ^= a[:, 0, :]
        a = a.reshape(-1)
    idx = np.nonzero(a)[0]
    return max((bin(int(t)).count("1") for t in idx), default=0)


def invariants(f, n):
    rows = np.arange(1 << n)
    sens = np.zeros(1 << n, dtype=np.int64)
    ess = 0
    for j in range(n):
        d = f ^ f[rows ^ (1 << j)]
        sens += d
        ess += int(d.any())
    w = walsh(f, n)
    wt = int(f.sum())
    return {"essential_vars": ess, "max_sensitivity": int(sens.max()),
            "total_influence": sens.sum() / (1 << n), "balance": min(wt, (1 << n) - wt),
            "gf2_degree": anf_degree(f, n),
            "nonlinearity": ((1 << n) - int(np.abs(w).max())) // 2,
            "fourier_sparsity": int((w != 0).sum()),
            "fourier_L1": float(np.abs(w).sum()) / (1 << n)}


def dt_depth(f, n):
    f = tuple(int(v) for v in f)

    @lru_cache(maxsize=None)
    def rec(mask, value):
        vals = {f[t] for t in range(1 << n) if t & mask == value}
        if len(vals) == 1:
            return 0
        return min(1 + max(rec(mask | (1 << j), value), rec(mask | (1 << j), value | (1 << j)))
                   for j in range(n) if not mask & (1 << j))
    return rec(0, 0)


ok = True
for n in range(2, NMAX + 1, 2):
    rows = np.arange(1 << n)
    x = [((rows >> j) & 1).astype(np.uint8) for j in range(n)]
    par = np.zeros(1 << n, dtype=np.uint8)
    conj = np.ones(1 << n, dtype=np.uint8)
    ip = np.zeros(1 << n, dtype=np.uint8)
    gates = {"par": 0, "and": 0, "ip": 0}
    par = x[0].copy(); conj = x[0].copy()
    for j in range(1, n):
        par = par ^ x[j]; gates["par"] += 1
        conj = conj & x[j]; gates["and"] += 1
    ip = x[0] & x[1]; gates["ip"] += 1
    for i in range(1, n // 2):
        ip = ip ^ (x[2 * i] & x[2 * i + 1]); gates["ip"] += 2
    assert all(g == n - 1 for g in gates.values())
    P, A, I = invariants(par, n), invariants(conj, n), invariants(ip, n)
    checks = [
        P["essential_vars"] == n, P["max_sensitivity"] == n, P["total_influence"] == n,
        P["balance"] == 1 << (n - 1), A["gf2_degree"] == n,
        I["nonlinearity"] == (1 << (n - 1)) - (1 << (n // 2 - 1)),
        I["fourier_sparsity"] == 1 << n, abs(I["fourier_L1"] - 2 ** (n / 2)) < 1e-9,
        I["essential_vars"] == n, A["essential_vars"] == n,
    ]
    if n <= 6:
        checks.append(dt_depth(par, n) == n)
    ok &= all(checks)
    print("n=%2d  parity: ess=%d sens=%d infl=%.0f bal=%d | AND: deg=%d | IP: nl=%d spars=%d L1=%.1f | gates=%d  %s"
          % (n, P["essential_vars"], P["max_sensitivity"], P["total_influence"], P["balance"],
             A["gf2_degree"], I["nonlinearity"], I["fourier_sparsity"], I["fourier_L1"], n - 1,
             "ok" if all(checks) else "FAIL"))

# n = 4: compare with the true maxima over all functions
n = 4
maxima = {}
for f_int in range(1 << 16):
    f = np.array([(f_int >> t) & 1 for t in range(16)], dtype=np.uint8)
    inv = invariants(f, n)
    for k, v in inv.items():
        maxima[k] = max(maxima.get(k, v), v)
print("true maxima over all 4-variable functions:", maxima)
expected = {"essential_vars": 4, "max_sensitivity": 4, "total_influence": 4.0, "balance": 8,
            "gf2_degree": 4, "nonlinearity": 6, "fourier_sparsity": 16, "fourier_L1": 4.0}
ok &= all(abs(maxima[k] - expected[k]) < 1e-9 for k in expected)
print("ALL CHECKS PASSED" if ok else "CHECK FAILED")
sys.exit(0 if ok else 1)
