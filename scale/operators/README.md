# Semantic rendering

[Mathematical basis](../../proofs/README.md) · 5–6 and the dead-token argument in Section 5. Apply the [shared contract](../../specifications/PRISM.md) before using any entry.

|Map|Construction and assumptions|Evidence and price|
|---|---|---|
|T1 · Balanced rendering. Statement → reordered declaration|Check stable labels, equal output multiplicities, common support, contextual bounds and slot weights. Swap a strictly separated pair or solve the permitted assignment.|Conditional. Linear scan after slot ordering or cubic assignment work. Include the drift penalty and any horizon loss. Require a net likelihood factor above one to claim a strict gain on a nonempty event.|
|T2 · Veto rendering. Statement and dead first tokens → equivalent order|Check the obstruction without using a hidden answer. Under the geometric slot law move a dead suffix to the front.|Conditional. Linear rotation, plus any prefill. Preserve the decoder. No gain assertion without suffix control.|
