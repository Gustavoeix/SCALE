# Simultaneous competence and its transformation

## The accessible region

Keep the [MIAT interface](../VII/FOUNDATIONS.md). Fix a hard budget vector $B$, a weight-frozen autoregressive kernel $M$, and $d$ declared problem laws $\mu_i$. A coordinate may be one problem, but an admissible policy is uniform across the family. Let $a_i(\pi)$ be the probability of delivering a valid answer, including refusals as failures. Fix finite policy menus and allow a pre-input lottery among affordable policies, with its cost reserved. Write
$$K_H=\{z\in[0,1]^d:z\le a\text{ for some }a\in\operatorname{conv}\{a(\pi):\pi\in H\}\}.$$
This is the set of simultaneously attainable lower guarantees. Its Pareto boundary records maximal guarantees. For a common threshold $\tau$, a subset $S$ of tasks is accessible if $\tau 1_S\in K_H$. All subsets of an accessible set are accessible. Minimal inaccessible sets describe conflicts. With vectors $(1,0),(0,1)$ each task can be solved perfectly by itself, yet the pair cannot be solved above one half each. The union of per-problem optima would erase the conflict.

For a weight vector $p$ in the probability simplex let $h_H(p)=\max_\pi p\cdot a(\pi)$. For a target profile $t$ define
$$m_H(t)=\max_{a\in\operatorname{conv}a(H)}\min_i(a_i-t_i)
=\min_{p\in\Delta_d}[h_H(p)-p\cdot t].$$
The equality is finite matrix minimax applied to the entries $a_i(\pi)-t_i$. Thus $m_H(t)\ge0$ iff the target is attainable. For $t=\tau 1_S$ the largest feasible common threshold on nonempty $S$ is $\min_{p:\operatorname{supp}p\subseteq S} h_H(p)$, by the same game restricted to those coordinates. The minimizing law is a certificate of the bottleneck. The negative part of the margin is the smallest uniform relaxation required, directly by the first formula.

## Attribution against a strong control

Let $H_M$ include the declared untransformed uses of the model, $H_E$ include admissible external computation without it, and $H_J$ include the combined uses. All pay their full costs under the same caps and access the same task data. Permit the controls to spend savings elsewhere within their specified interfaces. Include both controls in $H_J$ if bypass is free. The reference $K_0$ is the downward hull of their union after mixing. Thus $h_0=\max(h_M,h_E)$. If the control can choose **after** inspecting a problem, include those routing policies explicitly too. A pre-input lottery alone cannot emulate them.

A joint vector outside $K_0$ is a gain requiring joint access **relative to these controls**. Indeed, the margin formula gives some $p$ for which that vector exceeds both control values strictly. Conversely such a $p$ precludes domination. This is stronger than beating one baseline separately on each of two different laws. It does not imply a change inside the weights.

**Boundary transformation theorem.** For a fixed target, define $D_t(p)=[p\cdot t-h_0(p)]_+$. A new vector $v$ suffices together with the old menu exactly when
$$p\cdot v-h_0(p)\ge D_t(p)\quad\text{for every }p\text{ with }D_t(p)>0.$$
For a menu replace $p\cdot v$ by its support function. Proof follows by taking the maximum of old and new support at each $p$ and applying the margin formula. In particular improving one most adverse prior can fail. For a zero baseline and target $(1/2,1/2)$ both vertices are adverse. Adding $(1,0)$ repairs just one. ∎

**Preprocessing is not a free mixture.** A single policy producing vector $v$ supplies its own selection mechanism. The minimum amount of that policy in a pre-input mix reaching $t$ is the maximum over deficient directions of the required fraction $D_t(p)/(p\cdot v-h_0(p))$, interpreted as a supremum, provided the boundary condition holds. For an already feasible target take zero. To prove this, at fixed fraction $\alpha$ the support is $(1-\alpha)h_0+\alpha p\cdot v$. Deficient directions impose those lower bounds. Nondeficient directions can impose upper bounds when $v$ hurts. Existence of some feasible fraction follows from the theorem, because every point of the enlarged hull is dominated by one such mixture. Decreasing that feasible fraction to the supremum respects all upper bounds and retains all lower bounds. ∎

## A geometry specific to generated proofs

