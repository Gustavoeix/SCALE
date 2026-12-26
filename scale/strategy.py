"""P2 under a primitive round bound. Costs belong to original events."""

from collections import defaultdict, deque
from graphlib import TopologicalSorter

from .discrete import atom, nat, require


def cone(facts, rules, goals, tick):
    """Backward projection. Keep all producers, including alternatives."""
    by_head = defaultdict(list)
    for key, (prem, head, cost) in rules.items():
        tick(1 + len(prem))
        nat(cost)
        by_head[head].append(key)
    todo = list(goals)
    seen = set(facts)
    projected = {}
    while todo:
        v = todo.pop()
        if v in seen:
            continue
        seen.add(v)
        for key in by_head[v]:
            projected[key] = rules[key]
            todo.extend(rules[key][0])
    return projected


def _prefix(by_head, goals, rules, tick):
    # Proposition 26. Detect the family without enumerating orders or proofs.
    m = len(goals)
    if not m or len(by_head) != 2 * m or len(rules) != 3 * m:
        return
    buckets = {}
    for g in sorted(goals):
        if len(by_head[g]) != 2:
            return
        a, b = by_head[g]
        if rules[a][0]:
            a, b = b, a
        support, _, w = rules[b]
        tick(1 + len(support))
        if (
            rules[a][0]
            or not support
            or support & goals
            or w
            or len(support) in buckets
        ):
            return
        buckets[len(support)] = (support, a, b)
    previous = set()
    producers, direct, free = [], [], []
    for size in range(1, m + 1):
        if size not in buckets:
            return
        group, a, b = buckets[size]
        tick(1 + size)
        added = group - previous
        if len(added) != 1:
            return
        choices = by_head[added.pop()]
        if len(choices) != 1 or rules[choices[0]][0]:
            return
        producers.append(choices[0])
        direct.append(a)
        free.append(b)
        previous = group
    cost = sum(rules[k][2] for k in direct)
    best = cost, 0
    for j, (x, g) in enumerate(zip(producers, direct), 1):
        cost += rules[x][2] - rules[g][2]
        best = min(best, (cost, j))
    price, j = best
    return price, producers[:j] + free[:j] + direct[j:]


def _closure(by_head, goals, rules, tick):
    """Two-level shared purchases, with arbitrary overlap. Exact integral cut."""
    if not goals:
        return
    menu = {}
    for g in sorted(goals):
        if len(by_head[g]) != 2:
            return
        direct, shared = by_head[g]
        if rules[direct][0]:
            direct, shared = shared, direct
        support = rules[shared][0]
        tick(1 + len(support))
        if rules[direct][0] or not support or support & goals:
            return
        for x in support:
            if len(by_head[x]) != 1 or rules[by_head[x][0]][0]:
                return
        menu[g] = direct, shared

    # Node names are atoms (strings), so the two terminals cannot collide.
    source, sink = 0, 1
    capacity = defaultdict(dict)

    def arc(a, b, c):
        capacity[a][b] = c
        capacity[b][a] = 0

    bound = 1 + sum(rules[d][2] for d, _ in menu.values())
    for g, (direct, shared) in menu.items():
        arc(source, g, max(0, rules[direct][2] - rules[shared][2]))
        for x in sorted(rules[shared][0]):
            arc(g, x, bound)
            arc(x, sink, rules[by_head[x][0]][2])

    while True:
        seen = {source: source}
        queue = deque([source])
        while queue and sink not in seen:
            u = queue.popleft()
            tick(1 + len(capacity[u]))
            for v, c in capacity[u].items():
                if c and v not in seen:
                    seen[v] = u
                    queue.append(v)
        if sink not in seen:
            break
        path = []
        v = sink
        while v != source:
            path.append((seen[v], v))
            v = seen[v]
        tick(len(path))
        amount = min(capacity[a][b] for a, b in path)
        for a, b in path:
            capacity[a][b] -= amount
            capacity[b][a] += amount
    selected = {
        g for g in menu if g in seen and rules[menu[g][0]][2] > rules[menu[g][1]][2]
    }
    needed = {x for g in selected for x in rules[menu[g][1]][0]}
    steps = [by_head[x][0] for x in sorted(needed)]
    steps.extend(
        shared if g in selected else direct for g, (direct, shared) in menu.items()
    )
    return sum(rules[k][2] for k in steps), steps


