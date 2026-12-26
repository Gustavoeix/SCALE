# Common certificates and exclusions

[Mathematical basis](../../proofs/README.md) · 22 and the clique argument in Appendix C. Apply the [shared contract](../../specifications/PRISM.md) before using any entry.

|Map|Construction and assumptions|Evidence and price|
|---|---|---|
|P3 · Path certificate. Typed differences → decomposition and lower bound|In the difference-constraint calculus check path telescoping and a simultaneous Lipschitz potential tight on each requested pair.|Exact. Potential feasibility costs $O(V(E+q))$ relaxations for $q$ demands. Store paths and verify boundary conditions separately. A failed common potential may allow separate certificates.|
|P4 · Transport. Clique template and target order → forbidden partial coloring|Verify target color and clique size, injectivity of mapped vertices and all target pair distances. Exclude only the resulting cylinder.|Exact. $O(k^2)$ pair work per multiplier before support application. Charge mask or clause storage. Reject collisions. A valid exclusion proves no general Ramsey bound.|
