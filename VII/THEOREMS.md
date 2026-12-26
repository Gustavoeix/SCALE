# Amplification and the cost of guidance

Throughout, the task alphabet $X$ and policy menus are finite and nonempty. Feasibility is fixed independently of the prior. Payoff vectors include every charged failure. Natural logarithms are used for rates.

## 1. A distributional separation test

Let $A,D\subset[0,1]^X$ be baseline and assisted policy vectors at the same hard cap. Write $h_A(p)=\max_{a\in A}p\cdot a$ and let $\Delta$ be the probability simplex. Then
$$
\max_{p\in\Delta}(h_D(p)-h_A(p))
=\max_{d\in D}\min_{z\in\operatorname{conv}A}\max_x(d_x-z_x).
$$
Thus some distribution benefits strictly exactly when one assisted vector lacks a coordinatewise dominating baseline mixture. For a given margin $\epsilon$, each assisted vector can be matched up to $\epsilon$ on every world by its own baseline mixture iff the displayed quantity is at most $\epsilon$. The signed quantity may be negative.

**Proof.** Interchange the two maxima over $p,d$. For fixed $d$, subtracting the support function gives $\max_p\min_z p\cdot(d-z)$ over the indicated hull. Finite matrix minimax exchanges the extrema and the maximizing simplex vertex selects the largest coordinate. Compactness gives attainment. The mixture is a comparison certificate even when sampling it would itself cost resources. ∎

**Robust counterpart.** With free ex ante mixing of assisted policies,
$$\min_p(h_D(p)-h_A(p))=\min_{a\in A}\max_{z\in\operatorname{conv}D}\min_x(z_x-a_x).$$
Indeed subtraction is minimization over $a$, the minima commute, and finite minimax applied for that $a$ gives the right side. Thus uniform strict gain requires a response to each baseline, possibly different for each. For $A=\{(1,0),(0,1)\}$, $D=A\cup\{(0.6,0.6)\}$ there is strict gain at the uniform prior and none at either vertex. With the added vector $(0.5,0.5)$ instead, the gain vanishes everywhere although neither pure baseline dominates it. ∎

## 2. The guidance problem

The next result connects the two resources that are easily conflated in a claim of amplification. How much information must reach the solver, and how expensive is the chosen continuation?

A finite menu $J$ consists of deterministic, uniform continuations of the same fixed interface. Each $j$ succeeds exactly on $S_j\subseteq X$ and has a reserved nonnegative work charge $c_j$ independent of the world. Every world is covered. A reliable continuation of a stochastic system may instead use its set of sure successes. We require exact correctness. Other resources are already capped per continuation. The menu is known on both sides.

For $n$ tasks a guide sees the entire word $x^n$ and sends one index. A decoder follows a tree selected by that index. At step $i$ it chooses $j_i$ using only the index and past worlds, then runs $j_i$ on the current task. Past worlds may be revealed for free. The choice cannot inspect the current world directly, though the selected continuation has its ordinary public input. Work on each guided word is bounded by $nb$. A fixed list of continuation sequences is the special case without feedback. Write $K_n(b)$ for the fewest indices that suffice on **all** words. This is an ideal advice problem. Its encoder sees privileged information. The result prices message length and reserved work only. Deriving the index and storing its decoder are separate obligations.

Define
$$
v(\lambda)=\max_{q\in\Delta(J)}\min_{x\in X}
\sum_{j:x\in S_j}q_j e^{-\lambda c_j},
\qquad b_0=\max_x\min_{j:x\in S_j}c_j .
$$

**Theorem 2 (work and guidance).** For $b>b_0$,
$$
\lim_{n\to\infty} n^{-1}\log K_n(b)
=\sup_{\lambda\ge0}\{-\log v(\lambda)-\lambda b\}=R(b).
$$
The rate is unchanged if past worlds are withheld. At every block length $K_n(b)\ge e^{nR(b)}$. If $b<b_0$ some constant word is impossible. Section 6 treats equality. The rate in bits is $R(b)/\log 2$.

