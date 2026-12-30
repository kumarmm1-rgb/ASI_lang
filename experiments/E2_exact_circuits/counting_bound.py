"""Numeric evaluation of the counting bound L-002 (docs/lemmas.md).

B(n, s) = 2 * (1 + n + sum_{r=1..s} prod_{i=0..r-1} 5*C(n+i, 2))
is an upper bound on the number of n-variable functions with C(f) <= s.
If B(n, s) < 2^(2^n), some function needs more than s gates.

For n = 4 the bound is compared with the exact cumulative counts from E2.
"""
import json
import os
from math import comb


def bound(n, s):
    total, prod = 1 + n, 1
    for r in range(1, s + 1):
        prod *= 5 * comb(n + r - 1, 2)
        total += prod
    return 2 * total


here = os.path.dirname(os.path.abspath(__file__))
exact = json.load(open(os.path.join(here, "results_n4_ordered.json")))["distribution"]
cum = 0
print("n = 4:  s   exact #{C<=s}   bound B(4,s)")
for s in range(8):
    cum += exact[str(s)]
    print("       %d   %12d   %14d%s" % (s, cum, bound(4, s), "   (>= 2^16: vacuous)" if bound(4, s) >= 65536 else ""))
print()
print(" n   counting bound proves max C(f) >=   2^n/n   known exact max")
known = {3: "4 (E2)", 4: "7 (E2; Knuth)", 5: "12 (Knuth, not reproduced here)"}
for n in range(3, 13):
    s = 0
    while bound(n, s) < 2 ** (2 ** n):
        s += 1
    print("%2d   %33d   %7.1f   %s" % (n, s, 2 ** n / n, known.get(n, "unknown to this project")))
