# The work required to guide oneself

## 1. The finite problem

Use the [interface](ENDOGENOUS_GUIDANCE.md) below. A policy for $k$ tasks obtains information through permitted tests, then delivers a word of continuation indices. Every word in $X^k$ must be served. For a feasible policy $P$, let $Y_P$ be its distinct delivered words and $w_P(y)$ the **largest** total work on inputs producing $y$. The work includes acquisition, computation, lookup, verification, application and disposal. Information rate here means log range in nats per task. It excludes the private transcript. Encoding that range on a physical link is a further operation.

Assume finite nonempty $X$, finite nonempty menus of exact deterministic policies $\mathcal P_k$, and independent admissibility of arbitrary input coordinates. All tables and descriptions are fixed before input. Menus include sequential concatenation with reset, additive charges and concatenated outputs. For adaptive concatenation in the upper bound, the next block policy may depend on earlier delivered words, never hidden inputs. First use the abstract cost model with this switching free. Section 4 gives a charged implementation. No independence of a probability law is required.

For $\lambda\ge0$ define
$$
Z_k(\lambda)=\min_{P\in\mathcal P_k}\sum_{y\in Y_P} e^{\lambda w_P(y)},\qquad
g_k(\lambda)=k^{-1}\log Z_k(\lambda),\qquad
B_k=k^{-1}\min_P\max_y w_P(y).
$$
Let $g=\inf_k g_k$ pointwise and $B_*=\inf_k B_k$. Let $K_n^{\rm end}(b)$ be the minimum range size at hard total work $nb$, or infinity. The superscript distinguishes a computed instruction from VII's supplied index. The same results hold for an alternative trace alphabet provided concatenation is uniquely split at known block boundaries and all later choices use just those traces.

**Theorem A.** For every $b>B_*$,
$$
\lim_{n\to\infty}\frac1n\log K_n^{\rm end}(b)
=\sup_{\lambda\ge0}[g(\lambda)-\lambda b].
$$
Below $B_*$ no length is feasible. For policies assembled only from one-task procedures with the past delivered indices as their entire persistent state of observation, $g=g_1$. The analogous statement holds per fixed block. Thus this case has a single finite optimization. Arbitrary joint acquisition may require regularization.

### Proof of the converse and product statement

The sum for any admissible policy at cap $nb$ is at most $|Y_P|e^{\lambda nb}$. Taking logarithms gives the converse at every length. The assertion below $B_*$ follows from its definition. Reset concatenation multiplies the sums because every pair of marginal maximizers can occur together. Hence $\log Z_k$ and $kB_k$ are subadditive. For either sequence $a_n$, writing $n=qk+r$ gives $a_n\le qa_k+a_r$ with $a_0=0$. Divide by $n$ and take the infimum over fixed $k$ to obtain convergence to the infimum.

In the one-task model a root procedure $P$ is followed at each $y$ by a suffix policy $P_y$. Each full output splits uniquely. The worst charge for that pair is the sum of the two worst charges, since the suffix has no access to private prefix details. Its weighted sum is therefore
$\sum_y e^{\lambda w_P(y)}Z(P_y)$, where $Z$ denotes the unnormalized sum of a specified policy. Induction gives the lower bound $Z_1^n$. Repeating the minimizing procedure attains it. The same proof applies to fixed blocks. ∎

### Proof of achievability for one menu

Treat a block of $k$ inputs as one step. Write target work $c$ and target log range $r$ **per block**, with
$$c\ge kB_k,\qquad r\ge\sup_{\lambda\ge0}[\log Z_k(\lambda)-\lambda c].$$
For any nonnegative weights $(u,v)$ choose a procedure and a positive distribution $q$ on its outputs such that every possible result $y$ satisfies
$$u(w_P(y)-c)+v(-\log q_y-r)\le0.$$
Indeed for $v>0$ choose the minimizer at $\lambda=u/v$ and normalize $q_y\propto e^{\lambda w_P(y)}$. For $v=0$ minimize worst work and take uniform $q$.

For every $\epsilon>0$ there is a **finite** list of such choices achieving the inequality with $c,r$ replaced by $c+\epsilon,r+\epsilon$ for all weights. Normalize to $u+v=1$. Each exact choice works with the slack in an open neighborhood by continuity in the weights and finiteness of its outputs. Compactness gives a finite subcover. In particular all selected log losses are bounded. This avoids assuming bounded losses for the original exponential distributions as $v$ tends to zero.