**Converse.** Fix $\lambda$. Finite minimax supplies a distribution $p$ on worlds with $p(S_j)e^{-\lambda c_j}\le v(\lambda)$ for every $j$. Under independent draws from $p$, for any one tree the conditional expectation of the current success indicator times its exponential cost factor is at most $v(\lambda)$ given the past. Iterated conditioning bounds the expected product by $v(\lambda)^n$. Each successful word of admissible cost contributes at least $e^{-\lambda nb}$ to the integrand. A union bound over indices gives $1\le K_n e^{\lambda nb}v(\lambda)^n$. Optimize. Repeating a world attaining $b_0$ proves impossibility below it. ∎

**Achievability, step 1.** For a law $p$ let $W(j|x)$ range over channels supported on successful pairs. Define $r_p(b)$ as the minimum mutual information $I_p(X;J)$ under mean cost at most $b$. We show $\sup_p r_p(b)=R(b)$.

The constrained value is convex and nonincreasing in $b$ by mixing channels and convexity of mutual information in the channel (the log-sum inequality). For $b>b_0$ a finite supporting slope $-\lambda\le0$ exists, since the value is finite on an open interval about $b$. The supporting line at the expected cost of each channel gives $I_p+\lambda(\mathbb E c-b)\ge r_p(b)$. Applying the reverse inequality to a feasible minimizer and weak duality for other multipliers proves
$$r_p(b)=\sup_{\lambda\ge0}\min_W[I_p+\lambda(\mathbb E c-b)].$$
For any output law $q$, $\sum_xp_x D(W_x\Vert q)=I_p+D(pW\Vert q)$ by expanding the logarithm, so minimizing over $q$ gives $I_p$. For fixed $q,\lambda$ each row minimizes relative entropy plus cost by normalizing $q_j e^{-\lambda c_j}$ on allowed entries. Substitution leaves a nonnegative relative entropy to that normalized row and the constant $-\log Z_x$, where $Z_x=\sum_{j:x\in S_j}q_j e^{-\lambda c_j}$. Zero mass on a required row costs infinity. Ignore zero-prior rows.

For each $\lambda$, choosing the optimizer of $v$ gives $\sum p_x(-\log Z_x)\le-\log v$ for every $p$. Conversely the minimax law from the converse gives $\sum p_x Z_x\le v$ for every $q$. Jensen gives the reverse bound for that law. Taking the two suprema over $p,\lambda$ in either order proves the claim. ∎

