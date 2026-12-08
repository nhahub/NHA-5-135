---
title: "Architecture Decision Records (ADRs)"
type: architecture-decisions
tags:
  - architecture
  - adr
  - decisions
---

# Architecture Decision Records (ADRs)

**Project:** Linking Manufacturing Defects to Operating Conditions and Causal Evidence  
**Deep Spec:** [TECHNICAL_SPEC.md](../../../TECHNICAL_SPEC.md) · **Log:** [DECISIONS.md](../../../DECISIONS.md)

> [!NOTE]
> Each ADR summarizes **Decision**, **Origin** (`Proposal` vs. `REV-01`–`REV-06` fixes), **Rationale**, and **Tradeoffs**. Deep implementation parameters live in [TECHNICAL_SPEC.md](../../../TECHNICAL_SPEC.md).

| ADR | Decision | Status | Origin |
|---|---|---|---|
| **ADR-01** | Train ResNet18 in **Kaggle GPU** (Colab backup, zero AWS creds) with 8-way dihedral `pHash`/embedding leakage check & explicit `class_to_idx` in `model.tar.gz` | `PLANNED` / `RECOMMENDED` | Proposal (`DV-13`) + `REV-06` |
| **ADR-02** | Score 715 test images once via **SageMaker Batch Transform** (`ml.m5.large`, auto-terminates); no real-time endpoint | `RECOMMENDED` | `REV-05` |
| **ADR-03** | Use **Kinesis (1 shard, ~750/s) → Python Consumer → Pandas Join** as baseline; **Simulator pre-fault manifest** is `OBJ-2` oracle | `RECOMMENDED` | Proposal (`D-13`) + `REV-01` / `REV-05` |
| **ADR-04** | Keep **Managed Service for Apache Flink** strictly `OPTIONAL` (60-min time-box, Python 3.11 + JVM JARs, mutually exclusive with pandas) | `OPTIONAL` | `REV-05` |
| **ADR-05** | Exclude **Bedrock AgentCore Runtime** from phased scope; use local `boto3` `converse()` loop | `RECOMMENDED` | `REV-05` |
| **ADR-06** | Use single private **S3** bucket (`7` prefixes, immutable Snappy Parquet); resolve **`REV-03`** (buffered emit vs. Athena completeness view) before `P4` | `PLANNED` / `RECOMMENDED` | Proposal + `REV-03` |
| **ADR-07** | Use **Athena DDL + Partition Projection** (`run_id`, no Glue Crawlers) & `EnforceWorkGroupConfiguration=true` (`1 GB` cap) | `PLANNED` / `RECOMMENDED` | Proposal (`DV-7`) |
| **ADR-08** | Store append-only timestamped snapshots (`SK <= as_of`) & server-enforced **`PROPOSED`-only** evidence requests in **DynamoDB** | `PLANNED` / `RECOMMENDED` | Proposal (`D-12`) + `REV-02` |
| **ADR-09** | Separate LLM (`Converse` + Pydantic input check) from deterministic **LogReg (`image_key`-clustered SEs, Bonferroni `k=3`) + S8-calibrated CUSUM + `evidence_id` verifier** | `PLANNED` / `RECOMMENDED` | Proposal + `REV-04` |
| **ADR-10** | Enforce typed claims (`OBSERVED`, `INFERRED`, `HYPOTHESIS-NEEDS-EXPERIMENT`) and document `parts_since_maintenance` confounding ($r \approx 0.866$) | `PLANNED` / `RECOMMENDED` | Proposal + `REV-04` |
| **ADR-11** | Use **Excalidraw (`.excalidraw.md`) + Mermaid + `doc2md`** (`pymupdf4llm`/`pandoc`) with concise `docs/architecture/` and root [TECHNICAL_SPEC.md](../../../TECHNICAL_SPEC.md) | `IMPLEMENTED` | Project Architecture Baseline |

---

## Key Tradeoffs & Unresolved Choices

- **`REV-03` (Pending before `P4`):** Choose either **Option A** (hold stream emit until `ts_exit + max_late_buffer` before writing `complete = false` to immutable Parquet) or **Option B** (compute `is_complete_effective` dynamically in an Athena `LEFT JOIN` view against `quarantine/`).
- **Phased Schedule (`REV-05`):** Revised `P0`–`P8` total is `21.5 h` estimated; cut order protects `P8` evaluation, demo recording, and `$0` teardown.
