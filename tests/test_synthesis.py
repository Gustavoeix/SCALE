import json
import unittest
from itertools import product

from scale import Frame, Outcome, State, apply
from scale.library import publish, reuse, revise
from scale.partition import discover


class Construction(unittest.TestCase):
    def setUp(self):
        self.state = State(
            Frame("finite", "exact", "public", "fixed", "proof", "menu", 10000, "L")
        )

    def checked(self, name, **p):
        result = apply(self.state, name, p)
        self.assertEqual(result.outcome, Outcome.CERTIFIED, result.reason)
        return json.loads(result.receipt.output)

    def test_clipping_and_deadline(self):
        # Two cheap delayed outputs conflict with the earlier goal deadline.
        r = {
            "a": [[], "a", 0],
            "late": [["a"], "x", 0],
            "early": [[], "x", 3],
            "finish": [["x"], "y", 1],
            "other": [["x", "a"], "w", 2],
        }
        args = {"facts": [], "rules": r, "goals": ["w", "y"], "limit": 7}
        for deadline in [2, 3]:
            costs = []
            for flags in product([False, True], repeat=len(r)):
                times = {}
                price = 0
                for use, (prem, head, c) in zip(flags, r.values()):
                    if use and set(prem) <= times.keys():
                        times[head] = min(
                            times.get(head, 100),
                            max((times[x] for x in prem), default=0) + 1,
                        )
                        price += c
                if all(times.get(x, 100) <= deadline for x in args["goals"]):
                    costs.append(price)
            plan = self.checked("P2_depth", **args, deadline=deadline)
            self.assertEqual(plan["cost"], min(costs))
        for bad in [
            {"deadline": 1},
            {"deadline": 2, "limit": 5},
            {"deadline": 2, "rules": {**r, "cycle": [["y"], "a", 1]}},
        ]:
            self.assertEqual(
                apply(self.state, "P2_depth", args | bad).outcome, Outcome.REFUSED
            )

    def test_prefix_and_chain(self):
        r = {}
        goals = []
        for i in range(10):
            g = f"g{i}"
            goals.append(g)
            r[g] = [[], g, 2]
            r[f"p{i}"] = [[], str(i), 1]
            r[f"q{i}"] = [[str(j) for j in range(i + 1)], g, 0]
        plan = self.checked(
            "P2_depth", facts=[], rules=r, goals=goals, limit=10, deadline=2
        )
        self.assertEqual((plan["cost"], plan["method"]), (10, "prefix"))
        r = {str(i): [[str(i - 1)], str(i), 1] for i in range(1, 9)}
        proof = self.checked(
            "balance", facts=["0"], rules=r, goals=["8"], steps=list(r)
        )
        self.assertEqual((proof["depth"], proof["height"]), (8, 4))
        r["z"] = [["4", "8"], "z", 1]
        proof = self.checked(
            "balance", facts=["0"], rules=r, goals=["z"], steps=list(r)
        )
        self.assertEqual(proof["groups"][-1], ["z"])
        self.assertEqual(len(proof["groups"]), 3)

    def test_closure_overlapping_supports(self):
        # Pricing the common prerequisite twice would select direct proofs.
        rules = {
            "x": [[], "x", 2],
            "y": [[], "y", 3],
            "z": [[], "z", 2],
            "a": [[], "g", 5],
            "b": [[], "h", 5],
            "c": [[], "i", 1],
            "aa": [["x", "y"], "g", 1],
            "bb": [["y", "z"], "h", 1],
            "cc": [["x"], "i", 2],
        }
        p = self.checked(
            "P2_depth",
            facts=[],
            rules=rules,
            goals=["g", "h", "i"],
            deadline=2,
            limit=10,
        )
        self.assertEqual(p["method"], "closure")
        self.assertEqual(p["cost"], 10)
        self.assertEqual(set(p["steps"]), {"x", "y", "z", "aa", "bb", "c"})

    def test_exact_probes(self):
        def tick(n=1):
            pass

        for b, expected in [(1, 0), (2, 3), (3, 4), (6, 5), (10, 6)]:
            self.assertEqual(discover(b, int.bit_count, tick)[2], expected)
        blocks, links, _ = discover(6, lambda s: -int(s & 7 == 7), tick)
        self.assertEqual(blocks, (7, 8, 16, 32))
        blocks, new, _ = discover(
            6, lambda s: -int(s & 7 == 7) - int(s & 12 == 12), tick, links
        )
        self.assertEqual(blocks, (15, 16, 32))
        self.assertEqual(len(new), 3)
        with self.assertRaises(ValueError):
            discover(6, int.bit_count, tick, links)

    def test_revision_and_product(self):
        p = {"n": 4, "terms": [[[0, 2, 3], [0, 1, 1, 2, 1, 2, 2, 2]]]}
        first = apply(self.state, "factor_product", p)
        op = publish(first.state, "split", first.receipt, "operator")
        q = {"n": 4, "terms": p["terms"] + [[[1, 2], [0, 1, 1, 1]]]}
        step = reuse(op.state, "split", q)
        fresh = self.checked("factor_product", **q)
        self.assertEqual(fresh, json.loads(step.receipt.output))
        self.assertEqual(fresh["blocks"], [15])
        self.assertEqual(
            fresh["total"],
            sum(
                1 << (min(2, (s & 13).bit_count()) + int(bool(s & 6)))
                for s in range(16)
            ),
        )
        self.assertEqual(
            reuse(op.state, "split", dict(q, terms=[])).outcome, Outcome.REFUSED
        )
        self.assertEqual(
            apply(op.state, "factor_product", dict(q, parent=[])).outcome,
            Outcome.REFUSED,
        )
        self.assertEqual(
            apply(
                self.state, "separate", {"n": 2, "terms": [[[0, 1], [0, 0, 0, 1]]]}
            ).outcome,
            Outcome.REFUSED,
        )
        self.assertFalse(revise(step.state, "split").state.library)
