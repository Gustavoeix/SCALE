"""Immutable snapshots. Retain the previous State to roll back explicitly."""

import json
from dataclasses import replace

from . import Entry, Outcome, Result, apply


def publish(state, key, receipt, level="lemma"):
    """Recompute before publication. Only fixed mathematical maps may be reused."""
    if state.work >= state.frame.budget:
        return Result(state, Outcome.EXHAUSTED)
    state = replace(state, work=state.work + 1)
    if (
        receipt not in state.facts
        or receipt.frame != state.frame
        or not isinstance(key, str)
        or not key
        or any(e.key == key for e in state.library)
        or level not in ("answer", "lemma", "operator")
    ):
        return Result(state, Outcome.REFUSED)
    replay = apply(
        state,
        receipt.name,
        json.loads(receipt.inputs),
        dependencies=receipt.dependencies,
    )
    clean = replace(replay.state, facts=state.facts)
    if replay.outcome != Outcome.CERTIFIED or replay.receipt != receipt:
        return Result(
            clean,
            Outcome.EXHAUSTED
            if replay.outcome == Outcome.EXHAUSTED
            else Outcome.REFUSED,
        )
    return Result(
        replace(clean, library=state.library + (Entry(key, level, receipt),)),
        Outcome.CERTIFIED,
        receipt,
    )


def revise(state, key=None, *, snapshot=None):
    """Invalidate a transitive dependency cone or restore a trusted prior snapshot."""
    target = state if snapshot is None else snapshot
    price = 1 + len(state.library) + len(target.library) + len(target.facts)
    if state.work + price > state.frame.budget:
        return Result(replace(state, work=state.frame.budget), Outcome.EXHAUSTED)
    state = replace(state, work=state.work + price)
    if (
        target.frame != state.frame
        or (snapshot is not None and key is not None)
        or (snapshot is None and key not in {e.key for e in target.library})
    ):
        return Result(state, Outcome.REFUSED)
    removed = {key}
    for e in target.library:
        if removed.intersection(e.receipt.dependencies):
            removed.add(e.key)
    library = tuple(e for e in target.library if e.key not in removed)
    facts = tuple(r for r in target.facts if not removed.intersection(r.dependencies))
    return Result(
        replace(
            state,
            library=library,
            facts=facts,
            peak_evidence_bytes=max(
                state.peak_evidence_bytes, target.peak_evidence_bytes
            ),
        ),
        Outcome.CERTIFIED,
    )


def reuse(state, key, payload):
    """Reapply an admitted map on new input. Never copy a past conclusion."""
    price = 1 + len(state.library)
    if state.work + price > state.frame.budget:
        return Result(replace(state, work=state.frame.budget), Outcome.EXHAUSTED)
    state = replace(state, work=state.work + price)
    for entry in state.library:
        if entry.key == key and entry.level == "operator":
            if entry.receipt.name == "P1":
                if set(payload) != {"facts"}:
                    return Result(
                        state,
                        Outcome.REFUSED,
                        reason="only fresh facts may be supplied",
                    )
                return compose_horn(state, (key,), payload["facts"])
            return apply(state, entry.receipt.name, payload, dependencies=(key,))
    return Result(state, Outcome.REFUSED)


def compose_horn(state, keys, facts):
    """Link checked Horn fragments by event ID, recomputing under explicit facts.

    Rule meanings must agree. Library assumptions are never imported as facts.
    The result can itself be published as an operator.
    """
    lookup = 1 + len(state.library) + len(keys)
    if state.work + lookup > state.frame.budget:
        return Result(replace(state, work=state.frame.budget), Outcome.EXHAUSTED)
    state = replace(state, work=state.work + lookup)
    entries = {e.key: e for e in state.library}
    rules = {}
    if not keys:
        return Result(state, Outcome.REFUSED)
    for key in keys:
        entry = entries.get(key)
        if not entry or entry.level != "operator" or entry.receipt.name != "P1":
            return Result(state, Outcome.REFUSED)
        price = 1 + len(entry.receipt.inputs) // 64
        if state.work + price > state.frame.budget:
            return Result(replace(state, work=state.frame.budget), Outcome.EXHAUSTED)
        state = replace(state, work=state.work + price)
        for i, row in json.loads(entry.receipt.inputs)["rules"].items():
            if i in rules and rules[i] != row:
                return Result(
                    state, Outcome.REFUSED, reason="conflicting event definitions"
                )
            rules[i] = row
    return apply(
        state, "P1", {"facts": facts, "rules": rules}, dependencies=tuple(keys)
    )
