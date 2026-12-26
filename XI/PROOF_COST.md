# When anticipation eliminates deliberation

## Theorem 2 · A complete proof after a fallible prediction

In the [array family](TRANSFORMER.md) require a positive checked position. A conventional proof policy with no side information inspects distinct positions until it finds the marked one. Assume a balanced law over inventories, meaning $\mathbb E[j/k]=1/2$, or a fair original prediction whose side is used first. A single policy based only on the original predicted bit has no information on the side in the large-bias greedy regime. For this comparator the marked position is uniform among $2n$ positions. If the comparator also sees the score and layout its information differs. This stronger case is treated below.

Let $\gamma$ be the true probability of the predicted side conditional on the selector's record, with uniform position within each side. Search the predicted side first and the other if needed. Let $C_I$ include the entire cost of producing and processing the prediction, $C_0$ the conventional setup cost, and $V$ a common remaining certificate cost. Then the exact conditional expected costs for this order and the uniform uninformed reference are
$$
C_{\rm guided}=C_I+V+c[(n+1)/2+n(1-\gamma)],\qquad
C_{\rm blind}=C_0+V+c(2n+1)/2.
$$
The guided order is optimal for its record when $\gamma\ge1/2$. Its expected total is lower precisely when
$$ C_I-C_0<cn(\gamma-1/2). \tag{1}$$
For varying records average both sides. If the forecast is below half invert the side for scheduling and replace $\gamma$ by $1-\gamma$.

**Proof.** Before the unique hit the replies are all zero. Fixing random coins gives an ordering on this all-negative path. Repeating positions cannot help. For probabilities $p_i$ the expected number inspected is $\sum_i p_i\,\mathrm{rank}(i)$. Swapping a less probable earlier entry with a more probable later one reduces this sum by their probability difference times their rank distance. Thus decreasing probability is optimal even for adaptive randomized search. Each position in the predicted side has probability $\gamma/n$ and each opposite one $(1-\gamma)/n$. The mean rank within either side is $(n+1)/2$, with an extra $n$ for the second. Uniform ranks average $(2n+1)/2$. Subtracting gives (1). ∎

For the neutral greedy rendering the conditional gain in checks over the original randomized side order is $n|j/k-1/2|$. The model prefill and one output token may be common to both arms, but a comparison with direct conventional search must charge the **full** prediction cost. The advance can be positive without any logical shortcut in the final certificate. It eliminates failed inspections in expectation. Both procedures may still require $2n$ checks. If $C_I>C_0$ there is no worst-case total-cost improvement in this family.

## Hard budgets, distinct from expected work

At fixed inspection cap $t\in[0,2n]$ integral and $\gamma\ge1/2$, the optimal conditional probability of obtaining a certificate is
$$
S_\gamma(t)=\gamma\frac{\min(t,n)}n+
 (1-\gamma)\frac{\max(0,t-n)}n .
$$
Indeed the $t$ most probable entries carry exactly this mass. The blind reference gives $t/(2n)$. At a total budget $B$, use $t_i=\min(2n,\max(0,\lfloor(B-C_i-V)/c\rfloor))$ separately for each setup. A strict improvement requires $S_\gamma(t_I)>t_0/(2n)$ conditional on the specified record versus the uniform reference curve, or the corresponding average for a population comparison. The uniform reference is evaluated under its own information law. For equal inspection caps the difference is $(\gamma-1/2)\min(t,2n-t)/n$. The benefit vanishes at both endpoints. At $t=n$ it is exactly the excess accuracy. When both methods have budget to finish every proof, only cost remains to distinguish them.

## Stronger conventional controls

If a conventional controller can read the inventory and price its own count at $C_{\rm count}$, it achieves the same $q_j$ and the same optimal ordering. With that setup the guided procedure saves work over counting iff $C_I<C_{\rm count}$ for identical downstream charges. If counting and blind search are both available, it must beat the cheaper *ex ante* strategy. A controller that chooses adaptively while reading public signs may be stronger still. There is no lower bound here against all such programs.

A controller with the untransformed logit, known nuisance and arithmetic access can subtract $B$ directly to recover the same score without changing the prompt. Hence this example does not demonstrate an improved optimum against every legal decoder. If the original model had already been called and logits are exposed, subtraction can be preferable. An external solver allowed to sum the labels can even dispense with the model. This is precisely the attribution control required by [IX](../IX/GEOMETRY.md).

One can guarantee lower expected cost against the direct uniform-order baseline for the specified family without the model knowing the truth. Since odd $k$ implies $q_j-1/2\ge1/(2k)$, the sufficient inequality $C_I-C_0<cn/(2k)$ holds uniformly in inventory strength for the comparison to the random order. This is conditional on real costs and a certified bias regime. It is not a claim about inference prices in a particular deployment.

## Beyond equal-price inspection

For mutually exclusive possible witnesses with one certainly present, let checking candidate $i$ cost $c_i>0$ with prior probability $p_i$. With no side feedback on failure except exclusion and no shared work, an optimal order is decreasing $p_i/c_i$. In two adjacent positions $i,j$, doing $i$ first rather than $j$ first changes expected work by $p_j c_i-p_i c_j$, since all other outcomes pay equal totals. Repeated swaps prove optimality. Thus greater confidence in a side alone cannot justify exhausting it first when costs differ.

