"""SAT encoding of "f has a Boolean circuit with exactly r gates".

Model
-----
Circuits ("Boolean chains", Knuth TAOCP 4A sec. 7.1.2) over the full binary
basis B2: inputs x_0..x_{n-1}; gate i (n <= i < n+r) applies an arbitrary
2-input Boolean operation to two earlier nodes j < k < i; the last gate is the
output.  Size = number of gates.

Normality (sound, see docs/lemmas.md, L-003): if f(0,...,0) = 0 then some
minimum-size circuit for f uses only operations op with op(0,0) = 0.  Hence on
row t = 0 every node evaluates to 0 and that row is omitted.

Variables
---------
sel[i][(j,k)]  gate i reads nodes j < k
o[i][ab]       op_i(a,b) for (a,b) in {01, 10, 11}   (op_i(0,0) = 0)
x[i][t]        value of gate i on input row t, t = 1..2^n-1

Symmetry breaking (each is satisfied by SOME minimum-size circuit, so the
instance at r = C(f) stays satisfiable; proofs in docs/lemmas.md, L-004):
  nondegenerate   every op depends on both arguments
  used            every non-output gate feeds a later gate
  ordered         (optional) if gate i+1 does not read gate i, then
                  (k_i, j_i) <= (k_{i+1}, j_{i+1}) lexicographically

With `plain=True` none of these is added and all 8 normal ops are allowed; then
"exactly r gates" is equivalent to "at most r gates" (pad with dummy gates),
so a single UNSAT answer at r certifies C(f) > r using only L-003 (the
hard-wired op(0,0) = 0) and the remark that a gate reading one node twice can
be rewired (docs/lemmas.md, L-004 Corollary).
"""
import itertools


class Encoding:
    def __init__(self, n, r, f, plain=False, ordered=True, basis=None, formula=False):
        """basis: None for all of B2; otherwise a list of allowed op triples
        (op(0,1), op(1,0), op(1,1)), each with op(0,0) = 0, e.g. monotone
        [(0,0,1), (1,1,1)] = {AND, OR}.
        formula: every gate is read by at most one later gate (fan-out 1), so
        the chain is a formula; its size r is the number of binary gates,
        i.e. leaf count minus 1.  (Inputs may still be read many times.)"""
        assert f & 1 == 0, "f must be normal: f(0,...,0) = 0"
        self.n, self.r, self.f = n, r, f
        self.rows = range(1, 1 << n)
        self.clauses = []
        self.nvars = 0
        self.sel = {}
        self.o = {}
        self.x = {}
        gates = range(n, n + r)
        for i in gates:
            for j, k in itertools.combinations(range(i), 2):
                self.sel[i, j, k] = self._new()
            for ab in (1, 2, 3):  # ab = 2*a + b
                self.o[i, ab] = self._new()
            for t in self.rows:
                self.x[i, t] = self._new()
        add = self.clauses.append

        for i in gates:
            pairs = [self.sel[i, j, k] for j, k in itertools.combinations(range(i), 2)]
            add(pairs)
            for p, q in itertools.combinations(pairs, 2):
                add([-p, -q])
            for j, k in itertools.combinations(range(i), 2):
                s = self.sel[i, j, k]
                for t in self.rows:
                    for a in (0, 1):
                        la = self._lit_ne(j, t, a)   # literal true iff node j != a on row t
                        if la is True:
                            continue
                        for b in (0, 1):
                            lb = self._lit_ne(k, t, b)
                            if lb is True:
                                continue
                            base = [-s] + [l for l in (la, lb) if l is not False]
                            xi = self.x[i, t]
                            ab = 2 * a + b
                            if ab == 0:
                                add(base + [-xi])
                            else:
                                oi = self.o[i, ab]
                                add(base + [-xi, oi])
                                add(base + [xi, -oi])
        out = n + r - 1
        for t in self.rows:
            add([self.x[out, t] if (f >> t) & 1 else -self.x[out, t]])

        if formula:
            for i in gates:
                readers = []
                for i2 in range(i + 1, n + r):
                    for j, k in itertools.combinations(range(i2), 2):
                        if i in (j, k):
                            readers.append(self.sel[i2, j, k])
                for p, q in itertools.combinations(readers, 2):
                    add([-p, -q])

        if basis is not None:
            allowed = set(tuple(b) for b in basis)
            # Gates read (node_j, node_k) with j < k, so a basis must be closed
            # under swapping arguments, i.e. (o01, o10, o11) -> (o10, o01, o11);
            # otherwise e.g. {a AND NOT b} could not express x1 AND NOT x0.
            for o01, o10, o11 in allowed:
                assert (o10, o01, o11) in allowed, "basis must be closed under argument swap"
            for i in gates:
                for op in itertools.product((0, 1), repeat=3):
                    if op not in allowed:  # forbid this op pattern
                        add([-self.o[i, ab] if bit else self.o[i, ab]
                             for ab, bit in zip((1, 2, 3), op)])

        if not plain:
            for i in gates:
                o01, o10, o11 = self.o[i, 1], self.o[i, 2], self.o[i, 3]
                add([o01, o10, o11])        # not the constant 0
                add([o01, -o10, -o11])      # not the projection a
                add([-o01, o10, -o11])      # not the projection b
            for i in gates:
                if i == out:
                    continue
                users = []
                for i2 in range(i + 1, n + r):
                    for j, k in itertools.combinations(range(i2), 2):
                        if i in (j, k):
                            users.append(self.sel[i2, j, k])
                add(users)
            if ordered:
                for i in range(n, n + r - 1):
                    for j, k in itertools.combinations(range(i), 2):
                        for j2, k2 in itertools.combinations(range(i), 2):
                            # gate i+1 reads (j2,k2), both < i, so it does not read gate i
                            if (k2, j2) < (k, j):
                                add([-self.sel[i, j, k], -self.sel[i + 1, j2, k2]])

    def _new(self):
        self.nvars += 1
        return self.nvars

    def _lit_ne(self, node, t, val):
        """Literal asserting node(t) != val; True/False if node is an input."""
        if node < self.n:
            actual = (t >> node) & 1
            return actual != val
        v = self.x[node, t]
        return -v if val == 1 else v

    def dimacs(self):
        lines = ["p cnf %d %d" % (self.nvars, len(self.clauses))]
        lines += [" ".join(map(str, c)) + " 0" for c in self.clauses]
        return "\n".join(lines) + "\n"

    def decode(self, model):
        """Extract the circuit [(j, k, op_bits)] from a satisfying model."""
        true = set(l for l in model if l > 0)
        gates = []
        for i in range(self.n, self.n + self.r):
            (j, k), = [(j, k) for j, k in itertools.combinations(range(i), 2)
                       if self.sel[i, j, k] in true]
            op = tuple(int(self.o[i, ab] in true) for ab in (1, 2, 3))
            gates.append((j, k, op))
        return gates


def simulate(n, gates):
    """Truth table computed by the last gate; independent of the encoding."""
    vals = []
    for j in range(n):
        tt = 0
        for t in range(1 << n):
            if (t >> j) & 1:
                tt |= 1 << t
        vals.append(tt)
    for j, k, (o01, o10, o11) in gates:
        tt = 0
        for t in range(1 << n):
            a = (vals[j] >> t) & 1
            b = (vals[k] >> t) & 1
            v = (0, o01, o10, o11)[2 * a + b]
            tt |= v << t
        vals.append(tt)
    return vals[-1]
