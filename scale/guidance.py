"""Finite causal decision menus. Private worlds are never observed by the tree."""

from functools import lru_cache

from .discrete import atom, nat, require


def guidance(legal, prices, tests, tick):
    require(legal and all(isinstance(x, list) and x for x in legal.values()))
    for price, obs in tests.values():
        nat(price)
        require(
            obs.keys() == legal.keys() and all(type(v) is str for v in obs.values())
        )
    require(all(set(x) <= prices.keys() for x in legal.values()))
    for j, c in prices.items():
        atom(j)
        nat(c)

    def dominates(a, b):
        tick()
        return a.keys() == b.keys() and all(a[j] <= b[j] for j in a)

    def keep(menu, vec, tree):
        tick()
        if any(dominates(w, vec) for w, _ in menu):
            return
        menu[:] = [(w, t) for w, t in menu if not dominates(vec, w)]
        menu.append((vec, tree))

    @lru_cache(None)
    def solve(cell):
        options = []
        for j in sorted(set.intersection(*(set(legal[x]) for x in cell))):
            keep(options, {j: prices[j]}, {"deliver": j})
        for name, (price, obs) in tests.items():
            tick()
            parts = {}
            for x in cell:
                parts.setdefault(obs[x], []).append(x)
            if len(parts) < 2:
                continue
            partial = [({}, {})]
            for value, worlds in parts.items():
                combined = []
                for a, branches in partial:
                    for b, child in solve(tuple(worlds)):
                        costs = a.copy()
                        for j, w in b.items():
                            costs[j] = max(costs.get(j, 0), price + w)
                        keep(combined, costs, {**branches, value: child})
                partial = combined
            for vec, branches in partial:
                keep(options, vec, {"test": name, "branches": branches})
        return options

    options = solve(tuple(sorted(legal)))
    require(options)
    vec, tree = min(options, key=lambda pair: (max(pair[0].values()), len(pair[0])))
    return {"worst": max(vec.values()), "tree": tree, "prices": vec}
