# Derived architectures

These are mathematical specifications for possible PRISM use inside HORIZON. The common interface is a checked continuation with typed preconditions, legal observations, a resource reservation, and a certificate of what follows upon success. A continuation can be a proof compiler, a fixed model call followed by checking, or a complete adaptive policy. No integration is made here.

## Offline construction of a finite instruction library

**Contract.** Given a finite exact support table and integer work charges, Theorem 6 gives an optimal finite feedback library for the full-guide model. If only a summary is visible to the guide, first require every selected continuation to serve its whole observation cell. For feedback over cells, assume the past summaries are revealed and correctness is required cellwise. Keep the selected continuation's own permitted access to the current task. No uncontrolled state may persist between continuations.

> For an index allowance K, begin with K copies of the full budget C.  
> At each positive remaining horizon, enumerate all affordable allocations of the surviving indices by price bin and continuation, allowing discards.  
> Retain an allocation exactly when every next observation has a feasible residual histogram. At zero horizon demand a survivor.  
> Reconstruct a tree by pasting the retained suffix allocations within equal-price bins. Find the smallest feasible K by monotonicity.  
> Given the actual observation word, send a surviving index. With no authorized guide, require a separately costed selector or abstain.

For $m$ observations, $d$ continuations, horizon $n$ and fixed $K$, at most $(n+1)(K+1)^{C+1}$ table entries suffice. Each has at most $(K+1)^{(C+1)d}$ candidate allocations, each requiring $O(m(C+1)d)$ integer operations to form children plus table access. Store an allocation per successful entry. This counts integer operations on counts of size $O(\log(K+2))$ bits with separately represented prices. If every observation admits a continuation costing at most $C/n$, then $m^n$ indices suffice by direct enumeration. Search up to that bound by doubling and bisection. Otherwise repeating the offending observation is impossible. A naive selector can follow all $K$ indices for $n$ steps using the tables and deterministic within-bin ordering, with $O(n(K+(C+1)d))$ operations plus lookups and observations. The feedback decoder can track the same names or use the rank of its own index within a bin. Transmit $\lceil\log_2 K\rceil$ bits for a fixed-width index. Add table construction, selector, feedback, transmission and actual checks to deployment costs.

This solves a representation problem that is implicit in I's shared certificates and IV's compatible potentials. Each possible potential is a continuation only when its support and price are certified. The optimality statement concerns advice count, conditional on the menu. It confers no efficient way to enumerate all such potentials. A stochastic generator with unknown support cannot be silently treated as an exact continuation.

## Online selection and persistent closure

**Contract.** If a full-word selector is unavailable, Proposition 4 gives a different controller for finite observable histories. Assume known transitions, a fixed prior, valid conditional beliefs, and legal contingent action choice. Include the library and the costs of discovery, validation and retirement. Charge planning separately or reserve room for it first.

> Form the finite history tree with refusal as a legal terminal choice.  
> Collapse only states preserving terminal utility, allowed actions, charges and transition probabilities into successor blocks.  
> Compute the old continuation value by backward induction.  
> Set terminal incremental value to zero. At each preceding state choose the feasible action maximizing its old-value residual plus expected successor incremental value.  
> Admit a derived rule only with a checked implication on the current domain. Close under sound rules. Include the resulting memory and lookup charges in the next state.

For each state, substituting $U+\text{increment}$ into the extended Bellman equation gives this recursion exactly. The quotient is valid by induction because each candidate expectation and maximum agrees within a block. With $N$ states and $E$ action-successor incidences on the unfolded acyclic graph, the two passes require $O(N+E)$ arithmetic operations and $O(N+E)$ storage including transitions. Building the graph can be exponential in horizon. For an explicit finite Horn library with $L$ premise and conclusion incidences, a queue and unsatisfied-premise counters scan each incidence once per complete monotone saturation, plus the work to instantiate and verify rules. Removing premises requires rebuilding or dependency tracking. Arbitrary real probabilities require a separate precision model.

The old-value residual alone is an unsafe greedy score. Use the full recursion or the error bound of Proposition 4 for a specified policy. For a baseline and candidate on the same reserved planning budget this yields a conditional improvement certificate. If only the candidate pays setup, compare against the baseline at its unreduced cap. Unknown transitions or unsupported belief approximations remove the guarantee.

## What is unified

II's context checks and III's observable closure supply candidate state equivalences. IV's proof paths and V's signed components supply continuations. VI's transported refutations restrict admissible supports. The offline construction prices how many instructions these objects require. The online construction prices how to obtain useful instructions from available observations. Either can be a subprocedure of the other when its full state and cost appear in the enclosing problem. No universal optimal merger follows. In particular, the offline planner's task word must never be passed to the online selector unless it actually observes that word.

**Alternative to a full offline library.** Section 7 of THEOREMS justifies greedy covering of logarithmic blocks when a guide sees the complete word, the menu is fixed and rational, and polynomial setup is affordable. For block length $l$ put $A=|X|^l$ and $D=|J|^l$. A direct table uses $O(AD)$ incidence bits, $O(lAD)$ work to form, and at most $O(A^2D)$ counting operations for greedy scans, since each step removes at least one word. Storing the first covering index per word permits an indexed encoder. This controls asymptotic rate and avoids exponential full-horizon storage. It does not retain exact finite-horizon optimality.
