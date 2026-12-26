"""Construct separating operators. Oracle promises and checked arrays are distinct."""

from itertools import combinations, islice
from math import comb, prod

from .discrete import nat, require


def _join(blocks, a, b):
    blocks.remove(a)
    blocks.remove(b)
    blocks.append(a | b)


def discover(n, value, tick, previous=()):
    """Exact normalized submodular oracle only. Replay every old merge on fresh data.

    Return masks, ordered strict conditional merges and fresh probe count.
    The caller supplies and charges the promised oracle. No payload callbacks.
    """
    require(0 < nat(n) <= 64)
    blocks = [1 << i for i in range(n)]
    universe = (1 << n) - 1
    cache = {0: 0}
    links = []

    def f(s):
        if s not in cache:
            tick()
            cache[s] = value(s)
        return cache[s]

    def slack(a, b, z):
        return f(a | z) + f(b | z) - f(z) - f(a | b | z)

    for a, b, z in previous:
        require(
            nat(a) in blocks
            and nat(b) in blocks
            and a != b
            and nat(z) <= universe
            and not (z & (a | b))
            and slack(a, b, z) > 0
        )
        _join(blocks, a, b)
        links.append((a, b, z))
    while len(blocks) > 1:
        b = len(blocks)
        q = 2
        while comb(q, q // 2) < b:
            q += 1
        tick(b * q)
        rows = [0] * q
        for mask, code in zip(blocks, islice(combinations(range(q), q // 2), b)):
            for j in code:
                rows[j] |= mask
        if sum(map(f, rows)) == (q // 2) * f(universe):
            break
        x = next((s for s in rows if slack(s, universe ^ s, 0) > 0), None)
        require(x is not None)
        y, z = universe ^ x, 0
        for _ in range(2):
            side = [s for s in blocks if s & x]
            while len(side) > 1:
                h = len(side) // 2
                left = sum(side[:h])
                if slack(left, y, z) > 0:
                    x, side = left, side[:h]
                else:
                    z |= left
                    x, side = x ^ left, side[h:]
            x, y = y, x
        require(slack(x, y, z) > 0)
        _join(blocks, x, y)
        links.append((x, y, z))
    return tuple(sorted(blocks)), tuple(links), len(cache) - 1


def separate(n, terms, tick, *, parent=None):
    """Validate local squares and synthesize a spanning forest of strict links."""
    require(0 < nat(n) <= 32 and type(terms) is list and len(terms) <= 128)
    blocks = [1 << i for i in range(n)]
    links = []
    start = 0
    if parent is not None:
        # Internal capability, supplied exclusively by apply from its trusted library.
        old, op = parent
        start = len(old["terms"])
        require(n == old["n"] and terms[:start] == old["terms"])
        blocks = op["blocks"].copy()
        links = op["links"].copy()
    total = n
    for t, row in enumerate(terms):
        require(type(row) is list and len(row) == 2)
        ids, values = row
        require(
            type(ids) is list
            and 1 <= len(ids) <= 8
            and all(nat(i) < n for i in ids)
            and len(set(ids)) == len(ids)
        )
        require(
            type(values) is list and len(values) == 1 << len(ids) and values[0] == 0
        )
        tick(len(values))
        total += max(map(nat, values))
        require(total <= 255)
        if t < start:
            continue
        for i, j in combinations(range(len(ids)), 2):
            a, b = 1 << i, 1 << j
            left = next(c for c in blocks if c & (1 << ids[i]))
            right = next(c for c in blocks if c & (1 << ids[j]))
            rest = (len(values) - 1) ^ (a | b)
            z = rest
            tick(1 << (len(ids) - 2))
            while True:
                slack = values[z | a] + values[z | b] - values[z] - values[z | a | b]
                require(slack >= 0)
                if slack and left != right:
                    links.append([t, i, j, z])
                    _join(blocks, left, right)
                    left = right
                if not z:
                    break
                z = (z - 1) & rest
    return {"blocks": sorted(blocks), "links": links}


def product(n, terms, tick, *, parent=None):
    op = separate(n, terms, tick, parent=parent)
    parts = []
    for block in op["blocks"]:
        tick(1 + len(terms))
        local = [
            (ids, values) for ids, values in terms if any(block & (1 << i) for i in ids)
        ]
        count = (1 << block.bit_count()) - 1
        require(count <= 65535)
        tick(count * (1 + sum(len(ids) for ids, _ in local)))
        s = block
        subtotal = 1
        while s:
            exponent = sum(
                table[sum(((s >> i) & 1) << j for j, i in enumerate(ids))]
                for ids, table in local
            )
            subtotal += 1 << exponent
            s = (s - 1) & block
        parts.append(subtotal)
    return dict(**op, factors=parts, total=prod(parts))
