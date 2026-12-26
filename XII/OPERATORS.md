# HORIZON / PRISM · Mathematical operator library

**Status.** Proposed mathematical interface, revision 1. No executable API, deployment or assumption about existing PRISM internals. The names below identify mathematical contracts. Physical representation can change without changing the contract.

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

## Structural operators

|ID and map|Guard and construction|Evidence, cost and refusal|
|---|---|---|
|S1 · Quotient. Labeled states → classes and decoder|Refine terminal labels by enabled actions, charges and successor classes until stable. Deterministic finite transitions only.|Exact. Check each class signature and reconstruction on required observables. With $s$ states and $a$ actions, sorting gives $O(as^2\log s)$ comparisons plus graph acquisition. Refuse when hidden workspace changes future cost. [VIII](../VIII/ARCHITECTURE.md)|
|S2 · Invariant closure. Linear goals and constructors → inductive rows|Close goals under unary pullbacks and both partial applications with witnessed siblings. Form $J$ spanning the kernel.|Exact. Check constants, unary stability and $J^\top M_gJ=0$ for each binary residual. At most ambient dimension many strict additions. Each dense matrix restriction costs $O(d^3)$ after formation. A residual failure is inconclusive about the original goal. [II](../II/teoria.md)|
|S3 · Active identification. Accessible labeled ports → full closure|With an unrestricted linear parameter and promised effective finite closure, query only rows outside the known span. Derive forced labels and saturate fairly.|Conditional. Record row dependencies, observations and exhaustion proof. Exactly the rank deficit in unit queries, plus generation, elimination and checking. Refuse the minimality claim for restricted parameters or unequal prices. [III](../III/descoberta.md), [IV](../theory/information.md)|
|S4 · Completion. Candidate, measurements, nuisance subspace → representative|Verify that the measurement restriction has inverse $J$. Return $g+J(y-Lg)$, where $L$ here denotes the measurement map.|Exact. Check measurements and membership of the correction in the nuisance space. Dense square inversion costs cubic field work, then matrix applications. A representative becomes a witness only after independent semantic verification. [VI](../VI/theory.md)|

## Proof and knowledge operators

|ID and map|Guard and construction|Evidence, cost and refusal|
|---|---|---|
|P1 · Closure. Checked facts and finite Horn implications → least closure|Activate a rule only when all its typed premises are checked. Preserve derivation references.|Exact. Each incidence is processed once by counters plus rule checking. No cyclic bootstrapping. Retraction requires dependency-aware rebuilding. [VII](../VII/THEOREMS.md)|
|P2 · Shared derivation. Obligations → minimal sufficient event sets|For immutable events, take union of alternatives and pairwise unions for joint premises, pruning supersets.|Exact. Keep child witnesses and topological schedule. With $D$ event bits and $l,r$ plans, naive pruning costs $O(D(lr)^2)$. Exponential antichains are possible. Refuse static union pricing under eviction. [VIII](../VIII/OPERATOR_ALGEBRA.md)|
|P3 · Path certificate. Typed differences → decomposition and lower bound|In the IV calculus check path telescoping and a simultaneous Lipschitz potential tight on each requested pair.|Exact. Potential feasibility costs $O(V(E+q))$ relaxations for $q$ demands. Store paths and verify boundary conditions separately. A failed common potential may allow separate certificates. [IV](../theory/network.md)|
|P4 · Transport. Clique template and target order → forbidden partial coloring|Verify target color and clique size, injectivity of mapped vertices and all target pair distances. Exclude only the resulting cylinder.|Exact. $O(k^2)$ pair work per multiplier before support application. Charge mask or clause storage. Reject collisions. A valid exclusion proves no general Ramsey bound. [VI](../VI/theory.md)|
|P5 · Signed closure. Signed constraints → components and paths|Propagate signs on a spanning forest. Check every nontree edge and each premise that the move is realizable.|Exact on supplied active edges. Linear graph work. Return a conflict cycle or normalized solution representation. Charge explicit witness emission separately. [V](../V/theory.md)|

## Selection, transformation and revision

