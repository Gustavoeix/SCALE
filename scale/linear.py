"""Rational linear operations. Row reduction carries labels through pivots."""

from .discrete import Q, require


def dot(x, y):
    return sum((a * b for a, b in zip(x, y, strict=True)), Q(0))


def matrix(rows):
    return [list(map(Q, row)) for row in rows]


def reduce_row(basis, row, value, tick):
    row = list(map(Q, row))
    for i, (v, b) in sorted(basis.items()):
        tick()
        c = row[i]
        value -= c * b
        row = [a - c * x for a, x in zip(row, v, strict=True)]
    return row, value


def insert(basis, row, value, tick):
    tick()
    r, y = reduce_row(basis, row, Q(value), tick)
    for i, c in enumerate(r):
        if c:
            basis[i] = ([x / c for x in r], y / c)
            return True
    require(y == 0)
    return False


def identify(known, exposed, tick):
    """One causal step. Supply the returned query's label only on the next call."""
    basis, forced = {}, {}
    dims = {len(r) for r, _ in known} | {len(r) for r in exposed}
    require(len(dims) == 1)
    for r, v in known:
        insert(basis, r, v, tick)
    for j, r in enumerate(exposed):
        tick()
        residual, neg = reduce_row(basis, r, Q(0), tick)
        if any(residual):
            return {"forced": forced, "query": j}
        forced[str(j)] = str(-neg)
    return {"forced": forced, "query": None}


def recover(candidate, measurements, target, nuisance, tick):
    g, y = list(map(Q, candidate)), list(map(Q, target))
    L, N = matrix(measurements), matrix(nuisance)
    require(len(L) == len(N) == len(y) > 0)
    basis = {}
    for r, t in zip(L, y):
        require(insert(basis, [dot(r, n) for n in N], t - dot(r, g), tick))
    coeff = [Q(0)] * len(N)
    for i, (r, v) in sorted(basis.items(), reverse=True):
        coeff[i] = v - dot(r, coeff)
    out = [x + dot(col, coeff) for x, col in zip(g, zip(*N, strict=True), strict=True)]
    require([dot(r, out) for r in L] == y)
    return list(map(str, out))


def induction(goals, constants, unary, binary, tick):
    """Each binary tensor is indexed by output, left input, right input."""
    d = len(goals[0])
    require(d and all(len(r) == d for r in goals + constants))
    U = [matrix(m) for m in unary]
    B = [[matrix(m) for m in t] for t in binary]
    require(all(len(t) == d for t in B))
    require(
        all(
            len(m) == d and all(len(r) == d for r in m)
            for m in U + [m for t in B for m in t]
        )
    )
    eye = [[Q(int(i == j)) for j in range(d)] for i in range(d)]

    def prod(t, x, y):
        tick()
        return [dot(x, [dot(r, y) for r in m]) for m in t]

    def close(initial, images):
        basis, span = {}, []

        def add(v):
            if insert(basis, v, 0, tick):
                span.append(v)

        for v in matrix(initial):
            add(v)
        for v in span:
            for w in images(v, span):
                add(w)
        return basis, span

    def forward(v, span):
        for m in U:
            yield [dot(r, v) for r in m]
        for t in B:
            for w in span[:]:
                yield prod(t, v, w)
                yield prod(t, w, v)

    _, siblings = close(constants, forward)

    def backward(v, _):
        for m in U:
            yield [dot(v, c) for c in zip(*m)]
        for t in B:
            for w in siblings:
                yield [dot(v, prod(t, x, w)) for x in eye]
                yield [dot(v, prod(t, w, x)) for x in eye]

    basis, rows = close(goals, backward)
    kernel = []
    for j in range(d):
        if j not in basis:
            v = eye[j].copy()
            for i, (r, _) in sorted(basis.items(), reverse=True):
                v[i] = -dot(r, v)
            kernel.append(v)
    require(all(dot(r, v) == 0 for r in rows for v in siblings))
    for t in B:
        for v in kernel:
            for w in kernel:
                z = prod(t, v, w)
                require(all(dot(r, z) == 0 for r in rows))
    return {
        "rows": [list(map(str, r)) for r in rows],
        "kernel": [list(map(str, v)) for v in kernel],
    }
