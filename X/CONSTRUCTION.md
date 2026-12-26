# The operator and its cost

## What is transformed

Take a task whose mathematical input is a finite labeled set and relations on its labels. Its declaration is unordered by the input grammar. The body uses stable names, never declaration indices. The output is an ordered sequence subject to a public multiplicity constraint and a separate mathematical predicate. The latter can depend on all entries jointly. Permuting declarations is an automorphism of this syntax-to-semantics map. Parsing the new statement produces exactly the same set, relations, output alphabet and predicate. The output itself is never permuted. If ties are broken by declaration order, or a name refers to an ordinal position, this proof is invalid.

The transformed object is the input string alone. No token bias is inserted into the decoder. The explanatory weights below describe how a *fixed* model responds to moving a declaration. Output filtering, retries and solution-dependent reweighting would define different interventions.

## How a frozen attention model can satisfy the contract

Here is an analytical sufficient realization of (1) in [Theorems](THEOREMS.md). Fix maximum vocabulary and context sizes. Use one causal attention head at each answer position whose permitted keys are exactly the declaration slots. Its query is constant, its key score at slot $s$ is a fixed positional scalar $\kappa_s$, and its value for label $j$ is the coordinate vector $e_j$. Its output coordinate for $j$ is
$$p_{\pi(j)}=\exp(\kappa_{\pi(j)})/\sum_s\exp(\kappa_s).$$
With a diagonal readout of scale $\lambda$, this contributes $\lambda p_{\pi(j)}$ to the logit for $j$. The allowed keys and parameters are fixed before seeing the task. The operator does not change an attention mask.

A separate causal computation reads the stable body and generated prefix, with the declaration order hidden from that computation. Its final score for $j$ is $b_j(x)+v_h(j)$, with known bounds $|v_h(j)|\le D_j$. For example a linear row $w_j$ on a representation of norm at most $H$ gives $D_j=H\|w_j\|_*$ by the dual norm inequality. A known body feature can enter $b_j(x)$ only if its extraction and cost are declared. The two scores add before softmax. At unit temperature this gives
$$a_j=e^{b_j(x)},\quad g_s=e^{\lambda p_s},\quad
l_j=e^{-D_j},\quad r_j=e^{D_j}.$$
Any fixed final temperature rescales all stated logits. Because the two channels do not interact before addition, the second computation sees the same input at identical prefixes in either rendering. It may still perform the difficult mathematical inference. This proves realizability for a class of networks. It does not establish this structure in a pretrained model.

The strict swap condition can be checked in log units without computing exponentials. Compare $\lambda p_s$ for slot order and test $b_i-D_i>b_j+D_j$. For positive $\lambda$ the slot order is simply the key order. With approximate arithmetic require disjoint outward-rounded intervals. Equality or unresolved precision triggers abstention. A uniform bound on a head's output without a justification of channel separation does not prove (1). With cross-channel interaction one needs the residual certificate of Section 4.

### A second way to obtain the bounds

If the interface exposes initial logits and the structural slot contribution is certified, a single original-prompt prefill can supply the label centers. Let $b_j$ be the initial logit minus the original slot contribution. If the remaining logit can drift from its initial value by at most $D_j$ at every relevant prefix, after removing common offsets, the same intervals apply. For a bounded representation the triangle inequality gives a conservative drift bound $2H\|w_j\|_*$. The prefill alone supplies **no** evidence for that bound. Bill the extra prefill and any repeated computation for the changed prompt. The primary construction above requires no inference before choosing the rendering.

## Formal operator

The grammar supplies the invariant. The model contract supplies a signed margin. The resource ledger determines admissibility. This order prevents a proposed transformation from inferring its own premises by inspecting successful outputs.

> 1. Check that the declaration can be reordered with identical semantics and token boundaries. Prove the necessary count condition from the output specification.
> 2. Reserve all costs, including the original generation horizon. Require a certified model contract applicable to this statement. If an obligation fails, report no certified change.
> 3. Scan groups in decreasing slot weight. Within each group compare every label's upper endpoint with the largest lower endpoint from **earlier** groups. Save the two corresponding names if strict separation holds.
> 4. In the exact case exchange that pair. Under drift, accept a proposed exchange only if its conservative total margin is positive. If it fails, other affordable candidates may be tested. Failure of that one test is inconclusive.
> 5. Re-emit the statement with the same body and the two declarations exchanged. Generate once using the original decoder, output budget and verifier.

