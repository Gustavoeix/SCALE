# MIAT · Intuition before certification

## The object and its quantifiers

Let $X$ be a mathematical statement with determinate truth $Y\in\{-1,+1\}$ in the specified semantics. Undecided means unknown to the solver. For the constructive results both sides have checkable certificates under the stated promise. No claim about all sentences of a formal theory follows.

Fix model weights, tokenizer, two answer tokens, context, decision time and accessible information $S$. The binary operator returns $(\widehat Y,\gamma)$ before proof search. Here $\gamma$ is a declared estimate of correctness. A model softmax is a sampling law. It need not be calibrated. For a known law the calibrated forecast conditional on the available record and reported decision is
$$\gamma=\Pr(Y=\widehat Y\mid S,\widehat Y).$$
The decision can be greedy or drawn from the binary softmax. These give different claims. An uncertainty report or a decision to defer proof scheduling never counts as a successful proof.

There are three probability spaces. For one fixed statement the truth is fixed and only generation or rendering can be random. On a presentation orbit, semantic content stays fixed while irrelevant syntax varies. Across a family the mathematical content also varies. Conditioning on the complete statement would give zero truth entropy under ordinary mathematical semantics. Uncertainty here is relative to a specified record before deliberation.

**Binary obstruction.** Let $p,q$ be the probabilities of the positive token before and after a legal rendering. The correctness change is exactly $Y(q-p)$. The two potential answers require opposite signs. Thus a single signed probability change cannot strictly improve both compatible truths when the constructor's available data leave them indistinguishable and the pair $(p,q)$ is the same in both. More strongly, if a uniform procedure guarantees strict improvement on every input of a family and one can compare its two positive-token probabilities exactly, their order decides truth on the family. Indeed return positive iff $q>p$. The reduction charges transformation plus both evaluations and comparison. With probabilities accessible only by sampling or arbitrarily small gaps this need not be cheap. This is a limit on universal claims, not a prohibition on average gains.

In [SCALE X](../X/THEOREMS.md) one could raise all potentially valid string probabilities by reducing mass outside their envelope. For two exhaustive answers both still possible, the envelope is the whole alphabet. Its probabilities sum to one. A useful replacement is a *symmetric correction of presentation bias*, using no target label.

## Theorem 1 · A transformation that chooses no side

Let $S$ be a structural record and $m(S)$ a model logit difference. A nuisance layout produces logit $m(S)+B$. Conditional on $(S,Y)$, $B$ has a symmetric law about zero. A semantically equivalent neutral layout produces $m(S)$ with the same fixed kernel. The layout choice is made by structural type, without inspecting $Y$. Put $\sigma(t)=(1+e^{-t})^{-1}$.

For a fixed task with signed neutral margin $a=Ym(S)$, the exact orbit-averaged improvement in sampling accuracy is
$$
\mathbb E_B\left[
\frac{\sinh a\,(\cosh B-1)}
{2(\cosh a+1)(\cosh a+\cosh B)}
\right].
$$
It is strictly positive for $a>0$ and nonzero bias with positive probability, negative for $a<0$, zero for a tie. For greedy decisions with fair tie-breaking and $a>0$, the gain is $\Pr(YB<-a)+\Pr(YB=-a)/2$. For negative margin, reflected errors give the opposite effect.

**Proof.** Symmetry pairs $a+B$ with $a-B$. Their mean sigmoid is $1/2+\sinh(a)/(2(\cosh a+\cosh B))$ by expanding exponentials. Subtraction from the neutral sigmoid gives the formula. Greedy success is the indicator of a positive margin with half credit at zero. ∎

**Family version without a pointwise truth assumption.** Suppose $B$ is independent of $Y$ given $S$, and let $\eta(s)=\Pr(Y=+1\mid S=s)$. Write $D(m)$ for the displayed expression averaged over conditional bias with $a=m$. The gain given $S=s$ is $(2\eta(s)-1)D(m(s))$ by oddness. Thus agreement of the sign of $m$ with the more likely class, wherever bias acts, suffices for weak improvement. Strict improvement follows on any positive-mass set with strict alignment and nonzero bias, assuming no negative contributions elsewhere. The *exact* family condition is positivity of the integrated expression. Greedy neutralization is Bayes optimal under sign alignment, and strictly better if bias changes decisions on a set with nonzero posterior margin. These are model assumptions until justified. The [mathematical construction](TRANSFORMER.md) derives them from its task law.

**Approximate correction.** If the original and neutral logits deviate from their ideal values by at most $e_0,e_1$ pointwise, the sampling gain differs by at most $(e_0+e_1)/4$. This follows from $\sigma'=\sigma(1-\sigma)\le1/4$. For greedy decisions the change is at most the sum of the probabilities that the corresponding ideal absolute logits are at most their perturbation bounds. Only those decisions can change. Model-specific bounds must cover the relevant statements, not a few inspected prefixes.

## Information, compression and direct decision

For any finite record $S$, the best decision accuracy is
$$A^*(S)=\tfrac12+\mathbb E|\eta(S)-\tfrac12|.$$
Condition on $S$ and choose the more probable truth. For $Z=f(S)$, $\eta(Z)$ is the conditional mean of $\eta(S)$. The accuracy loss is the Jensen gap for absolute value. It is zero exactly when no positive-mass fiber contains posteriors strictly on both sides of $1/2$, since positive and negative parts otherwise cancel strictly. Thus the preferred sign alone preserves optimal binary accuracy. Preserving calibrated probabilities requires the posterior to be constant on each fiber, by the definition of a function of $Z$.

Let $D(S)$ be the deficit of a particular model decision relative to $A^*(S)$. If its coins are independent of truth conditional on the record, then
$$D(S)=\mathbb E\left[|2\eta(S)-1|\Pr(\widehat Y\ne y_{\rm Bayes}(S)\mid S)\right].$$
This follows by subtracting the two conditional success rates. Therefore a rendering that compresses $S$ to $Z$ improves the actual decision **exactly when**
$$D_{\rm old}(S)-D_{\rm new}(Z)>A^*(S)-A^*(Z).$$
This is the trade-off of interest. A transformation may discard information while improving the model's use of what remains. If the original decoder is already optimal on the full available record, pure compression cannot help.

For a binary truth with optimal error $e$, conditional entropy in bits satisfies $2e\le H(Y\mid S)\le h_2(e)$. At each record the entropy is the binary entropy of local error. Concavity above the chord from zero to one half proves the lower bound, and Jensen proves the upper. Low entropy alone gives no runtime bound. Exact direct truth prediction with free decoding is possible iff the truth is constant on every positive-mass fiber, equivalently $H(Y\mid S)=0$. Under a work cap the decoder must also be affordable. Direct certification is stronger. If no further input is accessible, a single emitted certificate must work for every world in each fiber. This is necessary because the output is shared and sufficient by choosing such a certificate for every fiber, subject to the cost of choosing and emitting it. A correct hunch does not satisfy that condition.
