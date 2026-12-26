# MIAT 0.9 · From token probabilities to changes in competence

A fixed language model can assign very different probabilities to valid proofs of the same statement under equivalent presentations. An external transformation can exploit this dependence. For a gain to be attributed to joint use, the transformation must make a measurable difference relative to the original model, and the particular model must contribute something that the permitted external computation cannot supply by itself. Both claims depend on a declared resource envelope.

## Three levels of the same object

Use the state, operator and resource conventions of [VII](../VII/FOUNDATIONS.md) and [VIII](../VIII/MIAT.md). The new primitive for the language-model case is the conditional next-token law on each reachable textual prefix. Fix tokenizer, rendering, context length, decoding rules, permitted model access and accepted outputs. A transformed prompt must be constructed from authorized evidence. If the architecture makes a second inference, extracts logits, or inserts a candidate proof, change the resource ledger or the information contract accordingly.

1. **Present capability.** A task family determines a vector of success probabilities. The attainable lower profiles form $K_0(L)$ for current state $L$. A problem is inaccessible at threshold $\tau$ only relative to a specified uniform menu and cap. A single failure does not certify inaccessibility.
2. **Transformation.** A new policy changes the support in direction $p$ by $[p\cdot v-h_0(p)]_+$ if the old policies remain optional. A feasible target requires all deficient directions to be repaired. The signed prefix identity in [Geometry](GEOMETRY.md) decomposes a rendering's contribution to $v$ into changes in token allocation multiplied by downstream chances of a valid proof.
3. **Higher-order capability.** The same construction can be applied to a task whose answer is a transformation. The next state must support a specified future profile with a separate use budget. Creating one lucky proof, improving the expected score of a future solver and reliably producing a solver that meets a requirement are different activities.

More precisely, let a construction request $z$ specify a future family, target vector $t_z$ and use budget. A legal constructor $C$ observes only its admitted inputs and emits a checked artifact $A$ before the future input. Define $W_z^{(r+1)}$ as the set of artifacts whose induced order-$r$ region contains $t_z$. The recursion begins at order zero with the ordinary witness checker. The next competence vector has entries
$$a_i^{(r+1)}(C)=\Pr_{z\sim\nu_i,C}\{A\in W_z^{(r+1)}\}.$$
Use the same downward convex hull at each order. A **deployed** artifact includes its decoder and policy, so its success profile is that of the actual policy. For a **capacity** claim the artifact may enable a whole menu, but the future choice must be a legal uniform policy with all selector costs charged. Membership in $W$ is a mathematical evaluation criterion. An algorithm cannot assume free access to this predicate. When it cannot be checked online the result is a statement about capability, without a guaranteed way to recognize a successful artifact.

For state-dependent improvement require $K_{r+1}(L')$ to cross a target missed by $K_{r+1}(L)$ under the same future distribution, use rights and remaining creation cap. In addition, compare the entire update plus deployment against the original system given the same initial horizon. A state improvement need not be a lifetime optimum improvement. A fixed optimal policy already allowed to perform the update cannot be beaten by that very update.

## A law for competent construction

For a fixed request let $Q(A)\in[0,1]$ be a deployed artifact's conditional future success. Define $G_C(\tau)=\Pr_C(Q(A)\ge\tau)$. Then
$$\mathbb E_C Q=\int_0^1G_C(\tau)\,d\tau,\qquad
\sup_C\mathbb E_C Q\le\int_0^1\sup_C G_C(\tau)\,d\tau.$$
Indeed each artifact contributes an interval of length $Q(A)$. Integrating and averaging proves the identity, and pointwise domination gives the inequality. For finite menus equality holds exactly when one mean-optimal constructor attains the upper curve almost everywhere, since a nonnegative integrable gap has zero integral precisely in that case.

**Counterexample.** One program always obtains future success $1/2$. A second returns a perfect program or a worthless one with equal chances. They tie on mean terminal competence. The first reliably clears threshold $1/2$, the second alone sometimes clears $3/4$. Taking the best curve at every threshold gives area $3/4$, which no single constructor attains. Thus keeping just mean solution probability loses a real distinction in construction capability. Optimizing thresholds separately can also invent an unattainable system.

This extends the same geometry recursively. For any two constructors, dominance of the full curve implies dominance for every nondecreasing piecewise-linear valuation of future reliability. Write such a valuation as its value at zero plus the integral of its nonnegative slope up to $Q$, then take expectations. Conversely if dominance fails at a positive threshold, continuous piecewise-linear ramps rising from zero to one immediately below that threshold recover the failed inequality in the limit by bounded convergence. This is first-order stochastic dominance applied to generated capabilities.

## A diagnostic for the source of a gain

|Question|Evidence required in a mathematical claim|
|---|---|
|Did the frontier move?|One feasible joint profile and a separating prior or infeasible reference target.|
|Did the model's conditional computation matter?|Hold answer semantics fixed and identify positive signed prefix contributions, or prove that an identified model channel is necessary.|
|Could the external mechanism solve the task alone?|Upper-bound the strongest declared external-only class on the same inputs, including advice, saved resources and preprocessing.|
|Was the missing ability generated or retrieved?|Specify whether the useful relation follows from the visible statement, from facts in the weights, or from an additional observation.|
|Did construction improve?|Fix future tasks and executor, require publication before the future request and compare the complete reliability curve or an independently defined target.|

The [attention example](MODEL_SEPARATION.md) derives a local invariant from visible data. Its lower bound disappears under a stronger external read interface. The [table example](HIGHER_ORDER.md) lets the external program read every symbol. Its separation relies instead on prior knowledge in the weights. The [constructor capacity law](CONSTRUCTOR_CAPACITY.md) prices retaining distinctions for future requests. These proofs address different causes. Combining their conclusions without their hypotheses would overstate the result.

## Theoretical consequence for PRISM

A justified intervention would preserve the statement and verifier, specify a family of affordable renderings, and retain the original policy when optionality is possible. It would select a rendering only through affordable information. The geometry supplies a rejection certificate when even the maximal token redistribution cannot repair a deficient direction. A sufficient acceptance certificate uses lower bounds on signed contributions and the costs of construction. If neither bound is available, optimal rendering remains an open selection problem. The formulas contain conditional proof values and performance suprema that can be as hard to determine as solving the original tasks. No oracle for these values is proposed. No integration follows solely from the constructed examples.
