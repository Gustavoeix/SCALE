# Constructing an operator for an unknown future request

A single stored sign in [Theorem 3](HIGHER_ORDER.md) could be a cached answer. This chapter requires one published program to generate many different transformations after its construction window closes. The relevant capacity is how many **future distinctions** the artifact preserves.

## A frozen model, two time scales

Use the first table $F:[N]\to\{-1,1\}$ and a fixed second table from the preceding example. During preparation an address may be presented to the model once, obtaining $Z_i=F(i)E_i$ with independent noise signs of mean $\gamma>0$. There are $N$ such standardized observations, one per address. They come from the same fixed model. After preparation only an $L$-bit artifact $A$ survives. No query to the first table is then allowed. At use time a fresh uniform address $I$ is announced. The installed constructor emits $T_{r(I,A)}$ for a yet unseen suffix. Let the fixed suffix executor have bias $\eta>0$ for the correctly signed operator and $-\eta$ for the reversed one, as in Theorem 3. It never sees $I$ or the artifact directly. Both programs are legal from the start. Qualification at any threshold between the two conditional accuracies, excluding the lower endpoint, means $r=F(I)$.

The same suffix model, use budget and programs are held fixed before and after publication. What can improve is the system's ability to **choose a successful future transformation**. Count the entire retained state, including any instance-dependent code, indices and metadata, in $L$. The hardware, compiler and initial decoder are uniform across tables. Fresh coins are independent. We first use the uniform law on the $2^N$ possible first tables, frozen once per world. A fixed-model refinement follows. This is a mathematical prior, not a training assumption.

## Theorem 4 · Rate of transferable construction

Write $h_2$ for binary entropy in bits and $h_2^{-1}$ for its inverse on $[0,1/2]$. For $0\le R\le1$ and $L=\lfloor NR\rfloor$, every such constructor has mean qualification probability bounded by
$$G_N\le\frac12+\frac{\gamma}{2}\left[1-2h_2^{-1}(1-L/N)\right].$$
The asymptotic optimum as $N$ grows equals the right side with $L/N$ replaced by $R$. Its corresponding terminal success is
$$V=\frac12+\eta(G-1/2).$$
This limit ranges over finite fixed models of increasing capacity. No parameters change during the life of any one model. The attainment statement constrains storage and the stated observation counts. It allows costly encoding and decoding.

**Converse.** For a uniform table the observed vector $Z$ is uniform and independent of the error vector, since for every fixed error mask multiplication is a bijection. Thus conditional on $Z$, $F(i)$ has mean $\gamma Z_i$. For any produced $r$, averaging gives $\mathbb E[F(I)r]=\gamma\mathbb E[Z_I r]$. Let $D=\Pr(r\ne Z_I)$. If $D>1/2$ the desired bound is immediate. Otherwise, for each address choose a deterministic best estimate of $Z_i$ from $A$, with error $D_i$. Its error bit together with $A$ determines $Z_i$, so $H(Z_i\mid A)\le h_2(D_i)$. Since the best estimates have mean error at most $D$, conditional subadditivity and concavity give
$$N-L\le H(Z\mid A)\le\sum_i H(Z_i\mid A)\le N h_2(D).$$
The first inequality uses $H(A)\le L$. Invert and use $G_N=(1+\gamma(1-2D))/2$. Conditioning on the correctness of the chosen sign gives the terminal identity. ∎

**Achievability.** For $0<R<1$, choose $h_2^{-1}(1-R)<\delta<1/2$. A ball of radius $\lfloor N\delta\rfloor$ contains at least $\binom{N}{\lfloor N\delta\rfloor}=2^{Nh_2(\delta)+o(N)}$ sign words by Stirling's formula. Draw $2^L$ independent uniform centers for an existence proof. Each input word has probability at most $\exp[-2^{N(R+h_2(\delta)-1)+o(N)}]$ of being missed. Even the sum over all $2^N$ words tends to zero. A covering list therefore exists. Use the first covering index for $Z$ and read its reconstruction at $I$. Then $D\le\delta$. Let $\delta$ decrease to the inverse entropy value. Rate zero uses a fixed sign and rate one stores $Z$ verbatim. ∎

A full covering list is potentially exponential. A fixed interpreter can enumerate candidate lists in lexicographic order and check coverage, avoiding hidden table-dependent advice, at prohibitive work. For any fixed tolerance and interior rate, pick a sufficiently large **fixed** block length $b$ using a slightly smaller rate than $R$. Apply the same cover independently to blocks, ignoring fewer than $b$ tail symbols. The total index length fits $\lfloor NR\rfloor$ for all sufficiently large $N$. Tail error contributes at most $b/N$. The decoder addresses one block and one position. A stored list with $K$ centers costs $Kb$ fixed bits, construction and validation must be charged, naive encoding costs $O(NK)$ bit comparisons and retrieval up to $O(b)$ bit reads plus addressing. For fixed tolerance this is linear preparation with possibly enormous constants. If the shared list enters the storage cap, the rate slack absorbs that constant for sufficiently large $N$. With address arithmetic charge the actual index operations. No optimal wall-time conclusion follows.

## A bound for one fixed table

For a fixed finite set of decoder descriptions of length at most $s$ chosen independently of the table, and $0\le\delta<1/2$, all but a fraction at most
$$2^{s+1+L-N(1-h_2(\delta))}$$
of first tables have the following property. No such decoder with any $L$-bit artifact has mean qualification at least $1-\delta$, even with perfect preparation. This includes stochastic decoders.

**Proof.** Fix a code and artifact. Let $u_i\in[-1,1]$ be the expected emitted sign for address $i$. The desired event implies $\sum_iF(i)u_i\ge N(1-2\delta)$. For a uniform table and $t>0$ the exponential moment is $\prod_i\cosh(tu_i)\le(\cosh t)^N$. Markov's inequality gives $(e^{-t(1-2\delta)}\cosh t)^N$. Taking $t=\frac12\log((1-\delta)/\delta)$ yields $2^{-N(1-h_2(\delta))}$, with the limit at zero distortion. Union over descriptions and artifacts gives the bound. Random preparation mixes artifacts and cannot exceed their best value. ∎

For exact decoding and full storage, a direct scan copies all signs into the artifact. It qualifies for all addresses on every fixed table. A short unassisted decoder with no table access fails on the hard tables above. For a simultaneous choice of the same tables satisfying Theorem 2 and this bound, require that the two upper bounds on exceptional probabilities sum to less than one and let the decoder use the other tables only as independent side data. Conditioning on them preserves the argument.

## What kind of improvement is this?

The observation changes the future constructor profile before any particular request is known. At zero rate even perfect local knowledge cannot cross the retention boundary in this family. At full rate poor next-token reliability limits expected qualification to $(1+\gamma)/2$. A weak suffix executor attenuates every gain by $\eta$. Thus knowledge quality, retained structure and downstream competence have separate roles in the same formula.

A new task-specific theorem is not learned from nothing. The first table already resides in the model. In this incompressible family a uniformly successful constructor must retain nearly the entire table. A response cache and a program realizing exactly the same conditional behavior cannot be separated by success probabilities alone. A claim of abstraction requires an extra structural promise or a resource separation. For example, if $F(i)$ is constant on $k$ known classes and decoding is exact, one query and one bit per class suffice. Conversely $2^k$ possible class assignments require at least $k$ retained bits to serve every address perfectly, since two assignments sharing a state differ on some requested class. The partition and its lookup cost must also be available. This identifies precisely what structure permits reuse.
