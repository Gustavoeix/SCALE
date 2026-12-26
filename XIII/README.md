# SCALE XIII — When should a forecast guide a proof?

This theoretical addendum connects [XI's inspection problem](../XI/PROOF_COST.md) to the [operator contracts](../XII/OPERATORS.md). It answers a narrow admission question for a future PRISM controller. It does not change HORIZON.

## The information contract

Exactly one checked witness exists in two disjoint sets of size $n$ each. Conditional on the **complete record used for scheduling**, the chance of the first set is $p$ in a certified interval $[l,u]$. Within either set the location is uniform. Checks have common price $c>0$, reveal only hit or miss and never produce reusable partial results. There is no further evidence channel. The controller may randomize independently before searching. Its objective is worst-case probability of a checked hit under a hard cap. All permitted $p$ are treated as possible.

Let $B$ be total work, $V$ the remaining certificate reserve and $C$ all other setup including selection, calibration, randomization and model inference. Put

$$t(C)=\min(2n,\max(0,\lfloor(B-V-C)/c\rfloor)).$$

An unaffordable setup must be declined before it is incurred. The formula gives zero achievable hits when no check fits. Context, latency and peak memory must also fit independently.

## Proposition · Sharp robust value

Write $t=t(C)$ and $d=\max(0,l-1/2,1/2-u)$. The optimal guaranteed probability at this record is

$$R(t,l,u)=\frac{t}{2n}+\frac{\min(t,2n-t)}{n}d.$$

If $l>1/2$, inspect the first set first. If $u<1/2$, reverse the order. If the interval contains one half, an equal lottery over the two orders is optimal. This lottery requires a legal random bit. An even split also suffices at even $t$.

**Proof.** Fix the controller coins. Before a hit the only possible replies are misses. Its all-miss path therefore specifies the relevant list of positions. Repetition does not help, and an order can be extended to use all $t$ slots in the absence of a hit. If $a$ positions on that list belong to the first set, success has probability

$$\frac{pa+(1-p)(t-a)}{n}
=\frac{t}{2n}+\frac{(2a-t)(p-1/2)}n.$$

The feasible interval for $a$ is $[\max(0,t-n),\min(n,t)]$ in integers. A lottery replaces $a$ by its expectation. When the interval for $p$ lies strictly above one half, the largest $a$ is optimal for every possible $p$, and the worst endpoint is $l$. Below one half use the smallest $a$ and endpoint $u$. Otherwise $p=1/2$ gives an upper bound independent of $a$, and the equal lottery makes the second term zero identically. Substitution proves the formula. ∎

**Why the mixing permission matters.** At $n=t=1$ and $[l,u]=[0,1]$, every deterministic choice has worst-case success zero. A fair choice guarantees one half. Thus an implementation without a random source cannot in general take the mixed frontier as attainable.

## The cost of the forecast

For a reference that inspects a uniformly random order without forecasting, reserve setup $C_0$ and write $t_0=t(C_0)$. The reference succeeds with probability $t_0/(2n)$ under any location law. With $t_1=t(C_1)$ after the forecast, strict robust improvement over that policy occurs exactly when

$$2\min(t_1,2n-t_1)d>t_0-t_1.$$

This follows by subtracting the two values. If a more capable reference has its own interval and setup, compare the two certified values for their respective uncertainty sets. Two lower bounds alone do not prove actual superiority. For a frontier claim, [Cmp2](../XII/OPERATORS.md) needs an upper bound for the whole competing class in a common frame.

**Analytical example.** Let $n=10$, $t_0=12$ and $t_1=10$. At $l=0.6$ and $u=0.9$ the worst-case success is $0.6$, exactly the reference value. At $l=0.7$ it becomes $0.7$. The upper endpoint does not rescue a weak lower guarantee. These are evaluations of the formula, not measurements.

## Selection before and after paying

The record may itself cost work. Using a favorable posterior to justify buying the very observation that produced it would violate causal access. Suppose the prior record certifies the distribution $w_s$ of future records, their intervals and their complete check allowances $t_s$. Include refusals, fallback and acquisition failures. For a finite record set with independently admissible conditional laws and no shared budget across records, the exact guaranteed success after purchase is

$$\sum_s w_s R(t_s,l_s,u_s).$$

**Proof.** Apply the feasible conditional policy above at each record. Its weighted guarantee is the stated sum. Conversely, for each conditional policy an adversary can choose its worst conditional law independently, and the proposition upper-bounds the result after weighting. If the laws are coupled but each interval remains sound, the sum remains a lower bound. ∎

## PRISM admission rule

1. **Before acquisition**, reserve all charges and compare the conditional sum with the declared alternative. If the record distribution is unknown, a minimum over certified possible records is conservative. Missing intervals preclude a positive claim based on confidence alone.
2. **After acquisition**, deduct sunk costs even if the forecast is ignored. Apply the sign or lottery rule to the actual record. No forecast discharges a proof obligation.
3. **At termination**, return a verified witness or unresolved. Report an advantage only at the comparison strength supported by the evidence.

A forecast calibrated on an entire population may fail on a selected subset. For example two equally frequent groups with conditional accuracies one and zero have aggregate accuracy one half. Routing only the second group invalidates an interval fixed at one half. The scheduler must condition on its routing information or retain an interval wide enough for that subset.

This is a derivation from a finite two-action minimax problem and elementary search ordering. It makes no claim of bibliographic priority, general model amplification or readiness for deployment.
