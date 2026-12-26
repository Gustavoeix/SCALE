# Mathematical operator library

See the [runtime domains](../specifications/EXECUTION.md) before invoking these contracts.

These contracts describe partial operations. The [admission specification](../specifications/PRISM.md) defines shared evidence types and refusal behavior. Identifiers are stable names, independent of theorem numbering.

- [Semantic rendering](operators/README.md) · T1 T2
- [Logical closure](algebra/README.md) · P1 P5
- [Representation and recovery](representations/README.md) · S1 S4
- [Identification and induction](invariants/README.md) · S2 S3
- [Common certificates and exclusions](certificates/README.md) · P3 P4
- [Guidance and inspection](complexity/README.md) · G1 G2 T3 T4
- [Plans, revision and comparison](composition/README.md) · P2 R1 Cmp1 Cmp2

[Deadline-aware planning and balanced transitivity](strategy.py) extend the derivation operations. [Partition construction](partition.py) supplies a promised-oracle interface and a separate checked local-table interface. See [admission and costs](../specifications/EXECUTION.md).
