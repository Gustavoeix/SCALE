# SCALE V · Emergent mathematical intelligence

[Theory, proofs and priority](theory.md) · [First trial freeze](freeze.md) · [Raw observations](test.jsonl) · [Summary](result.txt) · [Supplementary protocol](transfer.md)

## Main finding

A structural filter improved the observed first choice of a small language model over its unassisted choice. It did not demonstrate any value beyond elimination of alternatives. A deterministic solver using the same public problem statement solved every item. For this family, deploy the exact check first. There is no evidence for an increase in general intelligence or equivalence to ten agents.

### First real inference trial

Qwen2.5-0.5B-Instruct, Q4_K_M, ran locally on CPU with fixed weights via llama.cpp b5046. This is a controlled single-token test of first-lemma recognition. Each of 16 generated items asks which signed linear form is unchanged by two possible translations. The text varies between stock changes and movement of a point. These are two presentations of one mathematical family. Options are permuted. A grammar constrains every answer to one of four letters. No proof text was sampled. Each answer selects a candidate lemma whose validity can be checked exactly. There is no subsequent conversational correction.

The assistant filter sees only the options and first public move, never the second constraint or the evaluator's key. It evaluates the first conservation equation, leaving two letters. The evaluator independently checks both conditions after sampling. The generator and checker share code, so a separate text-based solver was also used. Generation seed 2 was used for development. The four-arm test and ten-draw subset were frozen at 667a70a before evaluation. The repeated seed across arms within an item is intentional. The pilot was not powered for a significance claim.

|Condition|Correct / 16|Input tokens|Elapsed seconds|
|---|---:|---:|---:|
|Unassisted constrained selection|5|1136|8.372|
|Fixed worked example|4|1360|9.892|
|First-move hint in text|8|1232|8.812|
|Hard mask from the same move|7|1136|8.491|

The hint won four pairs and lost one. The directional criterion was met. The two-sided exact sign test conditional on the five discordances gives 0.375 under a fair independent sign null. The mask failed the predeclared criterion of exceeding eight correct. Uniform random selection among the two survivors has expectation eight. Even a partial deterministic certificate can carry more useful information than model inference in this regime. The fixed example is a prompt control, not a retrieval engine. The mask uses the same prompt length and decoding budget as base. The hint uses extra input. No claim of equal FLOPs is made.

Ten unassisted draws per item on four prespecified items included the base draw. All four contained a valid candidate. A perfect Best-of-10 verifier therefore gets 4/4. Plurality, breaking ties by first occurrence in base then seed order, is reported in supplementary.txt. These are ten fresh seeded samples with cache reuse disabled on one model server, not ten independently trained models, deployed replicas or independent chains of reasoning. Total primary workload was 100 calls, 7,420 input and 100 output tokens, approximately 54.97 seconds. The four development calls are separate. The server reports one generated token and no exposed reasoning-token counter. Internal computation is not zero. RSS sampled during inference was approximately 600 MiB including server and mapped weights, not a peak measurement.

### Algorithmic control

verify.py parses the two triples and signed choices from the public template, constructs the signed graph and reads off the unique normalized assignment. It returned 16/16 in 76.2 microseconds per entire batch at the median of 101 warm runs, excluding model load and dataset acquisition. It is specific to the grammar and mathematical domain. The simple alternative of checking both rows on all four candidates also solves every item. This prevents attributing the combined pipeline's competence to the model. signs.py checks the factorized solver against 200 brute-force enumerations and 48 minimally inconsistent cycles. These are theorem checks rather than independent inference trials.

### Reproduction

