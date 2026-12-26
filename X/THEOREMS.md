# Constructing a rendering by likelihood domination

## 1. From MIAT 0.9 to a solution-free target

Fix one public statement $x$, frozen autoregressive model $M$, aligned finite output tree and acceptance set $A_x$. The decoder, verifier, task data and horizon stay fixed. Let $P$ and $Q$ denote its output laws before and after a semantics-preserving rendering. For now assume positive token probabilities on the same support. Let $L_x$ be a publicly proved necessary condition on valid strings, so $A_x\subseteq L_x$. An operator may read the statement and a certified response specification of the model. It receives no successful output, continuation value, sampling trace or verifier answer.

**Lemma 1.** For $P(A_x)>0$,
$$
\frac{Q(A_x)}{P(A_x)}
=\mathbb E_P\left[\exp\left(\sum_{hz\preceq Y}\log\frac{Q_h(z)}{P_h(z)}\right)\,\middle|\,Y\in A_x\right].
$$
Here $hz\preceq Y$ ranges over the nonempty prefixes, each with its parent $h$. Consequently the largest simultaneous factor guaranteed for every nonempty acceptance subset of $L_x$ is
$$
\exp\min_{y\in L_x}\sum_{hz\preceq y}\log\frac{Q_h(z)}{P_h(z)} .
$$

**Proof.** The chain rule makes the exponential the likelihood ratio of one string. Sum over accepted strings and divide. A weighted average is at least its minimum. A singleton attaining that minimum proves sharpness. ∎

