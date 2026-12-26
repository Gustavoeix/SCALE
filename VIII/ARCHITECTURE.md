# Architecture derived from MIAT 0.8

A single state can carry the observed record, remaining budget, typed proof events, current instruction and a revision layout. No node needs a separate model. A fixed kernel may be a primitive operation when its costs and reliability are represented. The following is a specification for a possible PRISM subsystem within HORIZON. It is conditional on a trustworthy mathematical interface. There is no claim of a general-purpose compiler for informal problems.

## 1. Construct representations from legal operations

For finite explicit states, start with blocks of identical required outputs. Refine by action enabledness, charges and successor blocks until stable. Use [the factorization criterion](OPERATOR_ALGEBRA.md). Two states in a valid quotient can never be split by one round if they were together before, since their actions and successor classes agree. Induction proves the stable partition is coarsest among these exact labeled quotients. At most $s-1$ strict rounds occur for $s$ states. Sorting signatures of $a$ deterministic actions per state takes $O(as\log s)$ comparisons of individual entries per round for $a\ge1$ and fixed-size entries, using $O(as)$ space. Materializing the state graph and proving correspondence with the task are prior costs. A representation preserving only current answers fails for future revisions.

For a proof hypergraph attach the antichains of E to the obligations. At a binary combination of lists of sizes $l,r$, form at most $lr$ candidate event sets. With $D$ event bits, naive dominance removal costs $O(D(lr)^2)$ bit operations and $O(Dlr)$ temporary bits. Store references to the chosen rule and child certificates. This charges shared proof work correctly under E. Bounded storage with eviction requires an explicit scheduling state.

## 2. Generate a charged instruction

For a finite admissible test interface, use B to form the feasible leaf-cost vectors at the remaining cells. Test C can reject a branch whose lower bound exceeds the remaining allowance when its dual weights are actually available. The scalar trace recursion is permitted only when complete transcripts cross the interface. With at most $2^{|X|}$ cells, $t$ tests per cell, test arity at most $z$, and at most $L$ vectors per child, up to $tL^z+|J|$ candidates per cell require consideration. Each costs $O((z+1)|J|)$ comparisons before pairwise dominance filtering. These are explicit-table bounds. The planner must pay to obtain the tables and may decline construction when they are too large.

Use D to turn a strict rate–work target into a reusable finite decision table. A concrete formal procedure follows.

> 1. Reserve preparation, transient storage, dispatch, checking and output costs. Reject an unaffordable table before deployment.
> 2. Given a verified table and its current node, acquire only the prescribed observation or perform the prescribed internal operation.
> 3. Follow the observed branch. At a leaf, issue its continuation and check its certificate. Advance the table by the delivered instruction, with no hidden side channel.
> 4. At a window boundary emit the assigned index if a compressed interface is required, reset the local state and retain only authorized knowledge.

A range code with delayed emission needs a decoder allowed to wait for the window. Immediate output may require more bits. Detection of an unexpected test outcome or failed proof invalidates the exact guarantee. Refusal is safer than propagating an uncertified entry and counts as failure. The existence proof of A alone gives no practical bound on the decision table.

## 3. Maintain the constructor

If the chosen proof factors as an ordered associative product, store the balanced tree for worst-case edit latency, or use F for a known demand law. For unknown stationary independent revisions use G only when expected cumulative work is the objective and the redesign fits the resource reserve. Rebuild the path on each edit. At scheduled redesigns compute interval masses from counts, solve the interval recurrence, construct the new tree and publish only after checking the new root. Keep the previous version live until publication. The $O(d^3)$ design cost, $O(d^2)$ words of planning space, logging, version overlap and path charges are specified in F–G. Under a mandatory hard latency target, constrain all chosen layouts by depth and charge any rebuilding within that target or disable adaptation.

## Interface between guarantees

The controller may use E to compute the charge for an individual checked action, B to order observations, and F to change the next action table. To apply A across a redesign, either freeze the library for a window and pay for reset, or include every possible library state in the policy and prove its concatenation assumptions anew. A changing hidden library does not qualify automatically. Under a fixed library, valid quotient, certified local transitions and a successful checked composition rule, induction over executed steps preserves correctness. The complexity commitments are cumulative. The practical benefit of combining the components on unrestricted mathematics is conjectural. No HORIZON or PRISM code is changed.

For causal switching within one fixed menu, the quantitative lemma in Section 6 of THEOREMS replaces full window trees by a table keyed by a clock and two rounded resource deficits. These evolve by stored increments on observing the delivered label. The state bound is polynomial in inverse slack. Count each transition lookup and reset, reserve space for the table and use a separate code if the output is to be transmitted. The private memory lemma permits carrying auxiliary histories without lowering the converse as long as the menu and prices stay fixed.
