"""Truth-table utilities for Boolean functions on n variables.

A function f:{0,1}^n -> {0,1} is stored as an integer whose bit t is f(t),
where row t encodes the input (x_0,...,x_{n-1}) with x_j = (t >> j) & 1.
"""
import itertools


def var_tt(n, j):
    """Truth table of the projection x_j."""
    tt = 0
    for t in range(1 << n):
        if (t >> j) & 1:
            tt |= 1 << t
    return tt


def npn_transforms(n):
    """Row-index maps for all (permutation, input-negation) pairs.

    Each map `idx` defines g(t) = f(idx[t]).
    """
    maps = []
    for perm in itertools.permutations(range(n)):
        for mask in range(1 << n):
            idx = []
            for t in range(1 << n):
                u = t ^ mask
                v = 0
                for j in range(n):
                    if (u >> j) & 1:
                        v |= 1 << perm[j]
                idx.append(v)
            maps.append(idx)
    return maps


def apply_map(tt, idx):
    g = 0
    for t, s in enumerate(idx):
        if (tt >> s) & 1:
            g |= 1 << t
    return g


def npn_classes(n):
    """Partition all 2^(2^n) functions into NPN classes.

    Returns (rep_of, classes): rep_of[f] is the class representative and
    classes maps representative -> sorted list of members.  The representative
    is the smallest member that is *normal* (f(0,...,0) = 0); one always exists
    because the class is closed under output complement.
    """
    rows = 1 << n
    full = (1 << rows) - 1
    maps = npn_transforms(n)
    rep_of = {}
    classes = {}
    for f in range(1 << rows):
        if f in rep_of:
            continue
        orbit = set()
        for idx in maps:
            g = apply_map(f, idx)
            orbit.add(g)
            orbit.add(g ^ full)
        rep = min(g for g in orbit if not (g & 1))
        for g in orbit:
            rep_of[g] = rep
        classes[rep] = sorted(orbit)
    return rep_of, classes
