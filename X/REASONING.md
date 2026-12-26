# A strict gain when every output already has the right form

## 1. A public obstruction instead of a solution

Use a public task in which every allowed output is a permutation of $m\ge3$ names. The same decoder on both sides samples an unused name at each step by softmax on the remaining names. The task has additional mathematical conditions. Assume one can certify that no valid permutation begins with a specific name $b$. For example, the statement may require a particular precedence $a\prec b$. The certificate is one stated dependency. Finding a valid first name, let alone a completed order, is unnecessary. A local veto may leave all but one of the other choices wrong.

The two prompts differ only by a permutation of an unordered declaration. At the first token let $p=P_\varnothing(b)>0$. Write $d_j$ for the initial logit difference after minus before, including temperature. Suppose
$$
d_j\in[c,c+w]\quad(j\ne b),\qquad d_b\le c-g,\qquad w\ge0,\quad g>0 .
$$
Let $E$ bound the sum of the remaining per-depth logit displacement spans on still-possible prefixes. One may instead take any certified bound on the total adverse log likelihood from the suffix. These are model-response assumptions with no continuation values.

**Theorem 4 (veto certificate).** If $P(A)>0$ and
$$
(1-p)e^w+p e^{-g}<e^{-E},
$$
the rendering strictly improves mathematical success. More precisely
$$
\frac{Q(A)}{P(A)}\ \ge\
\frac{e^{-E}}{(1-p)e^w+p e^{-g}} .
$$
The same result holds for an entire certified forbidden set of initial tokens of mass $p$ with the stated displacement bound on each of them.

**Proof.** At any admissible first token the likelihood ratio is $e^{d_j}/\mathbb E_{P_\varnothing}e^d$. Bound its numerator below by $e^c$ and split the denominator by the veto. Each remaining log likelihood ratio is bounded below by minus its local displacement span as in Theorem 2's perturbation analysis. The product lower bound holds on every valid output, proving the result by Lemma 1. ∎

The inequality is sufficient. A large apparent improvement in the first step can be undone by distortion later. If actual first-token logits are available the exact initial lower bound is the minimum ratio on the nonvetoed names, including names that may also prove impossible. One initial prefill of each prompt, if required for that calculation, must be affordable. A certified lower bound on $p$ suffices because the denominator decreases with $p$.

## 2. Constructing the prompt without probing the model

Here is a fixed family where the conditions follow from positional structure and the statement itself. Assume the declaration gives a first-token additive logit contribution $\alpha_s$ to the label occupying slot $s$, where $\alpha_1>\cdots>\alpha_m$. Other first-token scores are independent of declaration order. Later relative logits at the same prefix are invariant to declaration order. A positional branch used only at generation start realizes this contract. Throughout, the generation algorithm, weights and output constraints remain unchanged.

**Candidate construction and certified prefix case.** Find the earliest slot $i$ containing a name with a public veto and move it to the end, shifting the intervening names one place earlier. For a vetoed name already first and equally spaced slot logits $\alpha_s=\alpha_1-(s-1)\delta$ with $\delta>0$, every other label gains $\delta$ and the vetoed name loses $(m-1)\delta$. Consequently
$$
Q(A)=\frac{P(A)}{1-p+p e^{-m\delta}}>P(A).
$$
In this special case the formula is exact because every valid word receives the same first-token ratio and its suffix probabilities are identical. The same proof works if an entire vetoed prefix block moves to the end, with $p$ its total mass. For block size $r$, the other tokens gain $r\delta$ and each vetoed token loses $(m-r)\delta$, again a difference of $m\delta$.

**Important restriction.** If $i>1$, earlier names do not move. They can lose probability after normalization. The general move is a candidate only. For such a layout certify it by Theorem 4 or the exact initial-ratio check before accepting. There is no universal strict guarantee for it. For instance, with three slots of bonuses $(2,1,0)$, equal content logits, a veto at slot two and only the first slot able to start a valid word, the total normalizer is invariant under permutation and the successful first probability stays unchanged. The unconditional operator on this model family is therefore the prefix-block rotation on statements with a certified nonempty proper vetoed prefix. Outside that domain it abstains unless another certificate holds.

**Realizability.** On a bounded context the positional head of [Construction](CONSTRUCTION.md) can produce any prescribed strictly decreasing slot bonuses up to a common constant. Choose $D$ making every $\alpha_s+D>0$, set $\kappa_s=\log(\alpha_s+D)$ and scale the head by $\sum_s(\alpha_s+D)$. To gate its contribution to the first prediction, let $t$ be a fixed positional indicator of generation start, and let $v$ be one nonnegative scaled head coordinate bounded by $H$. The fixed ReLU expression $(v-H(1-t))_+$ equals $v$ at start and zero later. Keep the body and prefix computation separate as before. This is an existence proof for a frozen causal model family. No such head is added by the operator.

