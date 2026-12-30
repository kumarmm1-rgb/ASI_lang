"""RQ-14: locate alpha_c(n) where P(sat) = 1/2 by linear interpolation, with a
binomial error estimate, and the growth of median conflicts at the threshold.
Reads results.json.  Finite n; no extrapolation is claimed."""
import json
import math

rows = json.load(open("results.json"))["rows"]
by_n = {}
for r in rows:
    by_n.setdefault(r["n"], []).append(r)
print("%4s %10s %22s %16s" % ("n", "alpha_1/2", "~95% range (2 s.e.)", "med confl @4.27"))
prev = None
for n in sorted(by_n):
    pts = sorted(by_n[n], key=lambda r: r["alpha"])
    def cross(level):
        for a, b in zip(pts, pts[1:]):
            if a["p_sat"] >= level > b["p_sat"]:
                return a["alpha"] + (a["p_sat"] - level) * (b["alpha"] - a["alpha"]) / (a["p_sat"] - b["p_sat"])
        return None
    se = math.sqrt(0.25 / pts[0]["trials"])
    mid, lo, hi = cross(0.5), cross(0.5 + 2 * se), cross(0.5 - 2 * se)
    at = [r for r in pts if abs(r["alpha"] - 4.27) < 1e-9][0]["median_conflicts"]
    ratio = "" if prev is None else "  x%.1f vs n-50" % (at / prev)
    prev = at
    print("%4d %10s %22s %16.0f%s" % (n, "%.3f" % mid if mid else "-",
          "[%s, %s]" % ("%.2f" % lo if lo else "?", "%.2f" % hi if hi else "?"), at, ratio))