When the only affordable candidates have layout restrictions, solve the assignment of Theorem 2 with forbidden edges removed if the restrictions are per label-slot pair. Coupled cost constraints need separate treatment. The operator is partial on the certified domain. Its total extension returns the identity elsewhere, with no claim of strict improvement there. Even the decision to return identity must fit the budget.

## Analytical instance

Let an arbitrary partial order on four stable names be supplied in the body. The answer must be a linear extension, written as exactly four label tokens. A finite nonempty partial order has a minimal element, since repeatedly descending otherwise repeats an element in a strict cycle. Removing it and inducting proves existence. The constructor never computes that element or inspects an extension. All successful strings use every label once.

Suppose the first two labels have $a_1=4,a_2=1$ and original slot weights $2,1$, with $a_3=a_4=g_{\pi_0(3)}=g_{\pi_0(4)}=1$. The contextual factors range in $[1,3/2]$ independently for the certificate. These slot ratios can be realized by the attention head above by choosing one strictly higher key and adjusting $\lambda$ to give log difference $\log 2$, ignoring a common scale.

Exchanging labels 1 and 2 reduces each normalizer by at least $4-3/2=5/2$. The new normalizer is at most $(4+2+1+1)3/2=12$. Hence every valid ordering gains a factor of at least $(29/24)^4$ by Theorem 2. The result holds for every partial order in this grammar. It also holds for any other nonempty acceptance subset of the permutations. The arithmetic is a lower bound on a ratio, not an absolute solution rate.

**Why the model may still matter.** A declaration swap cannot change the relative probabilities of two permutations under a context-independent kernel. Every permutation then has the same unnormalized product and the same denominator. Such a gain only increases mass on correctly formed outputs. A contextual model can instead supply genuine discrimination among admissible orderings. The following calculation separates these effects.

Let $L$ be the permutations. For $P(A)>0$ with $A\subseteq L$,
$$
\frac{Q(A)}{P(A)}
=\frac{Q(L)}{P(L)}
\frac{Q(A\mid L)}{P(A\mid L)}.
$$
In (1), set $W(y)=\prod_{h\prec y} Z_{\pi_0}(u_h)/Z_\pi(u_h)$ over the proper prefixes. On $L$, $Q(y)=P(y)W(y)$. Therefore
$$
Q(A\mid L)-P(A\mid L)
=\frac{\operatorname{Cov}_{P(\cdot\mid L)}(1_A,W)}
{\mathbb E_{P(\cdot\mid L)}W}.
$$
Both formulas follow by division and substitution. Uniform likelihood dominance alone leaves the covariance sign undetermined. The [refinement](REASONING.md) gives a second certificate when progress beyond formatting is required.

A topological sort can solve this illustrative task directly. No superiority over that external solver is implied. The example isolates the requested intervention on the frozen model.

## Resource contract

Let $F$ be one-time derivation and checking of the model contract. Let $G$ cover parsing, invariant checking and model-bound lookup, $S$ selection, $R$ serialization and semantic checking, $I$ prefill plus generation, and $V$ final verification. Require
$$F+G+S+R+I+V\le B_{\rm work}$$
for cold use. With a declared batch pay $F$ once and sum the other actual charges. Bound context, memory and latency separately. Equal prompt lengths preserve a dense transformer's token counts under a fixed horizon, but do not automatically equalize conditional execution or verification time. Use worst-case reservations. The same baseline horizon must fit after selection. Otherwise IX's horizon-loss term is required.

For grammar-certified counts and an explicit model contract, reading and copying a length-$n$ statement costs $O(n)$ symbol work, assuming stable fixed-width tokens. The exact pair scan uses $O(m\log m)$ comparisons or $O(m)$ with given slot order, and $O(m)$ working words. A supplied descending order permits a streaming scan with a constant number of indexed extrema. A dense maximum-weight assignment takes $O(m^3)$ arithmetic operations and $O(m^2)$ entries. Bit costs depend on precision. Bounds derived by enumerating the proof tree count toward $F$ or $G$ and can destroy the entire value of the construction. A baseline using all available compute need not leave room for even a single scan.
