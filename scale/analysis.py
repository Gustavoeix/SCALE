"""Exact rational evidence calculus. All probabilities refer to the same frame."""

from itertools import groupby

from .discrete import Q, nat, require


def prob(x):
    p = Q(x)
    require(0 <= p <= 1)
    return p


def transport(cells, minimum, tick):
    free = total = value = Q(0)
    segments = []
    for mass, chain in cells:
        tick()
        m = prob(mass)
        total += m
        cap, a, b = m, Q(1), Q(0)
        for alpha, beta in chain:
            tick()
            r, s = Q(alpha), Q(beta)
            require(min(r, s) >= 0)
            a, b = r * a, r * b + s
            if a:
                cap = min(cap, m * (1 + b) / a)
        f = min(cap, m * b / a) if a else cap
        free += f
        segments.append((a, cap - f))
    require(total == 1)
    left = max(0, prob(minimum) - free)
    for slope, width in sorted(segments):
        tick()
        used = min(left, width)
        left -= used
        value += used * slope
    require(left == 0)
    return str(value)


def support(prior, controls, candidate, tick):
    p = list(map(prob, prior))
    require(sum(p) == 1 and controls)

    def dot(v):
        tick()
        require(len(v) == len(p))
        return sum(a * prob(b) for a, b in zip(p, v))

    bound = max(map(dot, controls))
    lower = dot(candidate)
    return {
        "menu_upper": str(bound),
        "lower": str(lower),
        "separates_menu": lower > bound,
    }


def schedule(masses, costs, tick):
    weights = list(map(prob, masses))
    prices = list(map(Q, costs))
    require(len(weights) == len(prices) and sum(weights) == 1 and min(prices) > 0)
    tick(len(weights))
    return sorted(range(len(weights)), key=lambda i: -weights[i] / prices[i])


def inspect(n, l, u, budget, setup, reserve, cost, tick):
    tick()
    require(nat(n) > 0 and nat(cost) > 0 and prob(l) <= prob(u))
    available = nat(budget) - nat(setup) - nat(reserve)
    require(available >= 0)
    t = min(2 * n, available // cost)
    half = Q(1, 2)
    d = max(0, prob(l) - half, half - prob(u))
    return {
        "checks": t,
        "guarantee": str(Q(t, 2 * n) + Q(min(t, 2 * n - t), n) * d),
        "first": "left"
        if prob(l) > half
        else "right"
        if prob(u) < half
        else "fair coin",
    }


def swap(labels, slots, bounds, tick):
    require(len(set(labels)) == len(labels) == len(slots) == len(bounds))
    pairs = [(Q(s), Q(l), Q(u)) for s, (l, u) in zip(slots, bounds)]
    require(all(s > 0 and 0 < l <= u for s, l, u in pairs))
    out = labels.copy()
    # Compare only with strictly smaller slots, including ties as one group.
    low = None
    tick(len(labels) * max(1, len(labels).bit_length()))

    def slot(i):
        return pairs[i][0]

    for _, indices in groupby(sorted(range(len(labels)), key=slot), key=slot):
        group = list(indices)
        for i in group:
            if low is not None and pairs[i][1] > pairs[low][2]:
                out[i], out[low] = out[low], out[i]
                return out
        low = min(group + ([] if low is None else [low]), key=lambda j: pairs[j][2])
    raise ValueError("no robust swap")


def veto(labels, dead, tick):
    tick(len(labels))
    require(
        0 < len(dead) < len(labels) == len(set(labels)) and labels[-len(dead) :] == dead
    )
    return dead + labels[: -len(dead)]


def revision(weights, tick):
    p = list(map(prob, weights))
    require(sum(p) == 1 and min(p) > 0)
    table = {(i, i): (Q(0), i) for i in range(len(p))}
    for span in range(1, len(p)):
        for i in range(len(p) - span):
            j = i + span
            tick(span)
            base, k = min((table[i, r][0] + table[r + 1, j][0], r) for r in range(i, j))
            table[i, j] = base + sum(p[i : j + 1]), k

    def tree(i, j):
        if i == j:
            return i
        k = table[i, j][1]
        return [tree(i, k), tree(k + 1, j)]

    return {
        "layout": tree(0, len(p) - 1),
        "expected_depth": str(table[0, len(p) - 1][0]),
    }


def revise_product(leaves, layout, index, replacement, tick):
    """Ordered product of finite endomaps. Each tree node retains its product."""
    require(0 <= nat(index) < len(leaves))
    size = len(replacement)
    require(size > 0)
    seen = []

    def check(f):
        tick(size)
        require(len(f) == size and all(nat(i) < size for i in f))

    def join(f, g):
        tick(size)
        return [g[i] for i in f]

    def visit(node):
        if type(node) is int:
            require(node == len(seen))
            seen.append(node)
            old = leaves[node]
            check(old)
            return old, replacement if node == index else old, node == index
        left, right = node
        a, b, x = visit(left)
        c, d, y = visit(right)
        old = join(a, c)
        return old, join(b, d) if x or y else old, x or y

    check(replacement)
    old, new, _ = visit(layout)
    require(len(seen) == len(leaves))
    return {"previous": old, "product": new}


def fibers(rows, tick):
    """Rows give compressed label, mass of false, mass of true per original state."""
    merged = {}
    before = Q(0)
    total = Q(0)
    for label, a, b in rows:
        tick()
        x, y = prob(a), prob(b)
        total += x + y
        before += max(x, y)
        u, v = merged.get(label, (0, 0))
        merged[label] = u + x, v + y
    require(total == 1)
    after = sum(max(pair) for pair in merged.values())
    return {
        "original": str(before),
        "compressed": str(after),
        "loss": str(before - after),
    }


def uniform_hinge(k, tick):
    tick()
    require(nat(k) > 0)
    return str(Q(1, 8 * k * k))