**Achievability, step 2.** Fix $b_0<b'<b$. Group words by empirical distribution $p$, at most $(n+1)^{|X|}$ groups. For each group take a minimizing channel at $b'$. Round the counts $np_x W(j|x)$ within each nonempty row by flooring and adding the missing units to entries with positive fractional part. Row sums and allowed support are preserved. The total probability error in absolute sum is at most $|X||J|/n$. Consequently the rounded joint law $P$ has cost at most $b$ for all sufficiently large $n$ and mutual information at most $R(b')+o(1)$ uniformly, by continuity of finite-alphabet entropy on a compact simplex.

Draw a continuation word uniformly among those with marginal counts $nP_J$. For any fixed input of the group the chance of joint counts $nP$ is
$$
\frac{\prod_x (np_x)!/\prod_{x,j}(nP_{xj})!}{n!/\prod_j(nP_J(j))!}
=\exp[-n I_P+O(\log(n+1))].
$$
The numerator arranges continuations within each input row. The denominator counts all arrangements. The estimate follows by integrating $\log t$ above and below the sum for $\log k!$, giving $k\log k-k+O(\log(k+1)+1)$ including $k=0$ by convention. Every match succeeds at admissible cost. If this probability is $a$, then $\lceil(n\log |X|+1)/a\rceil$ independent draws leave expected uncovered count at most $|X|^n e^{-n\log|X|-1}<1$. A full cover therefore exists. Concatenating the lists over groups costs only a polynomial factor beyond $\exp[n(R(b')+o(1))]$. Finally $R$ is convex as a supremum of affine functions and finite between zero and $\log |J|$ for $b>b_0$ by step 1. Continuity there permits $b'\uparrow b$. No feedback was used. ∎

### Consequences and sharp distinctions

**Equal charges.** When every continuation fits at the same price, the rate is $-\log v(0)$ even at that price. The lower bound already applies. Drawing sequences independently from the maximizing mixture covers a fixed word with probability at least $v(0)^n$, so the same uncovered-count argument gives the matching rate. The reciprocal $1/v(0)$ is the fractional set-cover number. Normalize any fractional cover to a probability vector and conversely divide an optimal mixture by its minimum coverage. This identifies the rate with the logarithmic inverse of worst-world randomized single-task competence.

**Partial access.** Under the adverse product law for a chosen $\lambda$, a guide with $L$ messages has all-task success at most $\min(1,L e^{\lambda nb}v(\lambda)^n)$ by the converse. Even unbounded internal reorganization falls short when its admissible continuations and external communication obey this bound. The adverse law can depend on $\lambda$. This is no converse for arbitrary correlated worlds.

**Exact work substitution.** Let $m\ge2$ worlds admit one zero-cost specialist each covering only itself and one universal continuation costing $c>0$. For fixed universal mass $t$, the smallest specialist mass is at most $(1-t)/m$, attained uniformly. Maximizing over $t$ gives $v(\lambda)=\max(1/m,e^{-\lambda c})$. Thus $R(b)=(1-b/c)_+\log m$ for $b>0$, by optimizing at the crossing or zero. For any block length at most $\lfloor nb/c\rfloor$ universal uses fit. Each tree covers at most $m^{\min(n,\lfloor nb/c\rfloor)}$ words by induction on remaining steps and uses, since a specialist admits one next world and a universal move consumes one use. Applying universal moves to fixed positions and encoding the other worlds attains the resulting counting bound. This example values guidance even when all acceptable answers are already in the menu.

**Composition.** For two menus on separate domains, suppose every pair is legal, success sets are rectangles, prices add and success requires both. At each common price $\lambda$, the product of optimal mixtures proves $v_{12}\ge v_1v_2$. The product of the two minimax world laws bounds each pair from above by $v_1v_2$, proving equality. The log terms add before optimizing a shared price. When either operator can unlock the other the rectangular assumption fails. For independent uniform $m$-ary coordinates, require their sum modulo $m$. Each observation alone leaves conditional success $1/m$ by uniformity, both give one. The interaction is $1-1/m$. Two copies of the same perfect observation of the sum give its negative. For any number of coordinates each proper subset leaves an unobserved uniform summand. Hence no fixed interaction order detects all gains. ∎

## 3. What a solver can generate for itself

**Proposition 3 (restricted guide).** In the no-feedback version of Theorem 2 let the encoder observe only $y=f(x)$ coordinatewise. Let the decoder see only the index before selecting continuations. Replace each support by
$$T_j=\{y:f^{-1}(y)\subseteq S_j\},\quad y\in f(X).$$
At every length and cap the exact message counts equal those of the transformed problem, including impossibility. If an encoder can observe and compute $f$ within budget, a sufficient and necessary single-task condition for perfect success with at most $k$ messages and reserved work $b$ is that at most $k$ sets $T_j$ with $c_j\le b$ cover $f(X)$, assuming free lookup and a fixed menu.

**Proof.** Every input word with the same observation word receives the same index. Its possible worlds form a Cartesian product of fibers because the guarantee is for all words. For each position the selected continuation must work on its entire fiber. Conversely that containment certifies every such word. The sequence and work charge are unchanged. A single-task cover gives an encoder by choosing the first containing set. An exact encoder supplies such a cover via its used indices. ∎

This quantifier matters. With three hidden worlds having witness sets $\{a,b\},\{b,c\},\{c,a\}$, constant-output continuations and one common observation, every pair is compatible. No message computed from the observation suffices. A fully informed guide needs two messages for one task. Uniform mixing covers each world with probability $2/3$ and no mixture does better on average, giving the block rate $\log(3/2)$ at equal prices. Pairwise alignment can therefore miss even infinite loss of feasibility.

**Proposition 4 (value of an endogenous shortcut).** Fix a prior and finite horizon. Use accessible histories with remaining budget, all costs and terminal expected utilities included. Baseline and extension share transition laws for common actions. Define baseline actions even on histories reachable only with new operations, at least a stop action. Assume policy classes permit every contingent choice among feasible actions, and baseline and extension have the same initial law. Let $U(h)$ be the optimal baseline continuation value at each such history under the specified belief. Beliefs must be consistent across ways of reaching a history. Full histories with a fixed environment and no private world information satisfy this condition on feasible histories. Treat stopping as a transition to a terminal value. Define the residual
$$r(h,a)=\mathbb E[U(h')\mid h,a]-U(h).$$
For a fixed extended policy, let $d(h,a)$ be its expected number of uses of the pair. Then the optimal gain is
$$\max_{d\in\mathcal D}\sum_{h,a} d(h,a)r(h,a),$$
where nonnegative flows in $\mathcal D$ have outflow equal to initial mass plus incoming transition mass at each nonterminal history. Every old action has nonpositive residual. A strict gain exists exactly when some feasible flow collects more positive residual than it sacrifices in negative residual. Recursive use of a library is covered by including its contents and remaining setup allowance in the history.

**Proof.** Backward induction sets terminal $U$ to payoff and at every other history takes the largest expected successor value among old actions. This proves the sign assertion and identifies expected initial $U$ with baseline optimum. Conditional expectation and telescoping on each run cancel all intermediate values. The expected sum is terminal competence minus expected initial $U$. Every policy induces the stated balances. Conversely normalize outgoing masses into action probabilities at positive-flow histories and use any legal action elsewhere. Induction in time recovers the prescribed flows. Maximization proves the claim. With deterministic choices only, backward induction attains the same maximum. ∎

A positive residual at an inaccessible state is insufficient. At a root with stop value $3/4$, exploration leads to a state of old value zero. A new action there paying $1/2$ cannot repay the initial sacrifice. Conversely a positive residual on a positive-probability history of an optimal old policy suffices by using it once there and reverting to the old optimum. This criterion accounts for preparatory failures that a comparison of successful trajectories omits.

**Corollary (compressed planning with error).** On the same finite horizon suppose a computable potential $P$ equals terminal payoff and has absolute old Bellman residual at most $\eta_t$ uniformly at each time $t$, including extension-only states. For any extended policy the expected sum of its $P$-residuals differs from its actual gain over the old optimum by at most $\sum_t\eta_t$.

**Proof.** The maximum of expected successors changes by at most their largest absolute change. Backward induction therefore bounds $|P-U|$ at each time by the sum of remaining errors. Telescoping with $P$ leaves only the initial discrepancy because terminal values coincide. ∎

## 4. Persistent knowledge and saturation

**Proposition 5.** Suppose a finite universe of checked statements has a fixed set of sound implication rules with finite premises. For a library $L$ let $C(L)$ be its least rule-closed superset. Assume each round retains existing facts and adds a set $G_t$ of certified discoveries, then closes. Use a fixed future task law and deployment cap. For each closed library $L$ assume the feasible policy menu includes all menus from smaller closed libraries at the same cap. Let $F(L)$ denote optimal future competence.

Then (i) closing after every insertion gives the same final facts as closing their union for a fixed realized list, (ii) the number of strict competence increases after initial closure is at most the height in strict inclusions of the closed-set lattice above the initial state, and (iii) for random discoveries with no other state change, the expected nonnegative gain at a given state is strictly positive exactly when the next closure admits a better policy with positive probability.

**Proof.** Intersections of closed supersets are closed. Extensivity, monotonicity and idempotence follow from the least-superset definition. Applying both inclusions gives $C(C(L)\cup G)=C(L\cup G)$ and induction proves (i). Nested menus imply monotone value, hence every strict gain requires a strict inclusion. This proves (ii). The conditional increment is bounded and nonnegative, so its expectation is positive precisely when it is positive on an event of positive probability. A strictly greater supremum implies some policy exceeds the previous value, proving (iii). ∎

**Infinite extension.** For any nested sequence of feasible menus with bounded payoffs, the limiting value equals the supremum over their union by the definition of supremum. Total increments telescope to at most $1-F_0$, so at most $(1-F_0)/\epsilon$ steps improve by at least $\epsilon>0$. Conversely consider countably many requests with masses $2^{-i}$ for $i\ge1$. A fixed rule may dispatch only to stored certified answers, initially absent. Each round adds the next answer. With unit-price indexed access and unbounded retained storage the successive values are $1-2^{-t}$ by summation. Improvements persist indefinitely while their size vanishes. Storage and preparation grow. The example cannot establish growth under fixed total resources.

**No diminishing-returns law.** Make each request require all members of a given finite premise set. For a single set of size two the second discovery gains one after the first, zero before it. For requests allowing either of two interchangeable proofs the opposite holds. More generally every monotone Boolean function on a finite library can be realized by giving the goal one rule per minimal winning subset. Every winning set contains one by finite descent and every superset wins by monotonicity. The rule description may be exponential. Thus sound monotone closure alone imposes no stronger restriction on binary competence than monotonicity. ∎

## 5. Exact guidance at finite horizons

The rate theorem leaves open the number of instructions needed for a short sequence. Under the full-guide, past-world feedback assumptions of Theorem 2, suppose prices and total allowance $C$ are integers. An index now has its own remaining allowance. Let $h_s$ count indices with $s$ units left, $0\le s\le C$. Define $F_t(h)$ to mean that the surviving indices can jointly serve all suffixes of length $t$. The guide can choose the index knowing the suffix. A zero count vector cannot cover even the empty suffix.

**Theorem 6 (resource histogram).** $F_0(h)$ holds iff $\sum_s h_s>0$. For $t>0$, $F_t(h)$ holds iff nonnegative integers $m_{sj}$ exist with $m_{sj}=0$ for $c_j>s$, $\sum_j m_{sj}\le h_s$, and
$$
F_{t-1}(h^x)\quad\text{for every }x,\qquad
h^x_r=\sum_{s,j:\,s-c_j=r,\ x\in S_j}m_{sj}.
$$
Thus the minimum $K$ with $F_n(K e_C)$ true is the exact number of indices at total work $C$.

**Proof.** At any common past, each surviving index chooses one continuation before the current world is revealed. Count these choices by remaining allowance and action, discarding unusable indices. Precisely the indicated indices can still serve a word beginning with $x$. The continuation of the trees on this branch must cover every suffix. Conversely assign actual index names arbitrarily within each price bin according to a feasible table. After each $x$ biject its survivors within each residual bin to the indices of a witnessing suffix forest. Paste these forests onto the corresponding branches. The same index may receive different descendants for different $x$ because those histories are distinguishable. The base case needs just one survivor. Induction proves both directions. This argument requires that no hidden private state of an index restrict its future menu. ∎

**Corollary.** If work never binds, put $k_0=1$ and let $\tau_r$ be the smallest multiset of supports covering each world at least $r$ times. Then $k_{t+1}=\tau_{k_t}$ exactly. Indeed every branch needs at least $k_t$ indices and that many suffice by the pasting argument. If the fractional cover number is $a=1/v(0)$, then
$$a k_t\le k_{t+1}\le a k_t+|J|.$$
Dividing a multicover by its demanded multiplicity proves the lower bound. Rounding each coordinate of an optimal fractional cover scaled by that multiplicity up to an integer proves the upper. For $a>1$, induction yields $a^t\le k_t\le a^t+|J|(a^t-1)/(a-1)$. If $a=1$, every positive-weight member of an optimal mixture covers every world, so one index suffices. For the three overlapping pairs of Proposition 3, $\tau_r=\lceil3r/2\rceil$ by counting incidences and taking equal multiplicities for even $r$, with two additional distinct pairs for odd $r$. This exhibits bounded additive overhead in log message length under feedback. ∎

**Why a scalar work sum fails.** Let the only continuation cover everything at price two. At one remaining step two indices with one unit each cannot serve anything, whereas budgets zero and two suffice. Even the pair (index count, total work) does not determine feasibility. The histogram is sufficient under the theorem's hypotheses. Minimality is not asserted.

## 6. Removing two idealizations of the rate formula

**Extension.** Suppose an action that succeeds on $x$ consumes a deterministic price $c(x,j)\ge0$, known in the table. Require the cap only on the correctly guided path for each word. Replace $c_j$ by $c(x,j)$ in $b_0$ and in the sum defining $v$. Theorem 2 holds for these prices, including at $b=b_0$ for both price models.

**Proof for variable prices.** The minimax column bound now reads $\sum_{x\in S_j}p_x e^{-\lambda c(x,j)}\le v(\lambda)$. It is exactly the conditional product estimate used in the converse, since the action is chosen before the current world is seen. The channel minimization separates by row, and the normalizing factor in row $x$ uses precisely $c(x,j)$. The supporting-line argument remains valid because expected price is linear in the channel. The type construction prescribes the full joint counts, so they determine total price even when the continuation word alone does not. The cost perturbation is bounded by the same probability error times the largest allowed price. These substitutions prove both bounds in the interior.

**Proof at the endpoint.** For any law $p$ choose a minimizing channel at $b_0$. Such a channel exists by compactness and the row-minimum choices are feasible. As $b\downarrow b_0$, a convergent subsequence of minimizers has a feasible limit at $b_0$ and continuity of mutual information shows $r_p(b)\uparrow r_p(b_0)$. Taking suprema over $p$ and $b>b_0$ in either order gives the endpoint formula since each affine dual expression is continuous in $b$. For rounding, floor each entry of each joint count row and assign all residual units to a cheapest allowed action in the row. The removed fractional mass had average price at least that minimum. Thus the rounded price never increases. Absolute probability error is at most $2|X||J|/n$, still uniformly negligible. The same type cover now applies directly at $b_0$. ∎

This allows a verifier to finish early on some worlds. Failed, unused indices are alternatives in a codebook. Running all of them to discover a good index would violate the accounting. For fixed observation fibers and a no-feedback code required to succeed on every representative, the worst price of a sequence is the sum of the fiberwise maxima because representatives can be chosen independently. Correlated restrictions on words require a separate analysis.

**Counterexample to bounded overhead at all prices.** Consider two worlds, two always-valid actions and work zero for a matching action and one otherwise. Take rational $0<b<1/2$ and lengths with $nb$ integral. The uniform mixture equalizes both rows and their average is fixed, so $v(\lambda)=(1+e^{-\lambda})/2$. Maximizing at $\lambda=\log((1-b)/b)$ gives $R(b)=\log2-H(b)$ for binary entropy in nats.

For each feedback tree, the set of mismatching positions determines the entire word by induction, since earlier worlds determine the next prediction and there is exactly one opposite symbol. Thus a tree serves exactly $A_n=\sum_{i=0}^{nb}\binom ni$ words if allowed to continue predicting past failure. Restricting it to feasible paths does not increase that number. Ratios of successive terms going downward are at most $b/(1-b)<1$, so the sum is within a constant factor of its last term. Stirling's formula gives $A_n=\Theta_b(e^{nH(b)}/\sqrt n)$. Consequently
$$\log K_n(b)\ge nR(b)+\tfrac12\log n-O_b(1).$$
Uniform independent prediction words hit any fixed input with probability $A_n/2^n$. The uncovered-count argument of Theorem 2 gives an upper bound $nR(b)+\tfrac32\log n+O_b(1)$. Thus even with full past feedback the constant additive overhead of the equal-charge corollary fails for variable work. Here every action is correct. The entire guidance requirement comes from execution cost. ∎

## 7. Computing the guidance index

For a fixed explicit finite menu, rational prices and rational feasible $b$, no-feedback covers of log size $nR(b)+o(n)$ admit a uniform encoder and decoder running in time polynomial in $n$, counting codebook construction. This is a two-resource statement. The work cap $nb$ applies to continuations. Guide and decoder overhead have a separate polynomial allowance. The encoder sees the entire world word.

**Resolution for explicit fixed tables.** Take $\ell=\lfloor\log_2 n\rfloor$ for $n\ge2$. Enumerate all feasible pairs of input and continuation words of length $\ell$ by checking success and total price. Repeatedly select a continuation word covering the largest number of remaining inputs. If the optimum list has size $k$, one member covers at least a $1/k$ fraction of remaining inputs. After $\lceil k(\ell\log |X|+1)\rceil$ greedy choices fewer than one remain. Enumeration and even repeated full scans cost polynomial time for fixed alphabets, since the number of possible inputs and continuation words are both polynomial. Build the identical table at both ends, using lexicographic ties. Encode each full block by its first covering index and the tail by literal world names with row-minimum actions. Each block meets its own price cap. By Theorem 2 and Section 6 the greedy log size is $\ell R(b)+o(\ell)$, since the extra factor is linear in $\ell$. Rounding each block length to whole bits costs at most one bit per block. The tail costs $O(\ell)$ bits. The converse gives equality of the limiting rates. This proves A under its stated explicit-table interpretation. Polynomial planning work can still exceed the linear execution budget. ∎
