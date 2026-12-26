# When knowledge improves construction itself

Fix the kernel $M$. A persistent state $L$ can contain a result for one input, a theorem with a domain of validity, an executable operator for future inputs, or a constructor mapping new specifications to certified operators and an updated constructor. These are interface distinctions. Arbitrary code can represent all four as data. To separate their effects, fix the current deployed operator and ask how expensive it is to produce its successor under a fresh specification.

For a law $\nu$ of revisions, define construction competence $G_L(B)$ as the best probability of producing **both** a valid revised operator and a valid next constructor within $B$. The construction task specifies allowed outputs and checking independently of success. A strict increase in $G$ at equal present task competence separates improvement in future construction from a better current answer. Equal current outputs alone do not certify that distinction. One must rule out an equally cheap construction in the comparison class.

## Theorem F · A constructor that rebuilds its own dependencies

Consider $d\ge2$ ordered typed transformations, composed associatively. A specification replaces one leaf by a fresh primitive of the same type. The required deliverable is an opaque executable root handle together with a maintained certificate tree usable for the next revision. The machine admits adjacent binary composition, local verification from two checked child handles and persistent reuse. A handle cannot be opened to obtain its factors, and there is no primitive for inverse, subtraction, or patching. Use a free ordered product so every different primitive word is distinguishable. The library stores exactly the nodes of one full ordered binary tree $T$ including its leaves. A revision must restore that layout. Assume a certified associative semantics for the root across layouts.

Use a fixed work charge $a$ for revision identification, reading and validating the new primitive, root publication and other fixed costs. Charge $p>0$ per changed internal node including child lookup, composition, checking, storage and old-node retirement. A path traversal and reconstruction can be charged per level in $p$. These are explicit machine prices. Each handle and node is one addressable record. Handle semantics and the cost of later running the root are identical across layouts by assumption. Any common execution or ongoing maintenance cost is added to $a$. The fixed program neither knows future leaves nor stores their answers.

Let $h_i(T)$ be leaf depth. The optimal price for revision $i$ in layout $T$ is
$$a+p h_i(T).$$
For probabilities $\nu_i$ the minimum mean depth $D^*$ over layouts satisfies
$$ H_2(\nu)\le D^* < H_2(\nu)+2$$
for strictly positive masses. The minimum worst depth for arbitrary indices is $\lceil\log_2 d\rceil$. An optimal mean layout follows from the interval recurrence
$$
D[l,l]=0,\qquad
D[l,r]=\nu([l,r])+\min_{l\le j<r}\{D[l,j]+D[j+1,r]\}.
$$
Here $D^*=D[1,d]$ uses unnormalized interval masses.

**Proof.** Exactly the proper ancestors contain the fresh symbol. Each required new ancestor handle represents a distinct interval word containing it, hence was absent. Each needs a separate composition and certification. Rebuilding bottom up attains this bound, leaving all other handles valid. The returned tree satisfies the identical invariant for the next edit. The split at the root adds one depth to each leaf in its interval. Independent minimization of the two ordered subintervals proves the recurrence by induction.

The leaf intervals in a binary tree partition the unit interval into lengths $2^{-h_i}$. Nonnegativity of relative entropy of $\nu$ against these lengths gives the lower bound. For the upper bound divide the unit interval into consecutive half-open intervals of lengths $\nu_i$. Take the dyadic interval containing the midpoint of each at depth $\lceil-\log_2\nu_i\rceil+1$. Its length is at most half the assigned mass, so it lies inside the assigned interval up to endpoints. These ordered disjoint dyadic intervals form a prefix code. Suppress unary nodes in its trie to get a full ordered tree without increasing depths. Each original depth is strictly less than $-\log_2\nu_i+2$. Finally a height-$h$ binary tree has at most $2^h$ leaves, and splitting each interval into halves differing in size by at most one attains the ceiling. ∎

**Separation at equal storage.** For $d\ge4$ compare a comb with deepest depth $d-1$ and the balanced layout. Both store $2d-1$ nodes and implement the same present transformation. At cap $a+p\lceil\log_2 d\rceil$ the latter constructs every revision while the former fails on a deepest leaf, even with advance knowledge of which leaf changed. Under full support this is strict construction competence expansion. The lower bound is for the specified restoration contract. A lazy wrapper that simply appends an edit log is excluded. Allowing such wrappers requires charging later execution and eventual rebuilding.

