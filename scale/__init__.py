"""Typed, deterministic finite operators. No model access or dynamic code."""

import json
import time
from dataclasses import dataclass, replace
from enum import StrEnum

from . import analysis as a
from . import discrete as d
from . import linear as l
from .guidance import guidance
from .partition import product, separate
from .strategy import balance, timed_plan


class Evidence(StrEnum):
    EQUIVALENCE = "equivalence"
    IMPLICATION = "implication"
    EXCLUSION = "exclusion"
    WITNESS = "witness"
    BOUND = "bound"
    FORECAST = "forecast"
    COMPARISON = "comparison"


class Outcome(StrEnum):
    PROPOSED = "proposed"
    CERTIFIED = "certified"
    REFUSED = "refused"
    EXHAUSTED = "exhausted"


E = Evidence
# Only exact finite subcontracts. No implicit assumptions about model response.
OPS = {
    "P1": (d.horn, E.IMPLICATION),
    "P2": (d.plans, E.IMPLICATION),
    "P2_depth": (timed_plan, E.IMPLICATION),
    "balance": (balance, E.IMPLICATION),
    "separate": (separate, E.EQUIVALENCE),
    "factor_product": (product, E.WITNESS),
    "P3": (d.potential, E.BOUND),
    "P4": (d.exclusion, E.EXCLUSION),
    "P5": (d.signed, E.EQUIVALENCE),
    "S1": (d.quotient, E.EQUIVALENCE),
    "S2": (l.induction, E.IMPLICATION),
    "S3": (l.identify, E.IMPLICATION),
    "S4": (l.recover, E.EQUIVALENCE),
    "G1": (guidance, E.BOUND),
    "Cmp1": (a.transport, E.BOUND),
    "Cmp2": (a.support, E.COMPARISON),
    "T1": (a.swap, E.EQUIVALENCE),
    "T2": (a.veto, E.EQUIVALENCE),
    "T4": (a.schedule, E.FORECAST),
    "inspection": (a.inspect, E.BOUND),
    "fibers": (a.fibers, E.BOUND),
    "uniform_hinge": (a.uniform_hinge, E.BOUND),
    "R1": (a.revise_product, E.IMPLICATION),
    "layout": (a.revision, E.BOUND),
    "envelope": (d.envelope, E.BOUND),
}


@dataclass(frozen=True)
class Frame:
    worlds: str
    laws: str
    observations: str
    model: str
    acceptance: str
    policies: str
    budget: int
    library: str
    max_evidence_bytes: int = 1 << 20


@dataclass(frozen=True)
class Receipt:
    frame: Frame
    name: str
    inputs: str
    output: str
    evidence: Evidence
    dependencies: tuple[str, ...]


@dataclass(frozen=True)
class Entry:
    key: str
    level: str
    receipt: Receipt


@dataclass(frozen=True)
class State:
    frame: Frame
    work: int = 0
    facts: tuple[Receipt, ...] = ()
    library: tuple[Entry, ...] = ()
    elapsed_ns: int = 0
    peak_evidence_bytes: int = 0


@dataclass(frozen=True)
class Result:
    state: State
    outcome: Outcome
    receipt: Receipt | None = None
    reason: str = ""


class Exhausted(Exception):
    pass


def canonical(x):
    return json.dumps(
        x, sort_keys=True, ensure_ascii=True, separators=(",", ":"), allow_nan=False
    )


def _check(x):
    if type(x) is dict:
        for k, v in x.items():
            d.require(type(k) is str)
            _check(v)
    elif type(x) is list:
        for v in x:
            _check(v)
    elif type(x) is str:
        d.require(len(x) <= 256)
    else:
        d.require(type(x) is int and x.bit_length() <= 256)


