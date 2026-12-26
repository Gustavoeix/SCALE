# MIAT · A common mathematical specification

This is the reference interpretation of SCALE I–XI. It fixes the meaning of each comparison. No axiom postulates that assistance works.

## Primitives

A comparison frame is
$$\mathfrak F=(X,\mathcal D,\mathcal O,M,\mathcal W,u,\mathcal H,\mathcal R,B,L_0).$$
Here $X$ is a set of worlds, $\mathcal D$ the declared evaluation laws, $\mathcal O$ the observable channels and their permissions, $M$ the frozen model kernel, $\mathcal W(x)$ the acceptable witnesses, $u$ a terminal utility in $[0,1]$, $\mathcal H$ the admissible uniform controllers and operations, $\mathcal R$ the accounting rules, $B$ the caps and $L_0$ the initial library with provenance. A world includes latent facts. It is distinct from its public rendering. The controller never receives a world identifier unless explicitly observable.

The default semantics is finite histories, finite menus and finite horizons. Distributional results in I use measurable kernels and bounded integrable utilities. Rates in VII–IX concern sequences of separately specified finite frames. Never infer a single infinite controller from a sequence of optima.

## Axioms

**A1 · Semantic identity.** A task fixes its accepted objects before any policy runs. A change of coordinates must exhibit a translation from accepted outputs back to acceptable original witnesses. Equivalence claims require both directions on the declared domain. The evaluator is fixed. A forecast is a separate decision task. For proof success use an independently sound verification predicate. Refusal, rejection and exhaustion score zero for that objective.

**A2 · Causal access.** Initial code, tables and the distribution of private coins are specified before the realized task. Each action is measurable with respect to the available history, private state and coins. Identical records with the same internal state induce identical action laws. World-dependent side information enters only through a declared channel. A checker providing feedback is such a channel. The model's parameters, tokenizer and invocation rights are fixed within the comparison. New prompts are actions. New weights change the frame.

**A3 · Realizable composition.** A primitive is a typed partial transition with preconditions, resource effects and observable outputs. A compound operation is admitted only with a realizable controller for its ordering, branching, data retention and failure handling. Its law is obtained by conditioning on the actual intermediate state. Reuse requires a retained valid object. Mathematical existence of a selector grants no executable selector.

**A4 · Resource conservation.** Account for the union of executed events with multiplicity for recomputations. Sum work and traffic, bound peak live storage, and price elapsed time on the stated hardware. Count construction, failed attempts, model calls, output, verification, invalidation and retirement. Hard caps hold on every run unless the frame explicitly replaces them by an expectation. Initial artifacts are either common endowments or charged to a declared horizon. Unknown work is an unknown coordinate. Replacing it by zero changes the frame.

These are interface requirements. Utility maximization, optional mixing, free bypass, stationarity, independence, calibration and monotone library value are **not** axioms.

## Relative consistency and scope

A finite realization has worlds $0,1$ with fair prior, no initial observation, acceptable answer the world bit, a one-step channel returning it at price one, and a fixed model returning a fair bit. Allow a guess or a read followed by publication. Charge publication one. At cap one only guessing or refusal fits. At cap two reading and publishing fits. The identity translation preserves answers, all actions use only the current history, each plan is a finite tree and every path has the declared charge. This exhibits a nontrivial model of A1–A4 in ordinary finite probability. It is a relative consistency witness, not a proof of absolute consistency or logical independence. Reading here is additional evidence, not structural amplification.

Each commitment excludes a distinct failure. Changing acceptance can turn every failure into success. Supplying the hidden index bypasses acquisition. Combining the best actions from mutually incompatible histories installs an unpriced selector. Comparing a precomputed answer table to cold search without its setup changes the budget. None is remedied by optimizing the objective more precisely.

## Derived objects

For a legal complete policy $\pi$ let $a_i(\pi)=\mathbb E_{\mu_i}u$ and let $\Pi_H(B)$ be the policies of interface $H$ respecting A1–A4. For a finite family of laws define
$$K_H(B)=\{z\in[0,1]^d:\exists\pi\in\Pi_H(B),\ z_i\le a_i(\pi)\ \forall i\}.$$
A scalar competence is $V_H(p,B)=\sup_{\pi}p\cdot a(\pi)$ for a distribution $p$ over laws. Effective intelligence is the profile across the named frames. In the hard-cap setting a lottery may convexify $K$ only when it and every selected path fit. Otherwise store actual attainable vectors. With finite menus and all ex ante lotteries admitted, $K$ is a compact downward convex polytope.

**Separation.** Under that last condition a target $t\in[0,1]^d$ is feasible exactly when $p\cdot t\le V_H(p,B)$ for all $p$ in the simplex. Indeed the worst-coordinate surplus of the best mixture is $\max_a\min_p p\cdot(a-t)$ over the convex hull. Finite minimax gives $\min_p(V_H-p\cdot t)$. Nonnegative surplus is precisely feasibility. Without lotteries the vectors $(1,0),(0,1)$ satisfy every support test for $(1/2,1/2)$ and neither attains it. This corrects any unconditional reading of the geometry.

**Attribution.** Compare a joint policy against one reference containing the model-only menu, external-only menu, conventional alternatives and every affordable choice between them, including selection conditional on the problem. A separating prior certifies an advantage relative to those permissions. A policy-level gain over one baseline alone establishes less. If every assisted policy has an equally affordable baseline simulation with identical payoff law, the supremum cannot increase, by taking suprema over simulations. A fixed model can participate in a strictly better controller without any improvement in its parameters.

**Efficiency and compression.** At fixed utility use the set of feasible budget vectors. Lower work with increased storage can be incomparable. For a scalar monotone frontier the inverse cost is an infimum. Replacing the feasible set by a closed ray requires attainment of its left endpoint. Discovery requires producing a previously unavailable witness. Additional evidence, faster computation and improved use of existing evidence are separate causal explanations.

**Recursive order.** An order-zero task asks for a valid witness. At order $r+1$ a constructor publishes a typed artifact before a fresh order-$r$ request. Qualification is membership of a prespecified target in the resulting future region with its own use budget. Freeze the downstream interface and specify the permitted dependence of future requests on the constructor history. If the artifact must be deployed directly, evaluate its actual policy. The qualification predicate is an evaluation object, not a free oracle. Sum preparation and later use costs when comparing lifetimes. Reordering a library can improve future readiness even though the optimal original lifetime plan already allowed that reordering.

## Dependency map

|Additional hypothesis|Consequence|Failure without it|
|---|---|---|
|All payable lotteries and finite menus|VII and IX support geometry|An unattainable interpolated profile|
|Free terminal decoding|III transcript-cell optimum|Only an upper bound on deployed success|
|Complete legal contingent choices|VII residual-flow optimization|A planning relaxation|
|Reset, additive work and Cartesian inputs|VII and VIII block coding bounds in their respective interfaces|Prefix information can change future prices or permissions|
|Sound finite monotone implications|IV and VII least closure|Cyclic self-justification or nontermination|
|Stationary independent revision requests|VIII expected redesign bound|No guarantee on adverse edits|
|Common accepted output event and aligned prefixes|IX and X likelihood transport|Decoder changes can masquerade as model gains|
|Known conditional evidence law and specified proof feedback|XI calibration and stopping prices|No guarantee from a logit alone|

No single closure or coding theorem implies the other rows. The unification is in their common inputs and the rules under which their conclusions may be composed.
