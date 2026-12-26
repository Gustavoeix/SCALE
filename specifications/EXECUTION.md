# Finite mathematical operations

Install this checkout with `python -m pip install .`. The library uses the Python standard library (Python 3.11 or later). It never calls a model, executes a generated program or reads a network resource.

```python
from scale import Frame, State, Outcome, apply
import json

frame = Frame("two events", "fixed", "supplied rules", "none",
              "Horn consequence", "finite", 500, "initial")
result = apply(State(frame), "P1", {
    "facts": ["x"], "rules": {"step": [["x"], "y", 1]}
}, reserve=20)
if result.outcome == Outcome.CERTIFIED:
    facts, trace = json.loads(result.receipt.output)
```

The caller owns the immutable comparison frame, the prior assumptions and the active obligations. Frame strings identify host contracts. They cannot prove that the specified observation mechanism exists. State carries the frame, consumed work, evidence and an immutable library. Pass the returned state to the next operation, including after refusal. Only the host's original acceptance checker may promote a derived object to a witness. A receipt is a record of a calculation on supplied inputs. Never deserialize an untrusted state as authority.

## Executable domains

Payload keys are exactly the named function parameters other than the internal tick callback. Use lists for sequences, string keys for maps, integers or rational strings for exact scalars, and no floats. Each entry links to its source module. The [catalog](../scale/README.md) gives mathematical hypotheses. The runtime has narrower domains.

|Entry|Construction and verification boundary|
|---|---|
|[P1, P2](../scale/discrete.py)|Ground rules map IDs to premises, head and nonnegative event price. P1 records a forward trace. P2 enumerates minimal immutable event sets for an acyclic goal cone. It refuses recursion outside the supplied facts. Reconstruct each candidate by forward application. Superset deletion requires nonnegative costs.|
|[P3, P5](../scale/discrete.py)|Integer directed arc costs with explicit indexed paths, or vertex signs and signed edges. Augment by reversed path totals and solve difference constraints. Verify every inequality and tight path. P5 returns a forest-normalized solution or a conflicting edge and forest. Disconnected components retain independent flips.|
|[P4](../scale/discrete.py)|Given an injective image of a forbidden monochromatic clique of the specified size in a cyclic coloring, return its required distance mask. Only completions agreeing on every mask entry are excluded. The host must match the forbidden color and size to the actual task.|
|[S1](../scale/discrete.py)|Deterministic labeled finite system with action entries [price, successor]. Refine until class signatures agree. Preserve the state-to-class map. No hidden workspace.|
|[S2–S4](../scale/linear.py)|Rational matrices. S2 constructs reachable siblings and tests all pairs of kernel basis vectors. S3 reduces exposed rows against known observations, reporting the next independent query, if any. Reinvoke after legal observation and exposure. Full exhaustion and an unrestricted parameter are external conditions for query optimality. S4 solves for coefficients in supplied nuisance basis rows, rejecting singular restrictions.|
|[G1](../scale/guidance.py)|Explicit finite world table, legal outputs, nonnegative integer prices and deterministic tests. Keep nondominated worst prices by delivered instruction on each cell. Choose minimum worst work, then smaller output range. Every branch must strictly refine the cell. Tree construction can be exponential. No hidden world is used at execution.|
|[T1, T2, T4](../scale/analysis.py)|Proposal only. T1 scans strict slot groups using the smallest prior upper endpoint. T2 rotates a declared dead suffix. Neither establishes a model law, balanced validity or deadness from text. T4 orders unique-hit inspections by mass per cost under miss-only feedback. The separate inspection function implements the two-list robust bound.|
|[Cmp1, Cmp2](../scale/analysis.py)|Cmp1 takes initial lower mass and cells [mass, chain] with nonnegative coefficient pairs. It intersects prefix capacities before filling the cheapest segments. Cmp2 prices a prior against a finite list of vectors. Only the supplied menu is separated. The caller must establish common conditioning, realizability and completeness, including routers.|
|[R1 and layout](../scale/analysis.py)|A full immutable ordered binary layout on finite endomaps. The operation builds the old product and recomputes the edited branch, applying left before right. Each standalone call pays for the old tree. The optional interval planner optimizes expected depth for positive stationary leaf probabilities, with cubic planning work.|
|[Additional exact calculations](../scale/analysis.py)|Binary observable-fiber loss, the uniform posterior hinge constant and the robust inspection bound. The [envelope](../scale/discrete.py) returns sharp heights and areas on an ordered supporting-line transcript under the free-line oracle model.|