def timed_plan(facts, rules, goals, limit, deadline, tick):
    require(type(goals) is list and goals and 0 < nat(deadline) <= 512)
    nat(limit)
    seeds = set(map(atom, facts))
    targets = set(map(atom, goals)) - seeds
    raw = cone(seeds, rules, sorted(targets), tick)
    require(len(raw) <= 512)
    by_head = defaultdict(list)
    clean = {}
    for key, (prem, head, w) in raw.items():
        tick(1 + len(prem))
        clean[key] = set(prem) - seeds, head, w
        by_head[head].append(key)
    if deadline >= 2:
        pref = _prefix(by_head, targets, clean, tick)
        if pref is not None:
            cost, steps = pref
            require(cost <= limit)
            return {"steps": steps, "cost": cost, "method": "prefix"}

        cut = _closure(by_head, targets, clean, tick)
        if cut is not None:
            cost, steps = cut
            require(cost <= limit)
            return {"steps": steps, "cost": cost, "method": "closure"}

    # Group all choices for a head. Each pending rule remembers only its
    # largest processed premise time. H is also the sentinel for absence.
    graph = TopologicalSorter()
    for v in sorted(targets):
        graph.add(v)
    consumers = defaultdict(list)
    for key, (prem, head, w) in clean.items():
        graph.add(head, *sorted(prem))
        for v in prem:
            consumers[v].append(key)
    order = list(graph.static_order())
    require(len(order) <= 512)
    index = {k: i for i, k in enumerate(clean)}
    states = {(0,) * len(clean): (0, None)}
    for v in order:
        row = [index[i] for i in by_head[v]]
        update = [index[i] for i in consumers[v]]
        next_states = {}
        options = by_head[v] + ([] if v in targets else [None])
        for sig, (cost, parent) in states.items():
            for key in options:
                tick()
                if key is None:
                    arrival, price = deadline, cost
                else:
                    arrival = sig[index[key]] + 1
                    price = cost + clean[key][2]
                if price > limit or arrival > deadline:
                    continue
                tick(len(sig) + len(update))
                new = list(sig)
                for j in row:
                    new[j] = 0
                for j in update:
                    new[j] = max(new[j], arrival)
                new = tuple(new)
                if new not in next_states or price < next_states[new][0]:
                    next_states[new] = (price, parent if key is None else (key, parent))
                require(len(next_states) <= 4096)
        require(next_states)
        states = next_states
    cost, node = min(states.values(), key=lambda pair: pair[0])
    steps = []
    while node is not None:
        tick()
        key, node = node
        steps.append(key)
    return {"steps": steps[::-1], "cost": cost, "method": "pending_maxima"}


def balance(facts, rules, goals, steps, tick):
    """Factor non-branching unary paths into balanced transitive implications."""
    from collections import Counter

    require(type(steps) is list and type(goals) is list)
    depth = {atom(f): 0 for f in facts}
    goals = set(map(atom, goals))
    uses = Counter()
    for i in steps:
        prem, head, price = rules[i]
        tick(1 + len(prem))
        nat(price)
        require(head not in depth and set(prem) <= depth.keys())
        depth[head] = 1 + max((depth[x] for x in prem), default=0)
        uses.update(prem)
        if len(prem) != 1:
            uses.update(prem)
    require(goals <= depth.keys())
    # Postpone an internal unary edge to its sole consumer. Each list is
    # moved, never copied. Mandatory intermediate goals stay materialized.
    pending = {}
    groups = []
    height = dict.fromkeys(facts, 0)
    for i in steps:
        tick()
        prem, head, _ = rules[i]
        group = pending.pop(prem[0], []) if len(prem) == 1 else []
        group.append(i)
        if len(prem) == 1 and uses[head] == 1 and head not in goals:
            # Only delay when the consumer itself is unary.
            pending[head] = group
        else:
            groups.append(group)
    require(not pending)
    for group in groups:
        prem = rules[group[0]][0]
        head = rules[group[-1]][1]
        height[head] = 1 + max(
            (len(group) - 1).bit_length(), max((height[x] for x in prem), default=0)
        )
    return {
        "groups": groups,
        "depth": max((depth[x] for x in goals), default=0),
        "height": max((height[x] for x in goals), default=0),
    }