|ID and map|Guard and construction|Evidence, cost and refusal|
|---|---|---|
|G1 · Guidance. Legal tests and outputs → decision tree|For a public cell retain vectors of worst cost per delivered instruction. Combine children by coordinatewise maximum after charging the test. Minimize only on the retained feasible family.|Exact on finite strict refinements with sufficient cells. At most $2^{|X|}$ cells and potentially exponential vector sets. A full-guide code from VII cannot substitute for this computation. [VIII B](../VIII/THEOREMS.md)|
|G2 · Priced switching. Fixed procedure menu → finite controller|Use the positive resource deficits in VIII and fixed reset windows. Require reset semantics and known work bounds.|Analysis. A polynomial switching-state count in inverse slack excludes output coding, table synthesis and real dispatch prices. Withhold a hard-budget claim until those fit. [VIII D and §6](../VIII/THEOREMS.md)|
|T1 · Balanced rendering. Statement → reordered declaration|Check stable labels, equal output multiplicities, common support, contextual bounds and slot weights. Swap a strictly separated pair or solve the permitted assignment.|Conditional. Linear scan after slot ordering or cubic assignment work. Include the drift penalty and any horizon loss. Refuse if the certificate is nonpositive. [X](../X/THEOREMS.md)|
|T2 · Veto rendering. Statement and dead first tokens → equivalent order|Check the obstruction without using a hidden answer. For the exact geometric slot law rotate a forbidden prefix. Otherwise use the certified ratio optimization.|Conditional. Linear rotation or up to $O(m^5)$ arithmetic operations for general assignments, plus any prefill. Preserve the decoder. No gain assertion without suffix control. [X](../X/REASONING.md)|
|T3 · Neutral rendering. Typed layout → sign and confidence|Choose a neutral slot under certified additive response, nuisance symmetry and posterior alignment. Calibrate under the actual law.|Conditional. Price preprocessing, prefill and score access. Return a forecast only. Without calibration do not report a posterior. [XI](../XI/TRANSFORMER.md)|
|T4 · Proof scheduling. Forecast and witness costs → inspection order|For a unique hit with only exclusion feedback sort by probability divided by price. Use the interleaved recurrence only for its specified inventory law.|Conditional. $O(n\log n)$ comparisons for a list, $O(n^2k^2)$ states in XI's extended problem. Verify the hit, otherwise continue or return unresolved. [XI](../XI/PROOF_COST.md)|
|R1 · Revision. Certified ordered product and edit → new product and maintained layout|Rebuild the changed ancestor path. Under independent stationary edits use a priced interval redesign only when affordable.|Conditional. Edit price $a+ph_i$. Design takes $O(d^3)$ arithmetic work and $O(d^2)$ planning words. Validate new version before publication. Mean improvement does not imply per-edit safety. [VIII F–G](../VIII/RECURSIVE_AMPLIFICATION.md)|

## Comparison operators

|ID and map|Proof obligation|Output and cost|
|---|---|---|
|Cmp1 · Accumulate. Linked evidence → terminal lower bound|Check common world law or valid conditional transport, event type, matching policy versions, resource horizon and error bounds.|Exact arithmetic under supplied contracts. Linear work in chain length per coordinate. For unknown cell allocation sort prices as in [Composition](COMPOSITION.md).|
|Cmp2 · Separate. Candidate lower vector and control upper certificate → comparison|Verify nonnegative prior summing to one, inclusion of all admitted controls and strict support gap.|Exact for a finite menu with certified entries. Checking $m$ vectors on $d$ laws costs $O(md)$ arithmetic. A feasible control alone is a lower bound on its optimum. Refuse if evidence cannot upper-bound it.|

## Composition and admission to PRISM

1. Bind one immutable frame and register obligations, accepted event, comparator, horizon and resource vector. Reserve the cost of checking, fallback and late reconstruction. Distinguish an exact domain promise from an assumed model property.
2. Admit an operator only if its input type, domain, permissions, version and resource reservation match the actual record. A forecast may set an order of inspection. Only typed proof evidence may discharge a mathematical obligation.
3. Expand proposals into checkable obligations. Merge only by a proven congruence or by retained immutable event identity. Store assumptions and dependencies transitively. An invalidated proof retracts its dependent claims even if its numerical answer remains unchanged.
4. Validate reconstructed witnesses on the original statement. Separately compose performance evidence with Cmp1 and request Cmp2 only if a reference upper bound is available. Abstain from unearned claims.
5. Publish a revised library only after rechecking the new snapshot and paying for version overlap. A rollback preserves availability only if the old version and selection cost remain affordable.

**Worked chain.** A precedence constraint certifies a dead initial name. T2 reorders an unordered declaration without changing the body. Its likelihood guarantee concerns the same complete output event. P1 may check the precedence relations of the returned ordering. Cmp1 subtracts any lost horizon mass, applies the likelihood factor and charges verification failures. Cmp2 cannot claim model-specific amplification if the admissible external class already contains an affordable exact topological sort. In that case return the witness and, if justified, a narrower claim about the original rendering.

**Invalid chain.** T3 emits a confidence of $0.9$. Passing that number directly to Cmp1 as proof success is illegal. T4 must provide a theorem relating the forecast to an actual checked hit under the remaining cap. A fallback that uses more time than reserved invalidates even a correct expectation comparison under a hard cap.

The first defensible transfer is the evidence and resource interface plus exact operators on already typed inputs. T1–T4, G2 and adaptive redesign have additional premises. Nothing in the library establishes a generic text-to-proof parser, a cheap certificate of transformer behavior or a universal speedup. The earlier [PRISM evaluation contract](../integrations/PRISM.md) remains historical context.