Start two deficits at zero. At each step take the weights equal to the positive parts of cumulative deficits, using any listed choice at zero. Add the vector $(w_P(y)-c-\epsilon,-\log q_y-r-\epsilon)$ to the deficits. These are functions of delivered indices alone. If $D$ is the old deficit and $z$ the increment, coordinatewise squaring yields
$$\|(D+z)_+\|^2\le\|D_+\|^2+2D_+\cdot z+\|z\|^2.$$
The middle term is nonpositive. For $m$ steps both deficits are bounded above by $L\sqrt m$, with $L$ the largest increment norm in the finite list. Actual total work is bounded by the sum of the reserved maxima. Every reachable output path has probability at least $\exp[-m(r+\epsilon)-L\sqrt m]$ under the auxiliary branching probabilities $q$. Their product defines a probability law on the tree. Summing gives at most $\exp[m(r+\epsilon)+L\sqrt m]$ distinct words. The law is a counting device. The procedure never samples it. ∎

### Passing to unrestricted block lengths

Put $R(b)=\sup_{\lambda\ge0}[g(\lambda)-\lambda b]$. Choose $B_*<b'<b$. For large $k$, $B_k\le b'-\delta$ for some fixed $\delta>0$. Since no procedure has more than $|J|^k$ delivered words,
$$g_k(\lambda)-\lambda b'\le\log |J|-\delta\lambda.$$
The value at zero is nonnegative. Thus all suprema can be taken on one compact interval, also for $g$. Convergence there is uniform. To see this without a uniform bound on all candidate runtimes, observe that $g_k$ is nondecreasing. On an interval $[a,A]$ with $a>0$, each optimizing policy has maximum work divided by $k$ bounded by $g_k(\lambda)/\lambda\le B_k+\log|J|/a$. Its log sum divided by $k$ is Lipschitz with that slope bound. Comparing minimizers at the two endpoints gives equicontinuity. A finite grid and pointwise convergence give uniform convergence there. At zero, for any fixed $h$, $g(0)\le g(\lambda)\le g_h(\lambda)$, and $g_h$ is continuous. Infimizing at zero proves right continuity of $g$. Monotonicity then brackets $g_k$ near zero by its values at zero and a sufficiently small positive point. This proves the uniform claim.

Hence $\sup_\lambda[g_k(\lambda)-\lambda b']\to R(b')$. Apply the one-menu construction for a fixed sufficiently large $k$ with $c=kb'$ and $r$ the corresponding block supremum. Choose slack smaller than the work margin. A tail of fewer than $k$ tasks uses fixed one-task procedures and bounded extra work and range for that $k$. For all sufficiently large lengths the hard cap $nb$ holds. Taking slack per task to zero and $k$ large gives upper limit at most $R(b')$. The supremum defining $R$ is convex in $b$ and finite on $(B_*,\infty)$ by the same tail bound, hence continuous there. Let $b'\uparrow b$. This proves A. ∎

**Boundary warning.** At $B_*$ exact hard caps may fail on infinitely many lengths. Give an elementary single-task action cost two and a disjoint two-task action cost two, both always returning a fixed answer. Permit only concatenations. The optimum work is $2\lceil n/2\rceil$. The limiting minimum is one per task, unattainable for odd lengths. VII's endpoint argument used a different menu with free full-word selection.

## 2. Computing the price of a trace

**Theorem B.** Let $C$ be the nonempty cell of current possibilities. A test $t$ costs $a_t$ and partitions $C$ into nonempty strict subcells $C_z$. There is a finite menu of tests. A stop action $j$ must work throughout $C$ and reserves $d_j(C)$, its maximum charge there. All later permissions and charges depend only on the current cell. For the output that records the full test path and the stop action, the single-task sum is
$$
F_\lambda(C)=\min\left\{\min_{j:C\subseteq S_j}e^{\lambda d_j(C)},
\quad\min_t e^{\lambda a_t}\sum_z F_\lambda(C_z)\right\}.
$$
Empty minima are infinite. If only the final instruction is retained, the exact recursion stores instead a family of vectors indexed by $j$, each component the maximum cost for that instruction or $-\infty$ if absent. A stop creates a singleton support. For each test combine one vector per child by coordinatewise maximum and add $a_t$ on finite entries. Take the union over choices, then minimize the sum of exponentials over finite entries at the root. Componentwise dominated vectors can be discarded, with smaller preferred.

