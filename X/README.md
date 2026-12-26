# SCALE X — Theory of Constructive Intelligence Amplification

**Question.** Can a single change of statement increase a frozen model's probability of a valid solution without first finding one?

**Answer.** Yes on explicit domains. The constructor uses a public necessary condition on correct outputs and a certified bound on the model's response to an equivalent rendering. Without restrictions on that response no universal strict improvement is possible.

## The shortest construction

Suppose a mathematical statement lists objects in an order that carries no meaning. Its body contains a dependency requiring $a$ before $b$ in any correct output. The first declared name happens to be $b$. Every generated output is already a permutation. Move the declaration of $b$ to the end without modifying any other fact or the decoder.

For a fixed model whose first-token positional bonuses decrease by $\delta>0$ per slot and whose later relative logits are unchanged at identical prefixes, the exact result is
$$
\Pr_M(A\mid x')=
\frac{\Pr_M(A\mid x)}
{1-p+p e^{-m\delta}},
$$
where $m$ is the number of names and $p$ is the original probability of starting with $b$. This is strictly better for $p>0$ and positive original success. To choose the transformation, the system needs neither probability. It does not identify a correct first move. It certifies only that one move is impossible. The input scan and rotation must fit the budget alongside the original generation horizon.

The formula follows because all surviving first moves receive the same relative boost and every continuation after them has the same conditional distribution as before. The [proof and robust extension](REASONING.md) give a sufficient margin under bounded drift, plus an optimal robust assignment for arbitrary first-token slot weights when those are known.

## A second route when the model changes at many steps

If all solutions have the same balanced token counts, their unnormalized positional factors cancel across the entire sequence. One can choose a permutation by controlling normalizers. In a separable bounded-response class, a strictly improving robust permutation exists exactly when a pair of public score intervals is strictly separated in the wrong order. A single swap suffices. There is also a common adverse kernel when no such pair exists. This method can improve formatting alone, which is why the first construction uses a decoder that already enforces the format.

## Proofs and scope

* [Lemma 1 and Theorems 2–3](THEOREMS.md) derive the solution-free likelihood test, assignment and exact swap criterion from MIAT 0.9.
* [Construction](CONSTRUCTION.md) gives a fixed causal attention realization, a mathematical instance, the input-only algorithm and full budget conditions.
* [Theorems 4–5](REASONING.md) exploit a mathematical obstruction with the same permutation decoder on both sides.
* [Theorem 6 and limits](LIMITS.md) show the black-box cost of determining the direction of improvement and audit the conditions.

**Decision rule.** Change the statement only if the semantic proof, response bounds, strict margin and resource reservation all hold. Otherwise abstain from claiming improvement. The identity fallback is neutral in output law only if its own selection cost leaves the original generation budget intact.

This checkpoint is exclusively theoretical. No experiments, model queries, executable implementations or HORIZON changes were made. The results do not assert that any named pretrained model satisfies the response contract.
