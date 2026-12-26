# SCALE VI — Beyond Intelligence Scaling

[General intelligence amplification and MIAT 0.6](theory.md) · [Prior work, retrospective and PRISM decision](audit.md)

**Finding.** No tested system establishes model-specific intelligence amplification. On the most demanding construction panel a single model proposal followed by verified closure decided every instance. Replacing the proposal by zeros preserved every decision and removed nearly all latency. The strongest evidence concerns which failed proposals can teach a solver something useful. Transporting their obstructions solved two additional held-out instances under a fixed candidate ceiling at higher total runtime.

## Intelligence Amplification Lab

Two interventions probe different bottlenecks. In the first the model must discover a nonlinear law. In the second it supplies a starting point and a deterministic process discovers exclusion rules. In both cases we remove the proposal or replay the same decoder to isolate its contribution. The unit of inference is a task, never a branch. Panels are small, deliberately selected and correlated. All reported effects are descriptive.

### Can reducing the target improve the first mathematical insight?

[Design](freeze.md) · [Problems and references](problems.py) · [Client](run.py) · [Decoder](engine.py) · [Small](small.txt) · [Larger](big.txt)

Given a natural-language counting problem and two metered totals, generate a rational polynomial in n valid at every positive integer. The meter adds an unknown affine term. The core arm receives only the counting question. After generation the same two measurements complete every proposed polynomial by Proposition 1. This separates finding the correct higher-degree terms from fitting the meter. It also gives a symbolic tool to every comparison. We used bounded polynomial syntax with constant division and exact coefficients. Invalid outputs fail. The grammar and prefilled answer format constrain all arms, including pure. We checked accepted arithmetic with SymPy and the reference functions against explicit values through n=19. Finite point checks alone would not establish the semantic correctness of the word problems.

|0.5B primary, 16 tasks|Parsed|Exact raw|Exact after completion|Input / output tokens|Seconds|
|---|---:|---:|---:|---:|---:|
|Direct|10|0|1|1057 / 233|13.76|
|Core|13|0|1|727 / 193|10.48|
|Interpolation hint|15|0|0|1231 / 147|13.02|
|Double output cap|10|0|1|1057 / 292|15.07|
|Fixed example|11|0|0|1361 / 252|16.29|
|Lexical retrieval|11|0|1|1287 / 237|15.44|

Completion rescued item 8 for direct and item 11 for core. The second success lies in the harder stratum (1/7 versus 0/7). A switch in which example succeeds cannot establish a reliable improvement. On four affine controls a zero core solved all four. Direct and core with correction solved three and two respectively. Always proposing n² solved 4/16 nonlinear cases. A benchmark-aware [keyword rule](baselines.py) specified before scoring solved 12/16. Its prior access to problem types makes it an in-domain challenge control.

On the frozen 1.5B subset both arms parsed 9/10 nonlinear tasks. Direct plus completion scored 0/10. Core plus completion solved the sum and sum-of-squares cases (2/10), tying n² in count and trailing the keyword rule (8/10). On two affine controls completed scores were 1 and 2. The larger model showed two paired gains and no losses on nonlinear tasks. Even under independent fair signs conditional on discordance the one-sided probability of two such gains is 1/4. The primary screen failed for both models.

For items 0, 2, 10 and 14 on 0.5B, plurality and public-fit selection at 2, 5 and 10 samples each solved zero. Even retrospective reference selection after completion found zero. Factor and expand branches followed by a revision also failed. This is a minimal branching and merging control. Full Tree of Thoughts, Graph of Thoughts and communicating agent systems remain untested. A vote over formulas also has narrower scope than self-consistency over generated explanations.

### Can one seed produce a family of useful proof steps?

[Design](freeze_graph.md) · [Solver](ramsey.py) · [Trace](graphs.jsonl) · [Summary](graphs.txt) · [Exhaustive census](census-fast.txt)

Generate the distance colors of a circulant graph avoiding two prescribed monochromatic cliques. One failing clique gives a lemma about every assignment agreeing on its support. Unit multipliers generate additional lemmas. The center rule follows the more populous conditional branch of the surviving set, breaking ties by the seed. Compare methods at 48 proposed colorings per item on twelve orders from 16 to 37. Empty means certified exclusion within the circulant class. Open means the budget ended. A witness is primary and a decision includes either a witness or exclusion.

|Initial state and operation|Witnesses|Empty|Open|Checks|Solver ms|
|---|---:|---:|---:|---:|---:|
|Qwen 0.5B, singleton rejection|1|0|11|575|313.2|
|Qwen, support exclusion|3|2|7|447|305.2|
|Qwen, exclusion and center|4|2|6|426|291.1|
|Qwen, unit orbits|4|8|0|182|204.0|
|Qwen, unit orbits and center|4|8|0|134|170.5|
|Zero, unit orbits and center|4|8|0|164|215.8|
|Random, unit orbits and center, mean of five|4|8|0|168|203.3|
|MiniSat22 plus orbits, exploratory|4|8|0|158|150.7|

Add 9.55 seconds of inference to each Qwen row for standalone deployment. No primary seed was valid. Exhaustive enumeration found precisely four feasible tasks. Symmetry materially improved decision coverage over support exclusion. Adding center saved 48 checks on model seeds but **cost** eight on zeros. The [SAT challenge](challenge.txt) decided six without symmetry and twelve with it. This weakens any attribution to dense bitsets or to the model. Model-specific value failed its prespecified test.