def apply(state, name, payload, *, dependencies=(), reserve=0):
    """State is trusted host data. Payload is a finite JSON mathematical record."""
    start = time.monotonic_ns()
    used = state.work
    peak = state.peak_evidence_bytes
    limit = d.nat(state.frame.budget) - d.nat(reserve)

    def tick(n=1):
        nonlocal used
        if used + n > limit:
            used = max(used, limit)
            raise Exhausted
        used += n

    def finish(status, receipt=None, reason=""):
        facts = state.facts
        if status == Outcome.CERTIFIED:
            facts += (receipt,)
        return Result(
            replace(
                state,
                work=used,
                peak_evidence_bytes=peak,
                facts=facts,
                elapsed_ns=state.elapsed_ns + time.monotonic_ns() - start,
            ),
            status,
            receipt,
            reason,
        )

    try:
        tick()
        d.require(type(payload) is dict and type(dependencies) is tuple)
        _check(payload)
        raw = canonical(payload)
        tick(1 + len(raw) // 64 + len(state.library) + len(state.facts))
        d.require(
            len(raw) <= 65536 and set(dependencies) <= {e.key for e in state.library}
        )
        fn, evidence = OPS[name]
        if name in ("T1", "T2"):
            # A permutation alone cannot establish a response law.
            d.require(type(payload["labels"]) is list)
            for label in payload["labels"]:
                d.atom(label)
        if name in ("P3", "P5"):
            d.require(
                type(payload["vertices"]) is list and type(payload["edges"]) is list
            )
            for v in payload["vertices"]:
                d.atom(v)
        if name == "S1":
            d.require(all(type(v) is dict for v in payload["transitions"].values()))
        if name == "G1":
            d.require(
                all(type(payload[k]) is dict for k in ("legal", "prices", "tests"))
            )
            d.require(len(payload["legal"]) <= 16 and len(payload["tests"]) <= 16)
        if name in ("P1", "P2", "P2_depth", "balance"):
            d.require(type(payload["facts"]) is list and type(payload["rules"]) is dict)
            for key, row in payload["rules"].items():
                d.atom(key)
                d.require(type(row) is list and len(row) == 3 and type(row[0]) is list)
                d.atom(row[1])
                for x in row[0]:
                    d.atom(x)
        if name == "P2":
            d.require(set(payload) == {"facts", "rules", "goals"})
            d.require(all(isinstance(payload[k], list) for k in ("facts", "goals")))
            for x in payload["goals"] + payload["facts"]:
                d.atom(x)
        if name in ("S2", "S4"):
            primary = payload["goals"] if name == "S2" else payload["nuisance"]
            d.require(0 < len(primary) <= 32 and 0 < len(primary[0]) <= 32)
        args = json.loads(raw)
        if name in ("separate", "factor_product"):
            d.require(set(args) == {"n", "terms"})
            if dependencies:
                d.require(len(dependencies) == 1)
                entry = next(e for e in state.library if e.key == dependencies[0])
                old = entry.receipt
                d.require(
                    entry.level == "operator"
                    and old.name in ("separate", "factor_product")
                    and old.frame == state.frame
                )
                tick(1 + (len(old.inputs) + len(old.output)) // 64)
                args["parent"] = json.loads(old.inputs), json.loads(old.output)
        data = fn(**args, tick=tick)
        if name == "P5" and "conflict" in data:
            evidence = E.EXCLUSION
        value = canonical(data)
        tick(1 + len(value) // 64)
        live = (
            len(raw)
            + len(value)
            + sum(len(r.inputs) + len(r.output) for r in state.facts)
        )
        if live > d.nat(state.frame.max_evidence_bytes):
            return finish(Outcome.EXHAUSTED, reason="evidence storage limit")
        peak = max(peak, live)
        rec = Receipt(state.frame, name, raw, value, evidence, tuple(dependencies))
        return finish(
            Outcome.PROPOSED
            if evidence == E.FORECAST or name in ("T1", "T2")
            else Outcome.CERTIFIED,
            rec,
        )
    except Exhausted:
        return finish(Outcome.EXHAUSTED, reason="insufficient logical work")
    except (
        ValueError,
        KeyError,
        TypeError,
        IndexError,
        ArithmeticError,
        RecursionError,
        AttributeError,
    ) as exc:
        return finish(Outcome.REFUSED, reason=str(exc)[:160])
