# MIAT 0.8 · Endogenous and recursive amplification

Retain the [definitions and resource conventions of MIAT 0.7](../VII/FOUNDATIONS.md). The main change is the feasible set. A guide in VII could see the whole problem word. In VIII the guide itself is a uniform admissible computation. The distinction matters even when it sends just one bit.

## A single optimization at two time scales

At deployment state $L$ let $\mathcal P(L,B)$ be the permitted procedures whose **entire** charge fits $B$. Include the generator, continuation, proof dependencies, update and any charged preparation. A procedure induces a law of terminal payoff $u$ and successor state $L'$. Its one-task competence is the expectation of $u$. For a horizon with additive rewards and remaining work $b$, under known conditional laws and arbitrary legal contingent choices, the optimal cumulative reward satisfies
$$
U_t(L,b)=\sup_{P}\mathbb E_P[u+U_{t-1}(L',b-C_P)],\qquad U_0=0 .
$$
Use only procedures with nonnegative remaining resources on every path. Here $L$ includes the entire information state and outstanding obligations. Peak storage is a separate feasibility constraint. A chosen first procedure bounds all legal suffixes by their optima. Conversely, for finite histories pasting optimal or uniformly near-optimal suffixes attains the bound in the limit. This is VII's variational principle applied to state-producing operations. With restricted program sizes, the more general optimization is over complete allowed programs and this recursion may only upper-bound the value.

The preceding identity organizes the problem. Its content depends on characterizing the feasible operations. This chapter supplies three such characterizations for different, explicitly restricted interfaces.

|Question|Mathematical answer|Restriction|
|---|---|---|
|How many instructions must cross a boundary if the solver pays to determine them?|[Theorem A](THEOREMS.md) gives a dual work–range frontier. B and C price branching and indistinguishability.|Finite exact procedures, Cartesian tasks and specified switching rights.|
|Can separately useful reasoning steps be charged once?|[Proposition E](OPERATOR_ALGEBRA.md) retains the minimal event sets sufficient for a proof.|Immutable shareable events, adequate storage and explicit dependencies.|
|Can a system change the cost of constructing its successors?|[Theorems F and G](RECURSIVE_AMPLIFICATION.md) identify the price of maintaining a constructor and the cost of learning a better layout.|Certified ordered products and a specified revision interface.|

A common restriction is **which distinctions the continuation can exploit**. If two branches issue the same instruction and keep no other state, reserve the larger branch cost for it. If two proofs require the same persistent event, charge the event once. If the constructor retains different subproducts, identical current answers may have different future costs. Merging by current answer alone is unsound for the recursive objective.

## What changes relative to supplied guidance?

In VII a priced covering law used a mixture over continuations to cover each world. In VIII the optimization is over feasible ways of *finding* continuations. The relevant sum weights the largest actual work for each delivered instruction. It is computed after the program's permissible distinctions have been imposed. The order of these operations is essential.

**Strict separation without hidden solutions.** Let each publicly readable input be one of three symbols and each available instruction cover one of the three two-symbol subsets. Charge one to read the symbol and zero to apply the instruction. For a causal one-task selector the range contains at least two instructions, attained by reading once and assigning one of two covering pairs. Without reading, no answer works everywhere. Thus its optimal one-step sum is $2e^\lambda$ and its rate is $\log 2$ for $b>1$, even with past instructions available. In VII the full-guide equal-price rate is $\log(3/2)$ because the optimal fractional cover has weight $3/2$ by incidence counting and equal weights. A block selector allowed to read the entire word at total cost $n$ and perform free lookup can recover the latter rate via VII's covering proof. The lookup assumption is strong. It isolates advance access from inference price. At a sufficiently enlarged per-task budget the same rate can be approached to any fixed tolerance by finite block lookup with charged storage and dispatch, as in D. No hidden mathematical labels were needed.

## What is conserved and what can grow?

Conditional computation cannot reveal facts absent from its observation channels. It can convert an inaccessible implication into a cheap instruction. Composition can alter which implications are usable together. Persistent computation can reorganize the cost of doing that conversion again. These are different changes to the same feasible-policy problem. In particular a decrease in selection cost can coexist with a higher output rate, and a lower mean generation price can coexist with lower competence at a particular hard cap.

There is no unconditional law of increasing intelligence here. [Limits](LIMITS.md) gives a reference comparison and counterexamples. Improvement requires a restricted baseline, useful structure, affordable production and a task distribution on which the resulting options matter. All comparisons hold model parameters fixed. No property of model weights alone follows.