This is the same change of success probability as [IX's prefix identity](../IX/GEOMETRY.md), expressed multiplicatively. Computing the minimum on the exact proof language could be as hard as finding a proof. The construction below eliminates the strings themselves from the optimization. The singleton converse is relative to knowledge of the envelope. A particular verifier may allow a gain even if this test fails.

## 2. A public invariant and a model contract

The input contains an unordered declaration of $m$ distinct stable labels. Let $\pi(j)$ be the slot containing label $j$, with original layout $\pi_0$. Permuting the declaration changes no reference in the body. The output consists of $T=km$ label tokens, $k\ge1$. Every successful output uses every label exactly $k$ times. It may have to satisfy much stronger constraints. The constructor need only prove this multiplicity condition. The labels and output alphabet stay fixed. Slots must have equal token cost, or a separate feasibility proof is required.

For every output history $h$ assume the unnormalized next-token weights in layout $\pi$ can be written
$$
w^\pi_h(j)=a_j\,g_{\pi(j)}\,u_h(j),\qquad
0<l_j\le u_h(j)\le r_j .
\tag{1}
$$
The positive $a_j$ are label weights and $g_s$ are slot weights. The remaining contextual score $u_h(j)$ may depend on the full statement and generated prefix, with arbitrary interactions across time. It must be identical across layouts at the **same** prefix. Common positive factors per prefix and layout do not matter. Assume known bounds and weights from the model specification, with rational values for exact finite arithmetic. Only the bounds are needed, never the actual $u_h$. This is a substantive restriction on the response to reordering. An ordinary transformer is not presumed to have it. Section 4 relaxes it.

**Theorem 2 (exact robust construction).** Define for a positive vector $u$ in the given box
$$
Z_\pi(u)=\sum_j a_j g_{\pi(j)}u_j,\qquad
\rho(\pi)=\min_{l\le u\le r}\frac{Z_{\pi_0}(u)}{Z_\pi(u)} .
$$
Every valid string gains a likelihood factor at least $\rho(\pi)^T$. This bound is exact in the worst case over all contextual kernels satisfying (1), for **any fixed nonempty** $A_x$ with the stated multiplicities. For any desired step factor $s>0$, form the matrix
$$
C_{jt}(s)=a_j\min\{l_j(g_{\pi_0(j)}-s g_t),\ r_j(g_{\pi_0(j)}-s g_t)\}.
$$
A layout guaranteeing step factor at least $s$ exists iff
$$\max_\pi\sum_j C_{j,\pi(j)}(s)\ge0.$$
For strict improvement use $s=1$ and strict positivity. A single maximum-weight assignment then constructs a qualifying $x'$ whenever one exists in this robust class. No precision search is needed for the strict decision.

**Proof.** For a string $y$ with the specified counts, its ratio of unnormalized products contains
$$
\prod_{i=1}^T \frac{g_{\pi(y_i)}}{g_{\pi_0(y_i)}}
=\left(\frac{\prod_t g_t}{\prod_t g_t}\right)^k=1 .
$$
The common contextual and label factors cancel at identical prefixes. Thus its likelihood ratio is exactly the product of the $T$ original-to-new normalizer ratios, each at least $\rho(\pi)$. A minimizing $u^*$ exists by compactness. Set $u_h=u^*$ at every history and in every layout. Every balanced string now has ratio exactly $\rho(\pi)^T$, proving sharpness even when the actual acceptance subset is fixed.

Positivity of the denominator makes $\rho(\pi)\ge s$ equivalent to $\min_u[Z_{\pi_0}(u)-sZ_\pi(u)]\ge0$. For fixed $\pi$ each coordinate occurs once. The minimum is attained at the indicated endpoint independently for each coordinate, and equals the sum of the selected matrix entries. Maximizing over layouts proves the test, including its strict form by compactness. ∎

**Explicit margin.** If the selected sum at one equals $D>0$, set $U_\pi=\sum_j a_j g_{\pi(j)}r_j$. Then $\rho(\pi)\ge1+D/U_\pi$ because the normalizer difference is at least $D$ and the new denominator at most $U_\pi$. Hence
$$
Q(A_x)-P(A_x)\ \ge\
\left[(1+D/U_\pi)^T-1\right]P(A_x).
$$
The sign needs no estimate of $P(A_x)$ beyond positivity. A lower bound on the absolute gain does. The assignment maximizing $D$ need not maximize the ratio. The threshold test is monotone in $s$, so bisection between the minimum and maximum slot-weight ratios brackets the optimal robust ratio to any prescribed tolerance. This is optional.

## 3. A cheaper exact strict-improvement test

When every permutation is legal there is a simpler characterization. Write $L_j=a_j l_j$ and $U_j=a_j r_j$.

**Theorem 3 (one swap suffices).** Under (1) a deterministic robust strict improvement exists iff some labels $i,j$ satisfy
$$g_{\pi_0(i)}>g_{\pi_0(j)}\quad\text{and}\quad L_i>U_j.$$
Swapping just these two declarations suffices. If no such pair exists, one admissible constant contextual kernel makes the original layout optimal against **all** layouts simultaneously, including randomized mixtures chosen without observing that kernel.

**Proof.** For the indicated swap the original minus new normalizer is
$(g_{\pi_0(i)}-g_{\pi_0(j)})(a_i u_i-a_j u_j)$, uniformly positive. Conversely group labels by decreasing original slot weight. Within each group assign each label $j$ an effective weight $b_j$ equal to the maximum of $L_j$ and all lower endpoints in strictly earlier groups, using $L_j$ for the first group. Absence of the pair ensures $b_j\le U_j$. Every effective weight in an earlier group is at most every weight in a later group. Choose $u_h(j)=b_j/a_j$ everywhere. The original layout pairs large slot weights with small effective weights. This minimizes the sum of products, since swapping any pair ordered in the same strict direction decreases the sum by the product of their positive differences, and successive sorting reaches reverse order. Ties do not affect the sum. The original normalizer is therefore minimal and the balanced likelihood ratio for every alternative is at most one. Averaging preserves the inequality. ∎

Sorting the slot groups and maintaining the largest lower endpoint of preceding groups finds a witness in $O(m\log m)$ comparisons, or linear time if the order is supplied. Process a whole tie group before updating the maximum. This characterization is stronger than testing whether a favorite permutation helps. It distinguishes insufficient public evidence from a missed opportunity within the box model.

## 4. When changing the prompt changes contextual reasoning

Suppose the actual transformed logits equal the log weights from (1) plus $\delta_h(j)$, while the original is represented exactly. Per-prefix additive constants are immaterial. If the certified span of $\delta_h$ at depth $i-1$ is at most $\epsilon_i$ on prefixes of $L_x$, then
$$
\log\frac{Q(A_x)}{P(A_x)}
\ge T\log\rho(\pi)-\sum_{i=1}^T\epsilon_i .
$$
Indeed the extra token factor is $e^{\delta_h(j)}/\mathbb E_{\widehat Q_h}e^{\delta_h}$ for the ideal transformed law $\widehat Q$. Its log is at least the minimum minus maximum displacement. Sum along each candidate string and apply Lemma 1. Thus a strict positive remainder certifies gain. A span known only on sampled histories gives no such guarantee.

**Sharper exact box test.** Suppose each displacement span is bounded by the same $\epsilon$ and the original contextual box remains valid. Put $B_j=a_jg_{\pi(j)}$ and $A_j=a_jg_{\pi_0(j)}$. For token $z$ define
$$
s_z=\min_{l\le u\le r}
\frac{\sum_j A_j u_j}{B_z u_z+e^\epsilon\sum_{j\ne z} B_j u_j}.
$$
Every balanced string gains at least $\prod_z s_z^k$. To see this, divide the perturbed denominator by $e^{\delta_h(z)}$ and bound all competing displacements by $\epsilon$. The slot factors still cancel across a balanced word. Each $s_z$ can be bracketed by the same endpoint test for a linear difference used in Theorem 2, now without assignment. The bound is sharp for an adversary choosing one accepted balanced word. Along that word choose the minimizing vector for its next token and give every competitor displacement $\epsilon$ above that token. Prefixes on one word are distinct, so the choices are consistent. Sharpness for an arbitrary fixed multiword verifier is not asserted. This refinement can certify a chosen layout even when the crude span penalty fails.

## 5. Beyond uniform multiplicities

For a public set of possible count vectors $\mathcal C$, the same proof gives the sufficient margin
$$T\log\rho(\pi)+\min_{c\in\mathcal C}\sum_j c_j\log[g_{\pi(j)}/g_{\pi_0(j)}]-\sum_i\epsilon_i>0.$$
For a supplied polytope containing those counts, minimizing over it gives a conservative linear bound. No claim is made that finding the best permutation under general counts remains a linear assignment. When the envelope admits every token word, no strict all-word likelihood increase is possible because probabilities sum to one.
