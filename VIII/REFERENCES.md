# Antecedents and originality assessment

This is a targeted comparison with the mathematical tools used here. [VII's bibliography](../VII/REFERENCES.md) supplies the earlier coding, decision and proof-theory context. Crossref title checks identified the two control-theory records below. A search for exponential coding returned an unrelated lead and a query for Blackwell timed out. Metadata alone cannot exclude equivalent results. No bibliographic priority is claimed.

## Work and communication

* [Invariance Pressure for Control Systems](https://doi.org/10.1007/s10884-018-9646-2) and [Invariance Feedback Entropy of Uncertain Control Systems](https://doi.org/10.1109/TAC.2020.3038702) are close antecedents for weighted families of controls and information needed to maintain admissibility. The quantity in A counts distinct **delivered instructions** from a feasible acquisition policy, weighted by their worst preimage work. Its hard-cap interpretation uses both reset and causal switching. Equivalence to existing control-pressure formulations is unresolved.
* D. Blackwell, *An Analog of the Minimax Theorem for Vector Payoffs*, Pacific Journal of Mathematics 6 (1956), 1–8. The positive-deficit argument in A is an application of approachability of a negative orthant. The exponential weights on delivered words equalize a scalarized work plus log-loss objective. This is a counting dual and uses neither a learned prior nor a physical conservation principle.
* L. L. Campbell, *A Coding Theorem and Rényi's Entropy*, Information and Control 8 (1965), 423–429. Exponential cost transforms have a long coding history. A takes a maximum over inputs sharing a label before summing over labels. It does not optimize expected exponential code length for a supplied source distribution.
* H. Buhrman and R. de Wolf, [Complexity measures and decision tree complexity](https://doi.org/10.1016/S0304-3975(01)00144-X), 2002. B uses decision-tree recursion with an alternative output convention. C is a fractional certificate lower bound by weak duality. D is a blocking argument with explicit deployment conditions.

## Composition and persistent structure

* T. Green, G. Karvounarakis and V. Tannen, [Provenance semirings](https://doi.org/10.1145/1265530.1265535), 2007. E is a finite idempotent specialization of provenance reasoning. Its upward-closed-set representation explains why it deliberately loses multiplicity.
* E. N. Gilbert and E. F. Moore, *Variable-Length Binary Encodings*, Bell System Technical Journal 38 (1959), 933–967. T. C. Hu and A. C. Tucker, *Optimal Computer Search Trees and Variable-Length Alphabetical Codes*, SIAM Journal on Applied Mathematics 21 (1971), 514–532. The entropy bounds and ordered tree optimization in F are classical. The cubic recurrence is chosen for transparent accounting, without a claim of optimal planning complexity.
* J. R. Driscoll, N. Sarnak, D. D. Sleator and R. E. Tarjan, *Making Data Structures Persistent*, Journal of Computer and System Sciences 38 (1989), 86–124. Retaining old versions and rebuilding changed dependencies are established techniques. G combines empirical optimization, a doubling schedule and elementary moment bounds. Its comparator is a fixed ordered layout.

## Status

The principal synthesis is combining a priced endogenous selector, proof-event sharing and a constructor whose revision cost changes while its present output remains fixed. The exact scope of Theorem A, including the distinction between private traces and delivered labels, and its explicit switching separation merit closer comparison with constrained sequential coding, feedback control and online games. They are proved here under their stated assumptions. Whether their precise formulations are new is open. The remaining results are applications, reformulations or direct deductions from established methods. No engineering benefit is inferred from priority or terminology.
