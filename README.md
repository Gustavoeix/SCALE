# SCALE

**Mathematical Intelligence Amplification Theory · MIAT 1.0**

[Read the paper](papers/MIAT/MIAT.pdf) · [Proof register](proofs/README.md) · [Operator library](scale/README.md) · [Open questions](docs/OPEN_QUESTIONS.md)

When can a fixed language model solve a mathematical problem that it could not solve within the same budget before? SCALE compares the probability of producing a verified witness across complete policies. The comparison charges the work of finding guidance, applying it and checking the result.

A change of presentation illustrates the central idea. Suppose a valid solution must use every label equally often. A model may favor some positions in a declaration. Under a specified response law, a single swap increases the likelihood of **every valid solution** without identifying one. Theorem 6 gives the exact condition for a robust swap. Theorem 14 asks the harder question of whether this gain survives comparison with every permitted alternative.

## Reading paths

|Question|Starting point|
|---|---|
|What counts as a gain?|[Axioms](theory/foundations/frame.tex) and [competence regions](theory/competence/frontier.tex)|
|What is lost in compression?|[Representations](theory/compression/representation.tex) and [structural bounds](proofs/lemmas/structure.tex)|
|Who pays for a useful hint?|[Guidance](theory/guidance/selection.tex) and [rate proofs](proofs/theorems/prices.tex)|
|Can a model anticipate a conclusion?|[Rendering](theory/transformations/rendering.tex), [forecasting](theory/elimination/forecast.tex) and a [worked example](examples/README.md)|
|Can gains accumulate?|[Composition](theory/composition/evidence.tex) and [construction](theory/amplification/construction.tex)|
|What would disprove a claim?|[Limits](theory/fundamental_limits/boundaries.tex), [audit](docs/AUDIT.md) and [archived evidence](experiments/README.md)|

The results are conditional. The archived studies do not establish general amplification of a pretrained model or equivalence to ten independent instances. The [PRISM specification](specifications/PRISM.md) defines the evidence boundary. See the [executable subset](specifications/EXECUTION.md) for installation and limits.

See [bibliographic scope](references/README.md), [build instructions](CONTRIBUTING.md), [citation metadata](CITATION.cff) and [release history](CHANGELOG.md). The [license](LICENSE), [documentation terms](LICENSE-DOCS) and [attribution notice](NOTICE) apply.
