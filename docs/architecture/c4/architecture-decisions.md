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
| **ADR-01** | Train ResNet18 in **Kaggle GPU** (Colab backup, zero AWS creds) with 8-way dihedral leakage check & explicit `class_to_idx` in `model.tar.gz` | `IMPLEMENTED` | Proposal (`DV-13`) + `REV-06` |
| **ADR-02** | Score 715 test images once via **SageMaker Batch Transform** (`ml.m5.large`, auto-terminates); no real-time endpoint | `IMPLEMENTED` | `REV-05` |
| **ADR-03** | Use **Kinesis (1 shard, ~750/s) → Python Consumer (`StreamMicroBatcher`)** as baseline; **Simulator pre-fault manifest** is `OBJ-2` oracle | `IMPLEMENTED` | Proposal (`D-13`) + `REV-01` / `REV-05` |
| **ADR-04** | Keep **Managed Service for Apache Flink** strictly `OPTIONAL` (dropped in favor of `StreamMicroBatcher` + `LocalSQLiteBackend`) | `IMPLEMENTED` | `REV-05` |
| **ADR-05** | Exclude **Bedrock AgentCore Runtime**; use `boto3` `converse()` loop with **Amazon Nova Lite / Pro** | `IMPLEMENTED` | `REV-05` |
| **ADR-06** | Use single private **S3** bucket (`7` prefixes, immutable Snappy Parquet); `REV-03` resolved via Athena `LEFT JOIN` completeness view & S3 part images | `IMPLEMENTED` | Proposal + `REV-03` |
| **ADR-07** | Use **Athena DDL + Partition Projection** (`run_id`, no Glue Crawlers) & `EnforceWorkGroupConfiguration=true` (`1 GB` cap) | `IMPLEMENTED` | Proposal (`DV-7`) |
| **ADR-08** | Store append-only timestamped snapshots (`SK <= as_of`) & server-enforced **`PROPOSED`-only** evidence requests in **DynamoDB** | `IMPLEMENTED` | Proposal (`D-12`) + `REV-02` |
| **ADR-09** | Separate LLM (`Converse` + Pydantic input check) from deterministic **LogReg (`image_key`-clustered SEs, Bonferroni `k=3`) + S8-calibrated CUSUM (`h=11.0`) + `evidence_id` verifier** | `IMPLEMENTED` | Proposal + `REV-04` |
| **ADR-10** | Enforce typed claims (`OBSERVED`, `INFERRED`, `HYPOTHESIS-NEEDS-EXPERIMENT`) and document `parts_since_maintenance` confounding ($r \approx 0.866$) | `IMPLEMENTED` | Proposal + `REV-04` |
| **ADR-11** | Use **Excalidraw (`.excalidraw.md`) + Mermaid + `doc2md`** (`pymupdf4llm`/`pandoc`) with concise `docs/architecture/` and root [TECHNICAL_SPEC.md](../../../TECHNICAL_SPEC.md) | `IMPLEMENTED` | Project Architecture Baseline |
| **ADR-12** | Host the **Factorio `1 part/sec` Streamlit viewer** (with Tab 2 S3 defective part image preview & live Bedrock Nova Pro) on **ECS Fargate + Public ALB** (`infra/ecs-fargate.yaml`, `ops/deploy_ecs.py`) | `IMPLEMENTED` | Cloud Deployment (`2026-12-09`) |

---

## Key Tradeoffs & Unresolved Choices

- **`REV-03` (Resolved):** Implemented via Athena `LEFT JOIN` completeness view (`is_complete_effective`) and S3 part image inspection (`images/test_715/`).
- **Phased Schedule (`REV-05`):** `P0`–`P8` + cloud ECS Fargate deployment completed and verified (`OBJ-1`–`OBJ-6` all `PASS`).
