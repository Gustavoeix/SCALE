# HORIZON / PRISM · Mathematical operator library

**Status.** Mathematical interface with a [finite Python implementation](EXECUTION.md). The host remains responsible for domain recognition and original-witness replay.

## Common signature

An operator is a partial kernel
$$O:(\mathfrak F,\Gamma,L,b,\xi)\longrightarrow
(\xi',\Gamma',L',b',\kappa,\omega),$$
where $\Gamma$ is the active set of typed obligations and checked facts, $L$ a versioned immutable library snapshot, $b$ remaining budget, $\xi$ a payload, $\kappa$ evidence and $\omega$ one of proposed, certified, refused or exhausted. No operation may silently convert a proposal into a fact. A refused attempt consumes incurred costs and returns the last consistent snapshot. With no valid fallback reserve it must stop. A stochastic operator records its kernel and outcome, never an assertion that an unobserved sample was independently verified.

Every entry carries a mathematical domain, input and output types, side conditions, construction, checker, reconstruction map if applicable, version dependencies, actual ledger and pre-execution upper reservation. The frame fixes the prior, observable channels, kernel, tokenizer, decoding, horizon, proof calculus, data ownership and controller permissions. Changes to any relied-upon field invalidate dependent claims.

**Evidence types**

|Type|Meaning|Forbidden inference|
|---|---|---|
|Equivalence|Two presentations preserve the specified semantics through checked maps|Higher success probability|
|Implication|Accepted premises entail a typed conclusion in a named domain|Transfer to unrelated domains|
|Exclusion|A candidate subset cannot contain an accepted witness|Nonexistence outside that subset|
|Witness|The original verifier accepts the reconstructed object|Optimality or generalization|
|Bound|One-sided numerical inequality with its event, conditioning and units|An attained optimum without a matching witness|
|Forecast|A provisional decision and calibration assumptions|A proof|
|Comparison|A signed change against named controls at a budget|Expansion against an unbounded comparator|

**Availability.** *Exact* means checkable on finite supplied data under the stated formal domain. *Conditional* means it also needs a law, promise or model response certificate. *Analysis* means an auditor may use the result but no general affordable online construction is established. These classifications are independent of bibliographic originality.

## Composition and admission to PRISM

1. Bind one immutable frame and register obligations, accepted event, comparator, horizon and resource vector. Reserve the cost of checking, fallback and late reconstruction. Distinguish an exact domain promise from an assumed model property.
2. Admit an operator only if its input type, domain, permissions, version and resource reservation match the actual record. A forecast may set an order of inspection. Only typed proof evidence may discharge a mathematical obligation.
3. Expand proposals into checkable obligations. Merge only by a proven congruence or by retained immutable event identity. Store assumptions and dependencies transitively. An invalidated proof retracts its dependent claims even if its numerical answer remains unchanged.
4. Validate reconstructed witnesses on the original statement. Separately compose performance evidence with Cmp1 and request Cmp2 only if a reference upper bound is available. Abstain from unearned claims.
5. Publish a revised library only after rechecking the new snapshot and paying for version overlap. A rollback preserves availability only if the old version and selection cost remain affordable.

**Worked chain.** A precedence constraint certifies a dead initial name. T2 reorders an unordered declaration without changing the body. Its likelihood guarantee concerns the same complete output event. P1 may check the precedence relations of the returned ordering. Cmp1 subtracts any lost horizon mass, applies the likelihood factor and charges verification failures. Cmp2 cannot claim model-specific amplification if the admissible external class already contains an affordable exact topological sort. In that case return the witness and, if justified, a narrower claim about the original rendering.

**Invalid chain.** T3 emits a confidence of $0.9$. Passing that number directly to Cmp1 as proof success is illegal. T4 must provide a theorem relating the forecast to an actual checked hit under the remaining cap. A fallback that uses more time than reserved invalidates even a correct expectation comparison under a hard cap.

The first defensible transfer is the evidence and resource interface plus exact operators on already typed inputs. T1–T4, G2 and adaptive redesign have additional premises. Nothing in the library establishes a generic text-to-proof parser, a cheap certificate of transformer behavior or a universal speedup.

[Operator domains](../scale/README.md) · [Proof index](../proofs/README.md)

### Admission after discovery

* Use P1 first when closure is sufficient. On an over-price or late witness, P2_depth can retain time-compatible strategies. Accept an original event replay even when planning optimality was never independently checked. For unary segments the balance operation constructs implicit midpoint splits. An explicit round limit continues to apply to original firings.
* Use separate before factor_product when a trusted append-only parent is available. A prior receipt can supply mandatory joins only within an immutable, checked dependency chain. Check the terminal product in the current instance even then. For unrelated data use a fresh construction.
* The oracle interface in Theorem 27 is conditional. It cannot be invoked through a JSON payload. Its observation count excludes oracle evaluation and promise establishment.