For two exhaustive proof procedures, suppose a correct first choice costs $s_+$ or $s_-$ according to truth, and an incorrect first choice wastes $f_+$ or $f_-$ according to the attempted direction before the correct procedure runs unchanged. With posterior $p=\Pr(Y=+1\mid S)$, trying positive first adds $(1-p)f_+$ and negative first adds $pf_-$ to the common expected successful proof cost. Choose positive first iff $p\ge f_+/(f_++f_-)$ for positive failure costs. If a wrong search does not terminate or has unbounded cost, this prescription has no such guarantee. If partial lemmas are shared, use joint continuation costs instead of the additive formula.

**Counterexample to accuracy as a cost law.** Suppose a proof is mandated to inspect every entry and every test costs the same regardless of order. Then even perfect initial truth prediction removes zero required tests. Any positive anticipation cost worsens total work. The proof system and opportunities for early stopping determine the value of intuition.

## Theorem 3 · Exact price of reading a clue under adaptive proof search

Strengthen the comparison. In this section only, draw the $k$ signed inventory entries independently and fairly, **allowing the two unanimous inventories**. Keep odd $k$ and the same hidden-source rule. Use $b>\alpha k$ for dominance of the nuisance in this enlarged population. The conventional controller can inspect any inventory sign at cost $d>0$, any array position at cost $c>0$, and interleave these operations in any adaptive order. All arithmetic and planning are free to this controller. Its only observations are inspected signs and checked entries. The array promise, certificate and law are known. Ignore common setup and final verification.

**Claim.** Direct search without reading any signs is optimal among all such controllers if and only if
$$d\ge\frac{cn}{2k}.$$
For smaller prices the recurrence below gives the exact optimum, including adaptive stopping.

**Proof.** With $t$ signs read, let $s$ be their sum, and let $a,b'$ be remaining array counts. Before accounting for negative array checks the conditional side probability is $p=(1+s/k)/2$, since all unseen signs have mean zero. Work with *unnormalized* remaining probability
$$w=(pa+(1-p)b')/n.$$
For a fixed observed history, the remaining mass of each positive-side position is $p/n$ and each negative-side position $(1-p)/n$, before dividing by $w$. This follows by fixing the observations and the controller coins. All past array replies are negative, hence impose only deletion of the tested positions. Although a negative answer can change the conditional distribution of unread signs, the unnormalized recursion accounts for exactly that change.

Let $F(a,b',t,s)$ be optimal remaining expected cost multiplied by $w$. Set it to zero for zero mass. Take the minimum of the following feasible expressions, suppressing terms with an exhausted resource.

* Inspect a positive-side position, paying $cw+F(a-1,b',t,s)$.
* Inspect a negative-side position, paying $cw+F(a,b'-1,t,s)$.
* Read a sign, paying $dw+\tfrac12\sum_{\xi=\pm1}F(a,b',t+1,s+\xi)$.

For a sign outcome $\xi$ the conditional transition probability is $w_\xi/(2w)$ by Bayes' rule, where $w_\xi$ is the new mass. This explains the half weights after normalization cancels. A hit terminates. Symmetry within each class makes the menu exhaustive. Repeated reads can be deleted. Backward induction on remaining entries and signs proves the recurrence for deterministic and randomized controllers.

If no signs are read from this state onward, optimal unnormalized work is
$$
F_0=\frac c n\left[p\,a(a+1)/2+(1-p)b'(b'+1)/2+ab'\min(p,1-p)\right].
$$
This follows by ordering the positions by their individual probabilities. The final term counts the lower-probability group's delay. The first two terms are affine in $s$. The only bend in the third is at zero. A single sign followed by no further sign reads saves, before paying for it,
$$F_0-\tfrac12\sum_{\xi=\pm1}F_{0,\xi}
=\frac{cab'}{2kn}\,1_{\{s=0\}}.$$
Indeed $\min(p,1-p)=(1-|s|/k)/2$ and $s$ is integral. At a tie $w=(a+b')/(2n)$, so the saving per unit surviving mass is $cab'/(k(a+b'))\le cn/(2k)$ since $a,b'\le n$. Away from ties it is zero. If $d$ is at least the claimed threshold, inserting the sign action cannot improve $F_0$ in any state. Since $F_0$ already solves the other two choices, induction gives $F=F_0$ everywhere. Below the threshold the initial tie with $a=b'=n$ makes one sign followed by a fixed order strictly profitable. ∎

**Strong comparison.** Let $S_k$ be the sum of all public signs. If the neutral attention pass costs $C_I$ beyond common charges, its exact expected price is
$$C_I+c(2n+1)/2-\frac{cn}{2k}\mathbb E|S_k|.$$
It beats the optimal conventional controller exactly when this is less than $F(n,n,0,0)$. In the high-price regime the condition simplifies to $C_I<cn\,\mathbb E|S_k|/(2k)$. This formula prices a possible bulk readout interface. It is not a free grant of that interface.

**Failure under equal read prices.** If the model must itself pay at least $kd$ to read the inventory, the ordinary controller may simply inspect all signs for $kd$ and perform the same majority calculation for free. Hence no strict advantage over this entire class is possible at those prices, for any $d$. In the high-price regime the same obstruction follows from $\mathbb E|S_k|\le k$. A genuine price advantage requires a cheaper accessible summary, already paid-for states or a narrower comparator. If an equivalent cheap aggregate instruction is granted to the comparator, count it there too. This negative result is as important as the threshold.
