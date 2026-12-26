"""Finite proof and representation operations. Prices count logical events."""

import re
from collections import defaultdict, deque
from fractions import Fraction
from itertools import combinations, pairwise


def require(ok):
    if not ok:
        raise ValueError("operator premise failed")


def Q(x, *args):
    """Bound input literals before Fraction performs exponent expansion."""
    if type(x) is str:
        require(re.fullmatch(r"-?[0-9]+(?:/[1-9][0-9]*)?", x))
    return Fraction(x, *args)


def nat(x):
    require(type(x) is int and x >= 0)
    return x


def atom(x):
    require(type(x) is str and 0 < len(x) <= 128)
    return x


def horn(facts, rules, tick):
    known = set(map(atom, facts))
    wait, count, trace = defaultdict(list), {}, []
    ready = deque()
    for i, rule in rules.items():
        tick()
        atom(i)
        prem, head, cost = rule
        atom(head)
        nat(cost)
        parents = set(map(atom, prem)) - known
        count[i] = len(parents)
        if not parents:
            ready.append(i)
        for x in sorted(parents):
            wait[x].append(i)
    while ready:
        i = ready.popleft()
        head = rules[i][1]
        if head in known:
            continue
        known.add(head)
        trace.append(i)
        for j in wait[head]:
            tick()
            count[j] -= 1
            if not count[j]:
                ready.append(j)
    return sorted(known), trace


def plans(facts, rules, goals, tick):
    """Minimal event sets for the reachable acyclic backward cone."""
    by_head = defaultdict(list)
    for i, (prem, head, cost) in rules.items():
        tick()
        nat(cost)
        by_head[head].append(i)
    memo = {x: [frozenset()] for x in facts}
    active = set()

    def insert(out, item):
        for old in out:
            tick()
            if old <= item:
                return
        out[:] = [old for old in out if not item < old]
        out.append(item)

    def joint(xs):
        current = [frozenset()]
        for x in xs:
            tick()
            if x not in memo:
                require(x not in active)
                active.add(x)
                options = []
                for i in by_head[x]:
                    for s in joint(rules[i][0]):
                        insert(options, s | {i})
                memo[x] = options
                active.remove(x)
            pool = []
            for a in current:
                for b in memo[x]:
                    tick()
                    insert(pool, a | b)
            current = pool
        return current

    return sorted((sum(rules[i][2] for i in s), sorted(s)) for s in joint(goals))


def signed(vertices, edges, tick):
    adj = {v: [] for v in vertices}
    require(len(adj) == len(vertices) > 0)
    for a, b, s in edges:
        tick()
        require(type(s) is int and abs(s) == 1)
        adj[a].append((b, s))
        adj[b].append((a, s))
    signs, parent, roots = {}, {}, []
    for root in vertices:
        if root in signs:
            continue
        roots.append(root)
        signs[root] = 1
        stack = [root]
        while stack:
            a = stack.pop()
            for b, s in adj[a]:
                tick()
                if b not in signs:
                    signs[b] = signs[a] * s
                    parent[b] = a
                    stack.append(b)
                elif signs[b] != signs[a] * s:

                    def path(x):
                        out = [x]
                        while x in parent:
                            x = parent[x]
                            out.append(x)
                        return out

                    left, right = path(a), path(b)
                    while len(left) > 1 and len(right) > 1 and left[-2] == right[-2]:
                        left.pop()
                        right.pop()
                    return {
                        "conflict": left + right[-2::-1] + [a]
                        if len(right) > 1
                        else left + [a],
                        "edge": [a, b, s],
                        "forest": parent,
                        "signs": signs,
                    }
    return {"signs": signs, "roots": roots}


def potential(vertices, edges, paths, tick):
    """A path is a nonempty list of arc indices. Its endpoints must be tight."""
    phi = dict.fromkeys(vertices, 0)
    require(len(phi) == len(vertices) > 0)
    arcs = list(edges)
    for a, b, w in arcs:
        require(a in phi and b in phi and type(w) is int)
    for path in paths:
        require(path)
        start = end = edges[nat(path[0])][0]
        total = 0
        for i in path:
            tick()
            a, b, w = edges[nat(i)]
            require(a == end)
            end, total = b, total + w
        arcs.append((end, start, -total))
    for _ in vertices:
        changed = False
        for a, b, w in arcs:
            tick()
            if phi[b] > phi[a] + w:
                phi[b] = phi[a] + w
                changed = True
        if not changed:
            return phi
    raise ValueError("no common potential")


def exclusion(order, image, color, size, tick):
    require(nat(order) > 1 and nat(size) == len(set(image)) == len(image) >= 2)
    require(all(nat(v) < order for v in image))
    mask = {}
    for a, b in combinations(image, 2):
        tick()
        mask[str(min(abs(a - b), order - abs(a - b)))] = atom(color)
    return mask


def quotient(labels, transitions, tick):
    require(labels.keys() == transitions.keys())
    classes = dict.fromkeys(labels, 0)
    while True:
        ids, nxt = {}, {}
        for x in labels:
            tick()
            sig = (
                labels[x],
                tuple(
                    (a, nat(c), classes[y])
                    for a, (c, y) in sorted(transitions[x].items())
                ),
            )
            nxt[x] = ids.setdefault(sig, len(ids))
        if nxt == classes:
            return nxt
        classes = nxt


def envelope(samples, tick):
    """Triples of site, minimum and supporting slope, with rational scalars."""
    points = [tuple(map(Q, row)) for row in samples]
    require(points[0][0] == 0 and points[-1][0] == 1)
    out = []
    for (x, y, s), (z, w, t) in pairwise(points):
        tick()
        require(x < z)
        m = (w - y) / (z - x)
        require(t <= m <= s)
        height = (z - x) * (s - m) * (m - t) / (s - t) if s != t else Q(0)
        out.append([str(height), str(height * (z - x) / 2)])
    return out
