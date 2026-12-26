# From local mathematical certificates to a competence claim

A controller can improve early prediction, change the proof distribution, consume the reserve for verification and still fail to improve final success. The library therefore needs one end-to-end comparison on the original task. This chapter gives a sufficient test and identifies exactly which uncertainty it leaves.

## 1. A chain of evidence

In a fixed [frame](AXIOMS.md), let $a_{j,i}$ be the success probability on law $i$ of a **complete** policy after replacing the first $j$ components of a reference policy. Each hybrid uses its actual remaining budget and the same original witness checker. A component's certificate is an inequality
$$a_{j,i}\ \ge\ \alpha_{j,i} a_{j-1,i}-\beta_{j,i},\qquad \alpha_{j,i}\ge0.$$
A certificate must specify its input law, policy versions, cost reservation and event. A lower bound for answering true is not a lower bound for proving true. An operator may instead certify a general monotone lower map $f_{j,i}:[0,1]\to[0,1]$.

**Composition theorem.** Given lower bounds $l_i\le a_{0,i}$, the composite success is at least
$$L_i=(f_{m,i}\circ\cdots\circ f_{1,i})(l_i).$$
For affine certificates one may use $f(z)=\max(0,\alpha z-\beta)$ on the feasible range, rejecting inconsistent bounds above one. Without intermediate clipping a valid bound is
$$L_i^{\rm raw}=l_i\prod_{j=1}^m\alpha_{j,i}
-\sum_{j=1}^m\beta_{j,i}\prod_{k=j+1}^m\alpha_{k,i}.$$
If the control class has certified support upper bound $U(p)$ and $p\cdot L>U(p)$ for one probability vector $p$, then the composite attains a profile outside that reference region. Conversely, if all support values and the actual joint profile are known exactly and the reference region is compact, downward and convex, this test with exact inputs is necessary as well.

**Proof.** Monotonicity permits substitution of each predecessor lower bound, starting at $l$. Distributing the affine factors gives the explicit expression by induction. Every reference profile has weighted sum at most $U(p)$, while the composite achieves at least $p\cdot L$. The converse is the separation statement in AXIOMS. ∎

The factors multiply only for correctly linked *conditional certificates*. No rule multiplies observed gains of two policies measured independently against the same baseline. For example, two changes each raising the same success rate from $1/4$ to $1/2$ can be copies of the same idempotent operation. The second then has factor one on the changed input.

### Obtaining valid links

* **Output-law transport, IX–X.** For an unchanged acceptance event $A$, suppose every valid output except a set $E$ of old mass at most $\delta$ has new-to-old likelihood ratio at least $r$. Summing over $A\setminus E$ gives $Q(A)\ge r(P(A)-\delta)$. If an actual implementation differs from this ideal law by at most $\epsilon$ in total variation, the new bound loses at most $\epsilon$. Both errors require certificates. Neither can be set to zero by default.
* **Cap reduction, VII–XI.** If setup shortens the horizon, first subtract a bound $h$ on lost valid mass under the old policy at that shorter horizon. Then apply the likelihood bound there. The link is $z\mapsto [r(z-h-\delta)-\epsilon]_+$ on feasible inputs. Without a bound on $h$ or an unchanged horizon, withhold the claim. A formerly successful proof that always arrives at the last token can lose its entire mass.
* **Intuition and proof, XI.** For two equally sized sides and a uniform hidden location within the correct side, let a policy inspect $t\in[0,2n]$ entries, integer, first on its predicted side. If the side is correct with probability $q$ and the uniform law holds conditional on the scheduling record, verified success is
$$s(q,t)=\frac{(t-n)_+ +q\min(t,2n-t)}{n}.$$
Count the inspected positions on each side. The slope in $q$ vanishes at both endpoints. For old and new forecasters with the same $t$ and improvement at least $\Delta$, the increase in proof success is at least $\Delta\min(t,2n-t)/n$. If $t$ changes, compare the two full expressions. This conversion from a forecast to a verified event is a separate theorem, not a type cast.
* **Selection.** Suppose a selector partitions histories into records $s$. A bound valid conditionally on each reached record can be integrated using its actual probability. Marginal bounds measured before selection need not survive it. On two equiprobable worlds, policies succeeding respectively on just the first and just the second both have accuracy half. A selector choosing the wrong policy in each world attains zero. Use the comparator conditional on the same records only when its access rights and costs allow it.

## 2. Sharp aggregation when the bottleneck is unknown

Suppose on one law the input and output of a change share a pre-intervention partition into $k$ cells of masses $w_s>0$. Let conditional old success $x_s$ satisfy $0\le x_s\le1$ and only its aggregate $a=\sum_s w_s x_s$ be known. The conditional certificates are $y_s\ge[r_s x_s-e_s]_+$ with $r_s>0$ and $e_s\ge0$. Post-change success cannot exceed one.

**Theorem.** Put $u_s=\min(1,(1+e_s)/r_s)$, $b_s=\min(u_s,e_s/r_s)$, and $D=(a-\sum_s w_s b_s)_+$. If $a>\sum_s w_s u_s$ the record is inconsistent. Otherwise the sharp guaranteed aggregate is the following quantity. Sort cells by increasing $r_s$. Allocate $D$ units in that order, up to capacity $w_s(u_s-b_s)$ in each cell. With allocations $d_s$ the lower bound is $\sum_s r_s d_s$.

**Proof.** In cell $s$ no compatible $x_s$ exceeds $u_s$. The first $w_s b_s$ of old success carries zero guaranteed new mass. Each further unit costs $r_s$ in the minimization. Fill all free capacity first, or stop there if it suffices. If a positive amount is placed in a higher-price cell while a lower-price cell has room, transferring the smaller of the two available amounts never raises the objective. Repeating yields the stated order. The resulting $x_s$ and minimal $y_s$ can be realized by conditional Bernoulli successes with these probabilities. Thus no larger lower bound follows from these numerical premises alone. Additional couplings or knowledge of the checker can strengthen it. ∎

**Consequence.** An average likelihood factor is unsafe. With equal masses, factors $1/2,2$, no errors and aggregate old success $1/2$, the first cell can hold all old successes. The new guarantee is $1/4$ despite mean factor $5/4$. The certificate check uses $O(k\log k)$ comparisons. Producing the cell masses and conditional inequalities may cost much more.

## 3. The decision that HORIZON may make

A lower bound for the proposed policy and a feasible baseline score do not generally certify a frontier improvement. The reference needs an **upper** bound. Record one of the following conclusions.

|Conclusion|Required evidence|
|---|---|
|Valid witness|Checked decoded proof on the original statement|
|Benefit over a named policy|Positive signed comparison or a lower bound above its upper bound at comparable cost|
|System frontier expansion|One affordable policy and a strict separating direction against the whole declared reference|
|Model-dependent expansion|The same test with model-only, external-only and admitted routing competitors included|
|Inconclusive|Missing premise, overlapping bounds or an unattainable comparison|

These are justified claims, not a total ordering. One verified result alone gives no distributional advantage. A theoretical distributional advantage does not certify a particular output.