Use the official [weights](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/qwen2.5-0.5b-instruct-q4_k_m.gguf) (Apache 2.0), verified SHA-256 74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db. The archive excludes weights and binaries. Use [llama.cpp b5046](https://github.com/ggml-org/llama.cpp/releases/tag/b5046) Ubuntu x64 build, commit 74d4f5b0. The server's generic model alias is not the loaded weight identifier. Two Python wheels failed because of a missing musl dependency. The actual adapter uses the native local server via HTTP and Python standard library.

    LD_LIBRARY_PATH=. ./llama-server -m /tmp/qwen.gguf -t 2 -tb 2 -c 1024 --port 8493

From V in another terminal, run the following commands. Hardware and sampling implementation can change outputs. The analysis commands use archived observations.

    python -B pilot.py test > /tmp/repeat.jsonl
    python -B combine.py > /tmp/repeat-transfer.jsonl
    python -B analyze.py
    python -B supplementary.py
    python -B signs.py
    python -B verify.py

The main timer includes filtering, request serialization, inference, response decoding and answer check, excluding item generation and logging. The transfer timer covers inference round trips only. Model download, startup, experiment development and controller overhead outside these timers were not profiled. No training. The broad prior-cycle symbolic benchmarks are not pooled with model scores. No additional research agents, remote model calls or HORIZON changes were used.

## Transfer, emergence and MIAT 0.5

A second protocol frozen at 51b07a4 changed the shared coordinate from y to x on eight fresh items. This is a small topology shift within the same family. Direct selection scored 2/8, the hint 3/8, the tree-style split and rerank 1/8 and recombination of two local selections 3/8. The last procedure reads the y sign of one proposal and z sign of the other, which is valid when the corresponding local conditions hold. The two local models are calls to the same weights. The recombination used twice as many forward requests as the hint without higher coverage. These are restricted tree and graph controls, not reproductions of full Tree or Graph of Thoughts. The supplementary analysis initially expected 56 records instead of 56 calls plus eight score records. The reader was corrected without changing outputs. [Raw transfer data](transfer.jsonl). Across both tests there were 156 calls, 11,332 input tokens and 156 output tokens. The separate development calls are excluded. Primary ten-draw plurality was 0/4. A correct proposal in the set is not sufficient to select it.

For fixed distribution, checker and full resource ceiling B define V_H(B) as the supremum of expected accepted utility over uniform policies using H. Efficiency shifts cost at fixed utility. Competence shifts utility at fixed cost. Discovery requires producing a witness without being handed a list. Diversity counts distinct checked consequences or directions of independent evidence. Generalization and transfer require success on withheld distributions and changes of representation respectively. Here choices were supplied, so only recognition and a narrow transfer were tested. The interaction V_AB−V_A−V_B+V_empty must use identical budgets. A path requiring two missing signs illustrates unit positive interaction for the binary utility of certifying a fixed endpoint ratio without guessing when each component has access to just one link and the joint policy can afford both. Neither component determines the ratio. With one redundant parallel link the interaction is negative. These are restricted-class examples. No unrestricted superadditive intelligence claim follows.

Operational emergence should require a new verified output class under the joint budget, an impossibility or adequate control for every constituent, a gain over a simple symbolic substitute and replication under withheld structure. The signed network exhibits the first two under restricted access. It fails the stronger evidence standard. Each new edge can cascade into many cross-component relations but there are at most n−1 independent merges. The apparent number of discoveries can grow quadratically while the independent information grows linearly. A single incorrect bridge can invert every cross-component conclusion. The cut analysis in [theory](theory.md) addresses this failure. The proof space is a quotient by component orientation and the path product compiles intermediate deductions. This is a specialization of balance propagation and constraint solving, unlike genetic crossover it requires no evaluation population. Unlike equality saturation it stores relative transformations, which can also be encoded in weighted union-find. No new universal representation mechanism is asserted.

## Transfer decision and SCALE VI

* Experimental core candidate, domain restricted: signs.compile_laws(n, edges) accepts n positive and zero-based signed edges in range. Validate input externally. Returns count and component decoder or zero and no decoder. Use only for verified paired changes with equal magnitude. O(n+m) graph work plus big-integer output. Abort on malformed input, inconsistent constraints or unsupported guards. Independently replay all transitions and boundary cases. Never project a general problem onto this family silently.
* Text hints remain exploratory. Disable when a direct proof is cheaper, or when the mapping, hypothesis coverage or answer order is uncertain. Hard masks failed their criterion. The extra tree calls and recombination have no demonstrated deployment advantage. The robustness theorem is analytical. No integration is recommended outside a shadow trial.
* The constrained pilot leaves open free-form proof discovery, genuine retrieval, full search baselines, equal physical compute, replication across models, nonlinear obstructions and an independently designed benchmark. An open conjecture pilot was deferred because this calculus does not certify a relevant advance. Next prioritize answer-free invariant synthesis, blinded paraphrases, randomized sham hints with matched token counts, a verifier-only baseline, and disjoint proof families. Require the model to add value beyond the filter. No claims about frontier model behavior follow.