An answer cache has no fresh words. A store of leaves and only the old opaque root requires $d-1$ merges for each fresh root since any binary derivation of a length-$d$ word of distinct symbols from singleton leaves needs $d-1$ internal merges. No repeated subword is available to share. Storing checked suboperators changes this cost. Changing the layout further changes the price of **constructing** each next maintained operator. No new evidence about the values of future leaves was obtained.

## Proposition G · Learning the constructor without knowing the revision law

Assume revision indices are independent draws from an unknown fixed law on the $d$ leaves. Values may be arbitrary fresh symbols. Start with any valid layout. At times $m=1,2,4,\ldots$ after $m$ revisions, use their empirical frequencies in F and install the minimizing tree for the next at most $m$ revisions. Charge $Q_d$ work per redesign, including selection, full recertification, replacement and transient storage operations. Charge $s$ per revision for updating counts. Budget peak storage separately. The expected work over $N\ge1$ revisions is at most
$$
N(a+s+pD^*)+p(d-1)
+\frac{2p(d-1)\sqrt{dN}}{1-2^{-1/2}}
+Q_d(1+\lfloor\log_2 N\rfloor).
$$
The comparator here is the best fixed layout chosen with knowledge of the law and charged no design cost. Common initial construction is excluded on both sides. The result is an expectation, not a per-edit cap.

**Proof.** If $\hat\nu$ is the empirical vector, every layout has mean-depth change at most $(d-1)\|\hat\nu-\nu\|_1$. Compare the true minimizer and the empirical minimizer through the empirical objective to get twice this bound for true excess depth. By Cauchy–Schwarz and the sum of sample-frequency variances,
$\mathbb E\|\hat\nu-\nu\|_1\le\sqrt{d(1-\sum_i\nu_i^2)/m}\le\sqrt{d/m}$.
Future indices are independent of the chosen layout. Multiplication by at most $m$ edits and summation of $\sqrt m$ over doubling times gives the displayed geometric factor. The first edit costs at most $p(d-1)$ above optimum. Adding all redesigns and count updates proves the result. ∎

With word arithmetic on counts up to $dN$, prefix masses and F cost $O(d^3)$ operations and $O(d^2)$ words per redesign, plus $O(d)$ handle construction and verification under unit prices. Counts alone require $O(d\log(N+1))$ bits. Retaining both layouts until commit costs $O(d)$ additional records. If word size affects prices use the actual $Q_d(m),s(m)$ in the sum. A hard per-edit cap may forbid the redesign altogether.

For a fixed old layout of depth expectation $D_0$, a sufficient condition for net mean savings is that $Np(D_0-D^*)$ exceed the three excess terms and $Ns$. For fixed $d$ and word prices the redesign and estimation terms per edit vanish, while counting does not. If $p(D_0-D^*)>s$, the rule eventually beats that fixed layout in expected cumulative cost. This is a restricted endogenous improvement in how the next operator is built. The decision procedure itself remains fixed. An optimal comparator allowed the same update already contains it.

## Stability and recursive limits

If one completed revision is needed before a new mathematical operation can run, a guaranteed decrease in revision price from $c$ to $c'$ releases $c-c'$ units. An operation costing $q$ becomes newly feasible at cap $B$ precisely for $c'+q\le B<c+q$ under the additive two-stage contract with no bypass. This makes lower construction cost relevant to terminal competence. Under a mean bound alone that implication fails.

A switch is monotone for every revision cap and every index distribution exactly when no depth increases, by the exact price law and point-mass tests. For full binary trees, $\sum_i2^{-h_i}=1$ forbids a strict decrease without an increase elsewhere. Thus optimizing expected acquisition in this example necessarily risks a loss on some input whenever a depth changes. A rollback option restores monotone optimized competence only if both versions and the selector fit the original cap. A finite set of layouts permits only finitely many strict improvements for one stationary objective. Repeated oscillation remains possible under changing laws. More generally VII's bounded telescoping argument still excludes indefinitely many fixed positive increments of competence in $[0,1]$. F and G explain acceleration of repeated acquisition, without implying **accelerating growth** of intelligence itself.