T3 lacks a certified response and calibration law. G2 lacks a priced finite switching implementation. Both remain analytical and requests are refused. The other entries do not extend their finite guarantees to an unknown language model.

## Library, costs and safety

[Library operations](../scale/library.py) replay a certified record before publishing it. Snapshot identity consists of the frame and ordered immutable entries with their full inputs and dependencies. Compose P1 rule dictionaries by event identity with compose_horn. A conflicting definition is refused. Reuse recomputes from fresh facts. Other operator entries identify fixed maps, with fresh explicit inputs. Invalidate a key with revise or pass a trusted prior snapshot for rollback within the same frame. Keep the current work counter. Storage of retained older snapshots belongs to the caller. No executable constructor is learned.

Work is an abstract tariff. It includes dispatch, 64-byte input and output blocks, operator-specific ticks (e.g. rule incidences, plan comparisons, row reductions, graph relaxations), and snapshot operations. Reservations protect the remaining logical allowance. Evidence occupancy counts retained canonical input and output bytes, excluding interpreter objects, keys and transient memory. State elapsed time measures apply calls. Host-side publication, storage, retrieval and external observation times require separate measurement. Refusal and exhaustion retain incurred charges. Limit the host process separately for CPU and memory. This interface is for typed mathematical data, not arbitrary untrusted Python objects.

## Continuations and constructors

A depth-constrained P2 instance retains one cheapest prefix per vector of unfinished premise maxima. Price and round caps apply to the reconstructed original events. A named goal cannot be omitted at its processing cut. Only acyclic cones admit this planner. Resource refusal gives no infeasibility certificate. The nested-support scan is a special case with a checkable linear recognition test. Arbitrary overlaps with one shared and one direct alternative per goal use an exact maximum-closure cut on independent prerequisites. Residual adjacency scans and augmentations are charged. The ordered fallback uses pending maxima.

A separating partition on a named finite set defines a restriction, a product reconstruction and a constructor for the next quotient. The proof carries strict conditional links and a terminal separation check. New revisions must replay old links or prove a normalized submodular increment. Current values never inherit old numerical answers. Validate the observation promise separately from discovery. Explicit data may admit direct synthesis during validation.

One host proposal may restrict a compiled view. Reserve the original replay and a fallback before requesting it. A projection preserves admissible witnesses only with original event identities and original acceptance. A proposed event set has no authority to certify its own validity.

|Finite call|Domain and output|Checks and costs|
|---|---|---|
|`P2_depth`|P2 facts, rules and goals plus integer limit and deadline (1–512). Returns steps, cost and method.|Reject cycles, more than 512 relevant rules or facts, and more than 4096 active vectors. Charge incidence scans, choices and vector updates. Replay in the original rule table.|
|`balance`|P2 data plus topologically ordered steps. Returns groups, primitive depth and balanced height.|An inner fact may disappear only at a single unary use outside the goals. Preserve ordered leaves and charge each premise and step.|
|`separate`|1–32 indexed positions, up to 128 terms [distinct positions, values]. Local bit zero is the first position. Arity 1–8. Nonnegative normalized integers with n plus sum of maxima at most 255.|Validate every elementary diminishing square. Return block masks and strict links [term, local i, local j, local context]. Each link joins components.|
|`factor_product`|Same input, plus reconstruction by local sums. No block above 16 positions.|Charge table entries, squares, term scans and nonempty subsets weighted by local arities. Return factors and total. Replay strict links, zero partition gap and restricted sums.|

Publish a checked factor or separation receipt as an operator via `scale.library.publish`. Supply exactly one such dependency to extend its identical term prefix on the same universe. The trusted snapshot saves old square scans. The constructor rechecks shape and price bounds and recomputes all numerical factors. Subtraction, renumbering and uncontrolled snapshots have no inherited authority. Public untrusted evidence requires full replay.

The Python-only `scale.partition.discover(n, value, tick, previous=())` implements Theorem 27 for up to 64 positions. Use exact integer or rational values under a separately established promise. The callback must charge its own evaluation. Previous triples are disjoint original masks for two mandatory blocks and their context. This procedure checks strict slack again before contraction. It returns sorted masks, ordered links and the count of distinct fresh nonempty probes.