**Proof.** A stop creates one trace. Distinct test replies create disjoint trace sets, so summation commutes with independent minimization of the children. For final instructions the same label can occur in several children. Its worst cost is exactly the maximum of those entries plus acquisition. Every such combination is attained by branching on the reply and every tree decomposes this way. Induct on cell size. Maximum, addition and the root objective preserve coordinatewise order with $e^{-\infty}$ interpreted as zero contribution even at $\lambda=0$. ∎

**Example.** With $d$ independent binary input positions, only single-position reads and two constant parity answers, every leaf must fix every position since flipping an unread bit changes the answer. A depth-$d$ scan attains the lower bound. At unit read charge and zero stop charge, the trace sum is $2^d e^{\lambda d}$ and the final-instruction sum is $2e^{\lambda d}$ for $d\ge1$. Thus one bit of delivered guidance can require arbitrarily many inspections. An informed guide in VII pays no inspection charge.

## 3. A lower bound for endogenous production

**Theorem C.** Fix world $x$ and a deterministic exact decision tree with tests of fixed nonnegative prices $a_t$. For an instruction $j$ valid at $x$ give each world $x'\notin S_j$ weight $\alpha_{x'}\ge0$ such that for every legal test the total weight of worlds whose answer differs from its answer at $x$ is at most $a_t$. Then the branch returning $j$ at $x$ costs at least $\sum_{x'\notin S_j}\alpha_{x'}$ in tests. Optimizing these weights separately and taking the minimum over valid $j$ gives a bound without knowing the selected instruction.

**Proof.** Each incompatible world must disagree on a test along the branch or it reaches the same leaf. Sum the constraints over the tests on the branch. Every incompatible weight is counted at least once. Additional charges only increase total work. ∎

The bound need not be tight. For the Boolean OR function on strings containing one marked position, with the all-zero string also possible, at a marked input one matching read certifies the answer. In the worst ordering a deterministic correct policy visits the marked position last. A low certificate price on a particular input does not give a cheap way to locate that certificate.

## 4. From a counting argument to finite machinery

**Corollary D.** For a fixed finite menu of finite procedures and any strict work and rate slack above the frontier of A, a fixed finite controller suffices for all long inputs, under the abstract prices. No exact real arithmetic is needed online. With an explicit dispatch surcharge $s$ per block, a fixed window overhead $h$ per $m$ blocks and one-time preparation $F$, add
$$s/k+h/(mk)+F/n$$
per task on complete windows. This is an upper bound on added work if the charges are upper bounds. Storage must independently fit.

**Proof.** Choose $k$ and then a finite window of $m$ steps in the proof of A so deficits per step fit strictly inside the slack. Store the resulting decision tree, including the block policies selected at its nodes. Repeat from the root on each window. Products of range sizes and sums of work preserve the bounds. A bounded tail is negligible. For effective rational tables, finite trees can instead be enumerated and checked for integer bit ceilings and rational work ceilings strictly inside the slack, allowing one bit for rounding per window. Existence guarantees termination for such targets. Rank the reachable output words in each window and use a fixed-width index. The input policy follows a table, retaining the current node and the local procedure state. Encoding, decoding, reads, maintenance and validation beyond the abstract prices must be included in $s,h,F$ or explicitly metered by the local procedures. Counting windows yields the formula. ∎

The construction bounds memory independently of sequence length for a fixed slack and fixed menu. It gives no small bound in inverse slack or menu size. A finite controller is not therefore a practical controller.

## 5. A strict benefit from endogenous switching

Take $X=\{0,1,2\}$ with two legal single-task procedures. The first issues distinct specialist labels for the three symbols at a common work charge $a$. The second issues one label on $\{0,1\}$ at price $a$ and another on $\{2\}$ at price $a+2$. Both read the symbol and always solve the task. For example, a shared instruction handles two inputs and the other needs two extra validation steps. Include reads, execution and equal dispatch in $a$. The procedure must be selected before the current symbol is read. All label sets are disjoint across procedures. Only the earlier output word can affect switching. Splitting a procedure to mix its internal branches is outside this interface.

At cap $b=a+1$, any fixed schedule using the second procedure $l$ times must satisfy $2l\le n$ by taking every symbol equal to 2. Its range size is $3^{n-l}2^l$ since coordinates vary freely. The best fixed rate tends to $\frac12\log 6$.

Theorem A instead gives
$$R(a+1)=\sup_{\lambda\ge0}\{\log\min(3,1+e^{2\lambda})-\lambda\}
=\log 3-\tfrac12\log 2.$$
Before the crossing the objective is $\log(2\cosh\lambda)$ and increases. After it the objective decreases. The difference from the fixed rate is $\frac12\log(4/3)>0$.