Fix a task $x$, finite vocabulary, horizon $T$, aligned output grammar and a fixed verifier. Pad completed outputs with a deterministic absorbing token. Compare two legal renderings of the same statement. They must use the same acceptance event on the aligned token tree. Let $P_h,Q_h$ be the frozen model's next-token laws after generated prefix $h$ under the original and transformed prompts. Write $V_P(h)$ for the chance of eventual acceptance following $P$ from $h$. Define it on every prefix by running the kernel there, even if the baseline never visits it. Let $q(h)$ be the probability of reaching $h$ under $Q$. Then
$$
v_Q(x)-v_P(x)=\sum_{|h|<T}q(h)\sum_z (Q_h(z)-P_h(z))V_P(hz). \tag{1}
$$
**Proof.** Under $Q$ telescope $V_P$ from root to leaf. The leaf value is the fixed acceptance indicator, and $V_P(h)=\sum_z P_h(z)V_P(hz)$ by conditioning. Group by prefix. ∎

Let $s_h$ be the range of $V_P(hz)$ over available tokens. Each inner sum has magnitude at most $s_h\,\mathrm{TV}(Q_h,P_h)$ by subtracting its minimum and separating positive and negative mass. Thus an operator can alter every token distribution yet leave competence unchanged if it only reallocates probability among equally productive continuations. A small early shift can matter more than a large late shift. Equation (1) is a specialization of VII's performance difference, with actual lexical continuations and unchanged acceptance. It supplies no cheap way to evaluate $V_P$.

**Sharp local bound from logits.** Suppose at a prefix $P,Q$ are softmaxes on the same support with logit displacement $d_z$ measured after temperature scaling. Set $\rho=\max d_z-\min d_z$. Then
$$\mathrm{TV}(P,Q)\le\tanh(\rho/4).$$
Indeed $L=Q/P$ has mean one under $P$ and extrema $a\le1\le b$ with $b/a=e^\rho=R$. For $R=1$ the result is immediate. Bounding the convex function $(L-1)_+$ by its endpoint chord yields $\mathrm{TV}\le(1-a)(b-1)/(b-a)$. Substituting $b=Ra$ gives $(R+1-Ra-1/a)/(R-1)$, maximized at $a=R^{-1/2}$ by arithmetic–geometric mean. This equals the stated bound. Two tokens with likelihood ratios at the endpoints and mean one attain it. ∎

**Directional mechanism.** Along the local tilt $P_t(z)\propto P(z)e^{td_z}$, differentiating the normalized finite sum gives
$$\frac{d}{dt}\mathbb E_{P_t} V_P(hZ)=\operatorname{Cov}_{P_t}(d_Z,V_P(hZ)).$$
Integrating from zero to one computes the inner term of (1). This interpolates distributions for analysis. It does not assume an available continuous prompt. Gains require alignment with productive branches in the weighted aggregate. Uniformly boosting every logit or becoming more confident in an unproductive branch cannot explain improvement.

## From local shifts to a certificate of inaccessibility

For each admissible rendering $\pi$ use the original policy with the same output cap as anchor $a^\pi$, and let
$$U_i^\pi=\mathbb E_{x\sim\mu_i}\sum_{|h|<T} q^\pi(h)s_h\tanh(\rho_h^\pi/4).$$
If any prior satisfies $\max\{h_0(p),\max_\pi p\cdot(a^\pi+U^\pi)\}<p\cdot t$, the entire extended class fails the target. Indeed (1) bounds every coordinate above and mixtures cannot exceed their largest support. Conversely certified lower bounds from signed terms of (1) can replace $v$ in the boundary test as a sufficient certificate. A cheaper but looser upper bound replaces $s_h$ by one and uses the largest displacement at each depth.

For a representation that consumes context, anchor at the reduced feasible horizon. If the original had more generation room, subtract the difference between its full and reduced values before attributing net gain. A different verifier, changed output parser, extra search calls or access to target-specific advice changes the experiment. A hard token mask can change support. Equation (1) survives on a common padded tree with defined continuations, while the finite-logit bound may become vacuous.

If an operator also changes decoding of a fixed raw string, write acceptance as $A_Q,A_P$. The exact total change is $(\mathbb E_Q-\mathbb E_P)A_P+\mathbb E_Q(A_Q-A_P)$. Only the first term measures redistribution under the old decoder. Reversing the order gives a different allocation in the presence of interaction. A causal attribution therefore requires a declared intervention order and the external-only control.
