# Representation and recovery

[Mathematical basis](../../proofs/README.md) · 2 and 21, with the refinement argument in Section 7. Apply the [shared contract](../../specifications/PRISM.md) before using any entry.

|Map|Construction and assumptions|Evidence and price|
|---|---|---|
|S1 · Quotient. Labeled states → classes and decoder|Refine terminal labels by enabled actions, charges and successor classes until stable. Deterministic finite transitions only.|Exact. Check each class signature and reconstruction on required observables. With $s$ states and $a$ actions, sorting gives $O(as^2\log s)$ comparisons plus graph acquisition. Refuse when hidden workspace changes future cost.|
|S4 · Completion. Candidate, measurements, nuisance subspace → representative|Verify that the measurement restriction has inverse $J$. Return $g+J(y-Lg)$, where $L$ here denotes the measurement map.|Exact. Check measurements and membership of the correction in the nuisance space. Dense square inversion costs cubic field work, then matrix applications. A representative becomes a witness only after independent semantic verification.|
