"""RQ-05: maximum of sigma (negation-minimised ANF sparsity) for n <= 4, and the
exact circuit complexity of the maximisers at n = 4 (from E2)."""
import itertools
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from boolfn import npn_classes  # noqa: E402


def anf_sparsity_all(n):
    rows = 1 << n
    f = np.arange(1 << rows, dtype=np.int64)
    a = ((f[:, None] >> np.arange(rows)) & 1).astype(np.uint8)
    for j in range(n):
        bit = 1 << j
        hi = [t for t in range(rows) if t & bit]
        a[:, hi] ^= a[:, [t ^ bit for t in hi]]
    return a.sum(axis=1), a[:, 0]


for n in (2, 3, 4):
    rows = 1 << n
    sp, const = anf_sparsity_all(n)
    shifted = np.arange(rows)
    sigma = np.full(1 << rows, 10 ** 9)
    f = np.arange(1 << rows, dtype=np.int64)
    tm = ((f[:, None] >> np.arange(rows)) & 1)
    for a in range(rows):
        g = (tm[:, shifted ^ a] << np.arange(rows)).sum(axis=1)
        s = sp[g]
        s = np.minimum(s, np.where(const[g] == 1, s - 1, s + 1))
        sigma = np.minimum(sigma, s)
    m = int(sigma.max())
    print("n=%d: max sigma = %d (2^n = %d, (2^(n+1)-8)/3 = %.2f), attained by %d functions"
          % (n, m, rows, (2 ** (n + 1) - 8) / 3, int((sigma == m).sum())))
    if n == 4:
        here = os.path.dirname(os.path.abspath(__file__))
        data = json.load(open(os.path.join(here, "..", "E2_exact_circuits", "results_n4_ordered.json")))
        rep_of, classes = npn_classes(4)
        c_of = {c["rep"]: c["C"] for c in data["classes"]}
        for level in range(m, m - 3, -1):
            fs = np.nonzero(sigma == level)[0]
            cs = sorted({c_of[rep_of[int(x)]] for x in fs})
            reps = sorted({rep_of[int(x)] for x in fs})
            print("   sigma = %d: %5d functions, %2d NPN classes, circuit complexities %s"
                  % (level, len(fs), len(reps), cs))
