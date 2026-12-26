# Foundations of MIAT 0.7

## The object being compared

A world $x$ specifies a mathematical task, public statement, latent facts, legal replies to queries and accepted witnesses $W(x)$. An evaluation law $\mu$ is fixed before choosing an outcome. A checker defines a bounded payoff $u(x,w)\in[0,1]$, usually membership in $W(x)$, with failure worth zero. Soundness relative to the intended mathematics is a separate hypothesis. An evaluation checker becomes an information source if its replies are available during reasoning.

Fix the stochastic kernel $M$ of model responses, including its decoding interface. No weight update is allowed. An interface $H$ declares observations, legal operations, initial advice, machine, prices, controller descriptions and stopping rules. A uniform policy is one program selected before the world, with no access to its identity except through legal observations. Its code and tables count toward the description allowance. A finite list of policies is a legitimate restricted interface. Unbounded advice on a finite domain would allow lookup.

A reasoning state is the accessible record of observation history, live workspace, certified dependencies, persistent library and remaining resources. Full histories always suffice. A compressed state requires a proof that the discarded distinctions are dispensable for the proposed continuations. An intellectual operator is a typed transition kernel on such records with explicit observations, resource use and output obligations. A deterministic lemma rule is a point mass. A trajectory is a legal sequence of applications ending in a witness, refusal or exhaustion. A reasoning network represents alternatives and shared dependencies. Only executed operations consume work, including constructing that network.

Use a vector of hard caps $B$ unless specified. Add sequential work, communication, oracle and model calls. Count maximum simultaneous storage, including persistent data, and charge critical-path latency under declared hardware. Pay for selection, unsuccessful attempts, representation changes, verification and output. A library built once for a batch is charged once to that batch. Amortization requires a declared reuse horizon. Information resources specify channels and what each sees. Alphabet size alone does not specify information content. Bits, time and memory have no implicit exchange rate.

**Representational complexity** for an observation map and family of required answers is the minimum worst-case message length among legal encoders paired with a decoder meeting the specified loss and decoder budget. Fix the codebook cost separately. **Inferential complexity** is the Pareto-minimal resource set for uniform policies attaining a specified utility with a given representation. For scalar work use the infimum, possibly infinite. Both definitions quantify over programs defined independently of performance. Their computability is not assumed.

## Competence and attribution

For each legal policy let $a_\pi(x)=\mathbb E[u(x,w)\mid x,\pi]$. Competence is $\mu a_\pi$. The frontier is
$$V_H(\mu,B)=\sup_{\pi\in\Pi_H(B)}\mu a_\pi.$$
Effective intelligence is the family of these values over declared tasks, distributions and caps. For a deployed controller use its own profile. A task family that demands construction measures discovery only when the witness is absent from supplied material. Verifying a proposed witness defines another task.

Amplification at a coordinate means a strictly positive frontier difference under the same caps and evaluation. **Structural amplification** further holds the initial information and observation rights fixed and accounts for all external computation. This compares restricted policy classes. A profile improvement requires weak dominance throughout the specified family and strict gain somewhere. It claims nothing about excluded domains. A change to the law of available evidence is knowledge augmentation. More admissible branches are search expansion. Lower cost for an existing computation is acceleration. Lower minimum work for an achievement level is reasoning compression. These causes may coincide. Outputs alone generally cannot distinguish them.

Structural knowledge is a representation with a justified rule specifying the continuations or certificates it preserves on a domain. Transfer applies that rule through a checked map to a target domain. Transfer has positive net value only if the target frontier or total cost improves after all charges. Recursive amplification is repeated frontier improvement when a fixed update rule uses checked outputs to change future accessible policies while retaining $M$. State the source of each new observation and the cost of updating. Free cumulative memory is a resource change.

## Minimal commitments

1. **Semantics.** Worlds, observation laws and acceptable outputs determine which histories can be distinguished and which outcomes matter.
2. **Feasibility.** The typed operations, admissible controllers and resource ledger determine which distinctions can be used and how operations compose.

Neither determines the other. Keep a two-world observation process fixed and change from a common acceptable witness to disjoint answers. The value of discrimination changes. Keep distinct visible labels and unique answers fixed and change the cost of the only permitted decoding instruction across the cap. Attainability changes. This is a separation of modeling inputs, without a claim of axiomatic independence in all possible formalizations. Optimization follows from asking for the best attainable performance. Closure, knowledge accumulation and quotienting are additional structures that require specific hypotheses.
