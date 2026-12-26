import json
import unittest

from scale import Frame, Outcome, State, apply
from scale.library import publish, reuse, revise


class Contracts(unittest.TestCase):
    def setUp(self):
        self.s = State(
            Frame("finite", "prior", "public", "fixed", "check", "menu", 10000, "root")
        )

    def run_op(self, op, **payload):
        r = apply(self.s, op, payload)
        self.assertEqual(r.outcome, Outcome.CERTIFIED, r.reason)
        return json.loads(r.receipt.output)

    def reject(self, op, **payload):
        r = apply(self.s, op, payload)
        self.assertEqual(r.outcome, Outcome.REFUSED)
        self.assertGreater(r.state.work, 0)
        self.assertFalse(r.state.facts)

    def test_comparison(self):
        self.assertEqual(
            self.run_op(
                "Cmp1",
                cells=[["1/2", [[2, 0], [0, 0]]], ["1/2", [[1, 0]]]],
                minimum="3/4",
            ),
            "1/2",
        )
        self.reject("Cmp1", cells=[[1, [[2, 0], [0, 0]]]], minimum=1)
        self.reject("Cmp1", cells=[[1, [[-1, 0]]]], minimum=1)
        m = self.run_op(
            "Cmp2",
            prior=["1/2", "1/2"],
            controls=[[1, 0], [0, 1]],
            candidate=["1/2", "1/2"],
        )
        self.assertFalse(m["separates_menu"])
        self.assertEqual(self.run_op("uniform_hinge", k=2), "1/32")
        self.assertEqual(
            self.run_op("fibers", rows=[["a", 0, "1/2"], ["a", "1/2", 0]])["loss"],
            "1/2",
        )

    def test_graph(self):
        self.reject(
            "P3",
            vertices=["a", "b"],
            edges=[["a", "b", 1], ["b", "a", 1]],
            paths=[[0], [1]],
        )
        self.assertIn(
            "conflict", self.run_op("P5", vertices=["a"], edges=[["a", "a", -1]])
        )
        self.reject("P4", order=5, image=[0, 0], color="red", size=2)
        self.assertEqual(
            self.run_op("P4", order=5, image=[0, 4], color="red", size=2), {"1": "red"}
        )
        self.assertEqual(
            self.run_op("envelope", samples=[[0, 0, 1], [1, 0, -1]]), [["1/2", "1/4"]]
        )

    def test_structure(self):
        self.assertEqual(
            self.run_op(
                "S1",
                labels={"x": 0, "y": 0},
                transitions={"x": {"a": [0, "x"]}, "y": {"a": [1, "y"]}},
            ),
            {"x": 0, "y": 1},
        )
        self.assertEqual(
            self.run_op("S2", goals=[[0, 1]], constants=[[1, 0]], unary=[], binary=[])[
                "kernel"
            ],
            [["1", "0"]],
        )
        self.reject(
            "S2",
            goals=[[0, 1]],
            constants=[[1, 0]],
            unary=[[[0, 1], [1, 0]]],
            binary=[],
        )
        self.assertEqual(
            self.run_op("S3", known=[[[1, 0], 2]], exposed=[[2, 0], [0, 1]]),
            {"forced": {"0": "4"}, "query": 1},
        )
        self.reject("S3", known=[[[1], 2], [[1], 3]], exposed=[])
        self.reject(
            "S4", candidate=[1, 0], measurements=[[0, 1]], target=[1], nuisance=[[1, 0]]
        )

    def test_guidance(self):
        self.reject(
            "G1", legal={"a": ["i"], "b": ["j"]}, prices={"i": 1, "j": 1}, tests={}
        )
        self.assertEqual(
            self.run_op(
                "inspection",
                n=10,
                l="3/5",
                u="9/10",
                budget=12,
                setup=2,
                reserve=0,
                cost=1,
            )["guarantee"],
            "3/5",
        )
        for op, p in [
            ("T1", {"labels": ["a", "b"], "slots": [2, 1], "bounds": [[2, 3], [1, 1]]}),
            ("T2", {"labels": ["a", "b"], "dead": ["b"]}),
            ("T4", {"masses": ["1/2", "1/2"], "costs": [2, 1]}),
        ]:
            result = apply(self.s, op, p)
            self.assertEqual(result.outcome, Outcome.PROPOSED)
            self.assertFalse(result.state.facts)
        self.reject("T1", labels=["a", "b"], slots=[2, 1], bounds=[[1, 3], [1, 1]])

    def test_library(self):
        payload = {"facts": ["x"], "rules": {"a": [["x"], "y", 1]}}
        result = apply(self.s, "P1", payload)
        saved = publish(result.state, "first", result.receipt, "operator").state
        other = reuse(saved, "first", {"facts": []})
        self.assertEqual(json.loads(other.receipt.output), [[], []])
        both = publish(other.state, "child", other.receipt).state
        self.assertEqual(len(both.library), 2)
        removed = revise(both, "first").state
        self.assertFalse(removed.library)
        restored = revise(removed, snapshot=saved).state
        self.assertEqual(restored.library, saved.library)
        self.assertGreater(restored.work, both.work)
        self.assertEqual(
            apply(self.s, "P1", payload, reserve=9999).outcome, Outcome.EXHAUSTED
        )
        self.reject("P2", facts=[], rules={"a": [["x"], "x", 1]}, goals=["x"])
        layout = self.run_op("layout", weights=["1/2", "1/2"])["layout"]
        product = self.run_op(
            "R1", leaves=[[0, 0], [0, 1]], layout=layout, index=1, replacement=[1, 0]
        )
        self.assertEqual(product, {"previous": [0, 0], "product": [1, 1]})

    def test_compiled_rules(self):
        from scale.library import compose_horn

        s = self.s
        for key, x, y in [("a", "x", "y"), ("b", "y", "z")]:
            r = apply(s, "P1", {"facts": [x], "rules": {key: [[x], y, 1]}})
            s = publish(r.state, key, r.receipt, "operator").state
        r = compose_horn(s, ("a", "b"), ["x"])
        self.assertEqual(json.loads(r.receipt.output)[0], ["x", "y", "z"])
        compiled = publish(r.state, "both", r.receipt, "operator").state
        self.assertEqual(
            json.loads(reuse(compiled, "both", {"facts": []}).receipt.output), [[], []]
        )
        self.assertEqual([e.key for e in revise(compiled, "a").state.library], ["b"])

    def test_reservations_and_refusals(self):
        from dataclasses import replace

        s = State(replace(self.s.frame, max_evidence_bytes=2))
        self.assertEqual(
            apply(s, "P1", {"facts": [], "rules": {}}).outcome, Outcome.EXHAUSTED
        )
        self.reject("Cmp1", cells=[[1, []]], minimum="1e999999")
        self.reject("G2")
        self.reject("T3")
        self.reject("G1", legal=[], prices={}, tests={})
        self.reject("T1", labels=["a", "b"], slots=[1, 1], bounds=[[3, 4], [1, 2]])
