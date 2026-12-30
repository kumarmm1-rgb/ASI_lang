"""Check of X-005 / CL-002: f = prod_{i<n/2} (x_{2i} XOR x_{2i+1}).

Claim: under every input negation the ANF has 2^a * 3^b monomials (a + b = n/2),
so with output negation sigma(f) >= 2^(n/2) - 1, while C(f) = n - 1.
Brute force over all 2^n shifts for even n <= 12.
"""
import numpy as np


def anf_sparsity(tt, n):
    a = tt.copy()
    for j in range(n):
        a = a.reshape(-1, 2, 1 << j)
        a[:, 1, :] ^= a[:, 0, :]
        a = a.reshape(-1)
    return int(a.sum())


ok = True
for n in range(2, 13, 2):
    rows = np.arange(1 << n)
    f = np.ones(1 << n, dtype=np.uint8)
    for i in range(n // 2):
        f &= (((rows >> (2 * i)) ^ (rows >> (2 * i + 1))) & 1).astype(np.uint8)
    best = None
    for a in range(1 << n):
        g = f[rows ^ a]
        sp = anf_sparsity(g, n)
        b = sum(1 for i in range(n // 2) if ((a >> (2 * i)) ^ (a >> (2 * i + 1))) & 1)
        if sp != 2 ** (n // 2 - b) * 3 ** b:
            ok = False
        m = min(sp, sp - 1 if g[0] else sp + 1)
        best = m if best is None else min(best, m)
    if best < 2 ** (n // 2) - 1:
        ok = False
    print("n=%2d  sigma=%5d  2^(n/2)-1=%5d  gates n-1=%d" % (n, best, 2 ** (n // 2) - 1, n - 1))
print("ALL CHECKS PASSED" if ok else "CHECK FAILED")
