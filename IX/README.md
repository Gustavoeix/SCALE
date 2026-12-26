# SCALE IX · Competence geometry for language models

MIAT 0.9 continues [VIII](../VIII/README.md). A fixed model can gain effective competence when a legal change of presentation redirects probability toward successful continuations, and the new success profile crosses a boundary the model and external controls could not reach separately. An easier explanation may be that the external algorithm solved the task. This chapter gives sufficient tests for distinguishing those accounts under explicit assumptions.

|Document|Principal contribution|
|---|---|
|[MIAT](MIAT.md)|A hierarchy of attainable solution and constructor profiles. Equal mean competence can hide different abilities to produce reliable future solvers.|
|[Geometry](GEOMETRY.md)|An exact test for moving a simultaneous frontier, a signed token-level decomposition and an upper bound from changes in logits.|
|[A fixed attention model](MODEL_SEPARATION.md)|An explicit sign-composition task with an exact accuracy cutoff. A stronger external control destroys the separation.|
|[Higher-order capability](HIGHER_ORDER.md)|A second separation with full input access but bounded task-specific advice. Publishing an operator for future inputs differs from supplying the current answer.|
|[Constructor capacity](CONSTRUCTOR_CAPACITY.md)|A rate bound separating extraction noise, retained bits and the competence of the downstream language model.|

## Scope and priority

The chapter is deductive. No inference experiment, benchmark, external reasoning model or implementation was used. The two networks are analytical constructions. They establish no comparable property of Astra or another pretrained model. Their weights remain fixed within each problem family. Precision, access rights and the cost of prior knowledge matter.

The geometry uses finite minimax and the performance-difference argument of [VII](../VII/THEOREMS.md). The local logit bound is a finite likelihood-ratio inequality related to the Hilbert projective metric. The constructor ordering uses ordinary stochastic dominance. The storage law specializes indirect rate-distortion for a noisy binary source, with a counting proof for fixed tables. Relevant antecedents include Kakade and Langford, *Approximately Optimal Approximate Reinforcement Learning* (2002), Shannon, *Coding Theorems for a Discrete Source with a Fidelity Criterion* (1959), and Dobrushin and Tsybakov, *Information Transmission with Additional Noise* (1962). The description argument is a counting lower bound. The synthesis and constructions make no bibliographic priority claim.

## Unresolved questions

* Can one certify useful token-value alignment from affordable local proof obligations, without knowing a complete proof or evaluating the entire generation tree?
* For an explicitly specified mathematical family, can an unmodified pretrained kernel be shown to supply a necessary computational contribution against a strong unrestricted-read controller without encoding an arbitrary table of prior facts?
* When does a succinct constructor transfer to different mathematical structures under a common checker, even after allowing the external-only comparator the same preprocessing and storage?

The second question is the central remaining gap. The examples separate computation and stored knowledge in controlled settings. Neither proves a general lower bound against efficient external algorithms for natural mathematical reasoning.