**Direct realization.** Start in the second procedure and use it until $\lfloor n/2\rfloor$ expensive outcomes have occurred. Then switch to the first for the remaining steps. Work fits by construction. For a separate proof of optimal exponential order, give the two second-procedure outcomes auxiliary probabilities $1/3,2/3$ and each first-procedure outcome probability $1/3$. Every path that switches has probability $3^{-n}2^{\lfloor n/2\rfloor}$, so there are at most $3^n2^{-\lfloor n/2\rfloor}$ such paths. Paths never switching have at most $2^n$ words. The converse of A at the crossing matches the larger exponent. A counter of $O(\log(n+1))$ bits implements the schedule with unit word operations. Charging a common per-step bookkeeping reserve to both schedules preserves the comparison. A finite-window version with fixed counter width approaches the rate as the chosen window grows.

The effect is a stringent form of communication economy. For a rate strictly between these two limits, all-word service becomes attainable by switching and remains impossible for fixed schedules at the same reserved work. Both procedures already compute correct answers. The improvement comes from allocating an execution reserve according to realized branches. It does not imply that another menu permitting arbitrary hybrids has the same separation.

## 6. Two refinements from the audit

**Private memory lemma.** The one-task product conclusion of A continues to hold when future choices depend on the entire private past, provided each step uses one member of the same menu selected before inspecting the current input, charges add, no earlier work changes the menu or its prices, and all suffix inputs remain possible. No assumption that private histories coincide within an output fiber is needed.

**Proof.** At the first step choose for each delivered $y$ one actual input maximizing its charge. Keep only this representative when lower-bounding the sum for all complete words beginning with $y$. Every suffix is still possible. At the representative's private state the remaining procedure has a sum at least $Z_1^{n-1}$ by induction, since the induction bound holds for every fixed initial memory. Each suffix word contributes at least the representative's exponential first charge times its suffix weight. Summing over disjoint initial labels proves the product lower bound. Repetition attains equality. This argument lower-bounds the sum without asserting that individual worst charges add exactly for arbitrary private histories. ∎

**Quantitative controller lemma.** For a fixed one-task menu with bounded nonnegative charges, $b\ge B_1$, and $r=\sup_{\lambda\ge0}(g_1(\lambda)-\lambda b)$, let $0<\epsilon<1/2$. There exists a deterministic controller with
$$O\big(\epsilon^{-8}(1+\log(1/\epsilon))^8\big)$$
states whose asymptotic worst work and log range per task are at most $b+\epsilon$ and $r+\epsilon$. The count concerns switching states only. Constants may depend on the menu and $b$. This is an existence bound, with no charge here for synthesizing the transition table or physically compressing the output.

**Proof.** Use the exact procedure and auxiliary distribution from A for each deficit direction. Mix that distribution with uniform mass of weight $\epsilon/8$ on the selected procedure's range. Each loss increases by at most $-\log(1-\epsilon/8)\le\epsilon/4$ and is bounded by $\log(8|J|/\epsilon)$. Round each work and loss upward to a multiple of $\epsilon/8$ and round the two targets $b,r$ upward on the same grid. In the deficit update subtract these rounded targets plus $\epsilon/2$ in each coordinate. The weighted increment is nonpositive for weights equal to the positive deficits, because smoothing and rounding increase either charge by at most $3\epsilon/8$. Each increment has norm at most $L=O(1+\log(1/\epsilon))$. At zero weights any fixed legal choice with the same smoothing suffices.

Reset after $m=\lceil(4L/\epsilon)^2\rceil$ steps. The squared-distance argument in A gives a positive deficit per step of at most $\epsilon/4$ at each reset. Including target rounding, each actual average is at most its target plus $(1/8+1/2+1/4)\epsilon$. Count words by the smoothed probabilities exactly as in A. Full windows concatenate and the last bounded tail does not affect the limiting rates.

Store the position and the two signed grid deficits since the last reset. Each coordinate has magnitude at most $mL$, so there are $O(m(1+mL/\epsilon)^2)$ possible states. Substitution gives the stated bound. For each reached state choose one procedure and rounded increment table once, with deterministic tie resolution. Only those finite choices are needed in operation. ∎

Thus a sharp asymptotic resource trade-off need not require an exponentially large switching controller as slack shrinks. An encoder that explicitly lists every reachable output word of a window may still be exponentially larger.