### Does independent exploration compensate for fragmented evidence?

[Extension](repeat.md) · [Implementation](portfolio.py) · [Measurements](portfolio.txt)

Among 120 sampled colorings, 109 distinct task–coloring pairs yielded zero direct witnesses. Each solver starts fresh. Split 48 checks evenly with remainder assigned in order, without recycling unused checks. Alternatively grant 48 per draw. All solvers run even after a success.

|Draws per task|Split decisions / witnesses|Split checks|Natural decisions / checks|Inference seconds|
|---:|---:|---:|---:|---:|
|1|12 / 4|134|12 / 134|9.55|
|2|11 / 3|251|12 / 278|18.33|
|5|8 / 3|477|12 / 786|43.81|
|10|3 / 2|560|12 / 1628|86.69|

This measures a cost of restarting under one allocation. An adaptive portfolio could preserve all prior exclusions. Neither model tokens nor total work are equalized by the split. Multiple samples share the same weights. The result gives no estimate of equivalence to ten independent experts.

### What transfers between different mathematical instances?

[Protocol](transfer.md) · [Executable](transfer.py) · [Raw observations](transfer.txt) · [Independent counts](withheld.txt)

A second freeze after the primary study withheld ten previously unused orders from 19 through 36. The solver learned 160 colored vertex templates from the first panel with deterministic initial state. It re-instantiated each compatible rule under all multipliers injective on that template. Proposition 2 explains why local injectivity suffices even without a global symmetry. The map family is supplied. The forbidden supports, their sizes and combinations arise during search.

|Policy|Decisions|Checks|Marginal ms over ten|Setup ms|
|---|---:|---:|---:|---:|
|Cold unit group|8|250|234.0|0|
|Local injectivity|9|200|212.9|0|
|Local and transferred|10|86|362.8|212.7|

Local lifting certified emptiness at order 30. Transfer found a (5,5) witness at order 36 on check 37 where both cold variants and both SAT variants stopped unresolved. Color distances 2, 3, 5, 6, 8, 9, 13 and 14 red and every other distance blue. [Independent validation](validate.py) examined all five-vertex subsets and checked every other transferred construction. A second [exhaustive census](withheld.py) verified all ten outcomes, including 102 admissible vectors at order 36. This is a finite synthesis exercise with no claim of a new Ramsey bound.

At order 34 all three needed at most 15 checks. Transfer processed 2,640 support instances versus 208 cold, increasing runtime from 21.9 to 82.2 ms. Even excluding setup, the library failed its speed criterion. The local variant deserves replication. The change of order tests transfer within a representation, leaving cross-domain generalization open.

## Resource ledger and reproduction

312 evaluation requests comprise 168 small formula calls, 24 larger formula calls and 120 small graph calls. Server counters total 20,394 input and 4,156 generated tokens. Recorded intervals sum to about 265.4 seconds before graph search. Four additional development calls are outside the test ledger. No training or access to latent states. Unobserved internal compute, startup, downloads, imports, dataset preparation and offline evaluation are outside those timers. Formula timing includes prompt selection, HTTP round trip, parsing and correction. Graph inference and solver work are separate. Independent censuses are audit costs. Portfolio timings include direct checks. Server resident memory samples were 635,688 and 1,839,272 KiB, respectively. Separate Python allocation peaks for individual model-seeded orbit-center solves reached 1,228,120 bytes ([record](validation.txt)). These measurements do not identify peak system memory, FLOPs or energy. Single wall times on a shared two-core CPU with 8 GB RAM are sensitive to concurrent work. Equal output caps and equal checker ceilings are distinct partial controls.

Run inside VI with Python 3.12 and SymPy 1.14. Use a clean copy for new data. The following replay uses recorded generations.

```sh
python -B checks.py small.jsonl big.jsonl
python -B score.py small.jsonl
python -B score.py big.jsonl
python -B graphs.py
python -B audit.py
python -B portfolio.py
python -B transfer.py
python -B validate.py
python -B withheld.py
# Optional comparison with python-sat==1.9.dev27
python -B challenge.py
```

For fresh generation use llama.cpp b5046 Ubuntu x64 CPU and official Qwen2.5 Instruct Q4_K_M weights. [0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF) SHA256 `74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`, [1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF) `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`. Launch each server separately using `llama-server -m FILE -t 2 -tb 2 -c 1024 --port PORT`. The clients set seeds, temperature 0.65, grammars and no prompt caching. Numerical reproducibility across backends is uncertain.

```sh
python -B problems.py > public.json
# Small server on 8493
python -B run.py > small.jsonl
python -B ramsey.py sample > seeds.jsonl
python -B repeat.py > repeats.jsonl
python -B ramsey.py test > graphs.jsonl
# Larger server on 8494
PORT=8494 python -B run.py big > big.jsonl
```

## SCALE VII priorities

1. Freeze a comparison between local lifting, divisor-indexed unique supports, adaptive evidence sharing and incremental SAT. Match wall time and memory on new orders. Include compilation and failed selection. Reject transfer if sparse indexing still loses net time at matched decisions.
2. Use independently authored natural-language tasks with multiple nuisance spaces and remove the supplied decomposition. Require the generated representation to beat identically corrected direct answers and a strong solver without model access. Measure raw first insights and full proofs separately.
3. Escalate to stronger models and communicating teams only with identical public feedback and budgets. Test repeated library promotion on successive unseen families with rollback. A single transfer generation cannot identify sustained recursive gains.
