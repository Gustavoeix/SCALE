# Logical closure

[Mathematical basis](../../proofs/README.md) · 10 and 23, with the least closure argument in Section 7. Apply the [shared contract](../../specifications/PRISM.md) before using any entry.

|Map|Construction and assumptions|Evidence and price|
|---|---|---|
|P1 · Closure. Checked facts and finite Horn implications → least closure|Activate a rule only when all its typed premises are checked. Preserve derivation references.|Exact. Each incidence is processed once by counters plus rule checking. No cyclic bootstrapping. Retraction requires dependency-aware rebuilding.|
|P5 · Signed closure. Signed constraints → components and paths|Propagate signs on a spanning forest. Check every nontree edge and each premise that the move is realizable.|Exact on supplied active edges. Linear graph work. Return a conflict cycle or normalized solution representation. Charge explicit witness emission separately.|
