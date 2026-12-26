# A constructive transformer example

## A conjecture with an auditable proof cost

For $n\ge2$ let $A,B$ be nonnegative integer arrays of length $n$. Exactly one of the $2n$ entries is positive. The conjecture is
$$\sum_i A_i^2>\sum_i B_i^2.$$
Write $Y=+1$ for true and $-1$ for false. A checked positive entry identifies the correct side under the trusted promise. The entries are given by an indexed evaluation interface charging $c>0$ per inspected position. A certificate must identify a positive position and include its checked value. The comparison, access rights and proof obligations stay identical before and after rendering. The promise is part of the problem, not a discovery by the model.

The public description also contains an unordered inventory of $k$ signed source labels and one distinguished record named START. Use odd $k\ge3$, with $0<j<k$ positive labels. Here is the complete mathematical law of this family. First choose any distribution of such inventories. A uniformly selected source label determines the side receiving the positive entry. Its location within that side is independently uniform. The source choice itself is hidden. The inventory is observed by **all** controllers. Conditional on it,
$$\Pr(Y=+1)=j/k,\qquad \Pr(Y=-1)=1-j/k.$$
This is a promise distribution with weak public evidence. The inventory constrains probabilities, never the truth of an individual instance. Without this law no calibration or direction of advantage is asserted. The hidden arrays are unchanged by rearranging the public records. The probabilistic law is used for analysis only.

## Frozen causal attention and a literal input transformation

Use a fixed-length prompt with three equal-length metadata slots. Exactly one contains START and the other two contain identical padding records. The input grammar gives START the same meaning in each slot. The original statement places it uniformly left or right independently of the data. The transformation exchanges it with the middle padding record. All inventory tokens, array references, statement text and output semantics stay fixed. The transformation reads the three slots, never the source signs or array entries.

A two-head causal next-token model at the prediction position can produce
$$\ell_\theta(x)=\alpha(2j-k)+B,\qquad B\in\{-b,0,b\},\qquad\alpha,b>0.$$
For a fixed prompt length $L$, one head with zero query and keys gives a uniform average over visible positions. The value of a signed label is its sign and all other values are zero. Taking $L$ to include the prediction position, a readout of $\alpha L$ gives the first term. The second head has a fixed query and positional keys with softmax weights proportional to $1,2,3$ on the metadata slots and weight one elsewhere before normalization. Only START has value one. If $Z$ is the sum of all unnormalized weights, the readout $bZ$ times this head's value minus a bias $2b$ gives $-b,0,b$ respectively. A linear projection of additive positional and token embeddings can realize these keys and values in disjoint coordinates. The two answer logits are $(0,\ell_\theta)$ for false and true. This defines a fixed attention network without an intervening normalization layer. It is an existence construction, not a structural description of a particular production transformer.

The middle slot is chosen from the positional response, not from the sign of the conjecture. For $b>\alpha(k-2)$, the largest magnitude possible for the structural logit is below the bias. Original greedy accuracy is $1/2$ averaged over the two layouts, conditional on each inventory. Neutral greedy accuracy is
$$q_j=\max(j,k-j)/k>1/2.$$
Indeed the original decision follows the independent slot, while the transformed decision follows the more frequent sign. For stochastic decoding, the signed conditional gain is strictly positive for every allowed $j$ and every $b>0$ by Theorem 1. This construction corrects a readout error with the same prefill length, one prediction and no array inspections. Some individual original statements already favored the correct decision and become worse. There is no universal pointwise guarantee.

## Confidence without proof

For the neutral greedy decision use $\gamma=q_j$. The signed count is recovered from the neutral logit by dividing by the known $\alpha$. Thus
$$\gamma=\tfrac12+\frac{|\ell_\theta(\Phi(x))|}{2\alpha k}.$$
For a sampled sign $y$ the conditional probability of correctness is $1/2+y\ell_\theta(\Phi(x))/(2\alpha k)$, which can be below one half. This uses the disclosed family law and access to the score. Alternatively the public labels can be counted at cost $O(k)$, making the model redundant for prediction. If only a token is available, no per-inventory confidence is inferred from it alone. Costs of accessing the score or independently counting the inventory belong to the anticipation budget.

The count $j$ is a sufficient summary for truth under the given law, as each inventory of that count has the same posterior. It needs at most $\lceil\log_2(k-1)\rceil$ bits with fixed $k$. A one-bit majority summary preserves the greedy choice. If two different majority strengths occur with the same winning side, that bit loses calibration information. The entropy of the hidden index given the inventory is $h_2(j/k)+\log_2 n$ bits at that inventory, since its within-side position remains uniform. Even perfect knowledge of the sign would leave $\log_2 n$ bits of location uncertainty.

## Generalizing past the example

A fixed network with several purely positional heads can have a projected nuisance contribution $B_s=\sum_r w_r p_{rs}+b_0$ for sentinel slot $s$. Suppose the content score is unchanged under all legal sentinel moves. If the original slot law has symmetric bias independent of truth given the content, any legal slot with zero contribution implements Theorem 1. A finite scan over $s$ and heads costs $O(\#\text{slots}\times\#\text{heads})$ scalar operations given the certified projections, and can be precomputed for a fixed template. When no exact zero exists, the closest slot has residual magnitude $\min_s|B_s|$. The perturbation bound in Theorem 1 supplies a sufficient margin. Choosing the smallest absolute bias need not improve each individual statement.

For an actual transformer, residual streams, attention interactions, relative positions and normalization can break the decomposition. A sufficient analytical alternative is a bound on the final hidden state. If $w$ is the true-minus-false output row, $h$ the actual final state and $\bar h$ the state in a certified separated model, then $|\ell-\bar\ell|\le\|w\|_*\|h-\bar h\|$ for a common readout bias, by duality. If layer $i$ is $L_i$-Lipschitz on the relevant states and has a one-step discrepancy at most $\delta_i$ from the reference at its reference input, the final discrepancy is bounded by
$$e_0\prod_{i=1}^D L_i+\sum_{i=1}^D\delta_i\prod_{j=i+1}^D L_j.$$
The triangle inequality gives $e_i\le L_i e_{i-1}+\delta_i$ and substitution proves the formula. A loose bound proves nothing. Obtaining a useful certificate for a pretrained model is open.

The same argument extends beyond two answer tokens when the parser partitions outputs into two exhaustive classes. The difference of the log total masses is a binary logit. For one-step tokens grouped into two sets it equals the difference of their log-sum-exp scores by cancellation of the common softmax denominator. For long responses computing the exact class masses may already require solving the continuation problem of IX. The efficient construction requires an accessible early decision readout.