**Cost.** If a single precedence edge is the certificate, locating it and checking the initial label requires at most a statement scan. Rotating fixed-width declarations is linear in the number of moved tokens. A longer vetoed block needs one checked obstruction per label. For a precedence list, indexing incoming edges costs linear work in the number of vertices and edges. No feasibility oracle, logits, test-time search or model update is required for the exact geometric-slot case. The budget test of [Construction](CONSTRUCTION.md) still applies.

## 3. What intellectual work remains?

Suppose the mathematical task is a linear extension of a partial order with at least two comparable elements. Every output is syntactically a permutation. By existence of a linear extension and positive softmax support, $P(A)>0$. If the first declared name has a stated predecessor, the prefix rotation strictly improves the chance of a correct extension without identifying an extension or even selecting a permitted first move. Thus the gain survives a decoder already enforcing the entire permutation format.

This construction does not learn which of the surviving first moves is best. In the exact single-veto case, conditioning on avoiding the veto leaves the law of the rest of the response unchanged. The entire improvement is explained by removing probability from a certified dead branch. A conventional decoder allowed to zero out that branch could do better. That would be a different intervention. The theorem addresses a change of statement alone.

## 4. Combining local obstructions without a continuation oracle

Assume $P,Q$ use the same finite tree. At a node $h$ reached by a potentially successful path, let $B_h$ be certified dead children, and let $r_h>0$ be a lower bound on $Q_h(j)/P_h(j)$ for every other child. Then the worst-case product of these bounds along a surviving path certifies the multiplicative gain by Lemma 1. One need not enumerate surviving paths if the public proof supplies a potential $\phi$ satisfying
$$
\log r_h\ge\phi(h)-\phi(hj)
$$
for every nonvetoed transition, with $\phi\le0$ at surviving terminal nodes. Summing gives $\log(Q(A)/P(A))\ge\phi(\varnothing)$. A positive initial potential suffices. A depth-only bound is obtained by taking $\phi(h)$ to be the sum of remaining per-depth lower bounds. The first-token construction uses the positive initial log ratio and a negative reserve $-E$ for the rest.

For a supplied finite acyclic abstraction with $v$ vertices and $e$ edges whose labels lower-bound all represented log ratios, the greatest such potential on states with terminal reachability equals minimum remaining path weight. Assign terminals zero and take the minimum of edge weight plus successor value in reverse order. Induction gives feasibility and shows every feasible potential is bounded above by that minimum. This costs $O(v+e)$ arithmetic operations **after** constructing and verifying the abstraction. The abstraction may admit spurious paths and reject a useful transformation. Building it by expanding the full generation tree would reintroduce the original obstacle. The explicit prefix construction needs only a first-step bound and a suffix reserve.

## 5. Optimal construction for arbitrary slot bonuses

The prefix restriction can be removed if one knows the initial token law and slot multipliers. Suppose suffixes are invariant, $g_t=e^{\alpha_t}>0$, $p_j=P_\varnothing(j)>0$ and $G$ is the nonempty set of all names not publicly vetoed. Assume each such name has a completion in the relaxed grammar. Write $d_{jt}=g_t/g_{\pi_0(j)}$. For a candidate permutation define
$$
H(\pi)=\frac{\min_{j\in G}d_{j,\pi(j)}}{\sum_j p_j d_{j,\pi(j)}} .
$$
This is the sharp worst-case gain factor over all nonempty acceptance subsets that avoid vetoes. The denominator is the normalizer change and all suffix ratios equal one. The least-favored legal first token can be singled out by an acceptance subset, proving sharpness.

**Theorem 5.** For each distinct threshold $s$ among the $d_{jt}$ with $j\in G$, disallow assignments having $d_{jt}<s$ for such $j$. Let $C(s)$ be the minimum sum of costs $p_jd_{jt}$ over the remaining perfect assignments, infinite if impossible. Then
$$\max_\pi H(\pi)=\max_s s/C(s).$$
Indeed each minimizing assignment has factor at least $s/C(s)$. Conversely taking the threshold equal to a maximizing permutation's minimum displacement factor makes that permutation feasible, and $C(s)$ cannot exceed its cost. Both inequalities follow. ∎

This constructs an optimal reordering for the declared uncertainty class, even when no certified dead name begins the list. The identity ensures a factor of at least one. At most $m^2$ assignments of cubic cost give $O(m^5)$ arithmetic work and $O(m^2)$ working entries if processed sequentially. Reading initial probabilities may require a charged prefill. With imprecise values, verify the winning layout with outward bounds before relying on strict positivity. A suffix penalty independent of layout multiplies every certified factor by $e^{-E}$. A layout-dependent penalty requires recomputing the comparison. The work is justified only if it fits the budget. The direct prefix rotation avoids this planning cost on its smaller domain.
