---
title: "Final Project Proposal v1.1 (Baseline)"
type: proposal
status: baseline-aligned
tags:
  - proposal
  - depi-capstone
---

# Linking Manufacturing Defects to Operating Conditions and Causal Evidence

**Final Project Proposal v1.1 (Baseline)**  
DEPI Final Project (`NHA-5-135`) • Project 19 • `AI & Data Engineering on AWS`  
**Engineering Spec:** [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md) · **Decisions:** [DECISIONS.md](DECISIONS.md) · **C4 Architecture:** [docs/architecture/c4/architecture-overview.md](docs/architecture/c4/architecture-overview.md)

> [!NOTE]
> This concise version preserves all project objectives (`OBJ-1`–`OBJ-6`), scope deviations (`DV-1`–`DV-13`), KPIs, risks (`RK-1`–`RK-11`), and decisions (`D-01`–`D-20`), while aligning technical specs with [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md) (Batch Transform, `REV-01`–`REV-06` fixes, local Bedrock `converse()`, Python/pandas baseline, `21.5 h` `P0`–`P8` schedule).

---

## 1. Executive Summary & Core Rules

An automated camera can classify a cast impeller as defective (`def_front`) or good (`ok_front`), but not why defect rates rose. This DEPI AWS Final Project links every simulated part (`part_id`) to its cached **ResNet18** defect score, `10 Hz` machining sensor window (`M1`), material batch, and maintenance context, then uses a guarded **Bedrock AI agent** with deterministic statistical tools to rank causal hypotheses honestly.

1. A part is only ever linked to its own image, `M1` sensor window, and batch.
2. Future data (`event_ts`, `ingest_ts`, `ts_exit`, or state snapshots `> as_of`) never influences a diagnosis.
3. Correlation is never presented as proven causation (`OBSERVED` / `INFERRED` / `HYPOTHESIS-NEEDS-EXPERIMENT`; DynamoDB requests `PROPOSED` only).
4. Nothing touches a real machine or PLC; training notebooks hold zero AWS credentials.

---

## 2. Objectives (`OBJ-1`–`OBJ-6`) & Evaluation Scenarios

| ID | Objective | Target |
|---|---|---|
| **OBJ-1** | Defect classifier | Precision `>= 0.88`, Recall `>= 0.85` on 715 test images (`F1 < 0.96` red flag) + dihedral/embedding leakage report |
| **OBJ-2** | Part-to-data linkage | `100%` precision/recall on clean data vs. simulator pre-fault manifest; faulted runs reported separately |
| **OBJ-3** | Lakehouse queries | Athena batch-comparison query `<= 3.5 s` (`1 GB` enforced scan limit) |
| **OBJ-4** | Cause ranking | `>= 9/10` correct runs (`5 × S1`: batch ranked first; `5 × S8`: normal variation, no cause blamed) |
| **OBJ-5** | Leakage control | `100%` pass on metamorphic `as_of` tests (report JSON unchanged when future rows arrive) |
| **OBJ-6** | Cost & cleanup | Total spend `< $50` (`$40` alarm; `$50–$100` credits) + `$0` active resources verified via `check_running_resources.py` |

- **S1 — Batch Shift (`1,000` parts):** Parts `1..500` Batch A ($p = 0.10$), `501..1000` Batch B ($p = 0.18$), nominal sensors → batch ranked first.
- **S8 — Null Baseline (`1,000` parts):** Single batch ($p = 0.10$ throughout), nominal sensors → reports normal variation, zero false blame.

---

## 3. Scope & Deviations (`DV-1`–`DV-13`)

**In Scope:** Kaggle GPU ResNet18 training (`6,633` train / `715` test, `300×300` grayscale, `CC BY-NC-ND 4.0`) · 1× **SageMaker Batch Transform** (`ml.m5.large`) caching 715 scores · Local `10 Hz` simulator (`M1`, `CAM1`, 3 channels, 1 routine maintenance event, injected faults) · **Kinesis (1 shard)** → **Python Consumer + Pandas** (`OPTIONAL` 60-min Flink spike) · **S3** Parquet (`7` prefixes) + **Glue/Athena** + **DynamoDB** · Local **Bedrock `converse()`** agent + deterministic LogReg/CUSUM + `evidence_id`/claim verifier · Recorded demo & teardown.

**Out of Scope:** Real machines/PLCs · Pixel segmentation, camera shift, Rogan–Gladen · `S2`–`S7`, `100 Hz` streams, multi-region, multi-user load · Always-on SageMaker endpoints, **Bedrock AgentCore Runtime**, Glue Crawlers, vector databases, arbitrary LLM SQL.

| ID | Scope Change | Rationale |
|---|---|---|
| `DV-1` / `DV-2` | Binary ResNet18 on Kaggle casting images (not KolektorSDD2 segmentation) | Dataset has class labels only; clean, fast fit |
| `DV-3` / `DV-4` | Only `S1` & `S8` (no camera shift, `Rogan–Gladen`, or `S2`–`S7`) | Focused scope; tests finding batch & rejecting false alarms |
| `DV-5` / `DV-6` | Python/pandas baseline (`60-min` Flink spike `OPTIONAL`); **AgentCore excluded** | Avoids PyFlink JAR & ARM64/ECR setup traps |
| `DV-7` / `DV-8` | Athena DDL + Partition Projection (no Crawler); `10 Hz`, 3 ch, `~2k–10k` parts | Deterministic zero-cost setup & speed |
| `DV-9` / `DV-13` | Kaggle GPU training + 1× Batch Transform caching 715 test scores | Free GPU, `$0` idle inference, repeatable runs |
| `DV-10`–`DV-12` | No Platt/TensorRT/Terraform/vector DB; active Amazon Nova Pro / Nova 2 Lite on Bedrock | Minimal stack; verified `us-east-1` inference profiles |

> [!note] Structural Scope Limitation
> With `S1` and `S8` only (and 1 pre-run maintenance event), `S1` demonstrates association ranking under a clean step shift rather than general multi-cause discovery (`parts_since_maintenance` correlates at $r \approx 0.866$ with `batch` and is flagged as `HYPOTHESIS-NEEDS-EXPERIMENT`).

---

## 4. Architecture, KPIs & Execution Plan

- **Architecture & Deep Contracts:** See [docs/architecture/c4/architecture-overview.md](docs/architecture/c4/architecture-overview.md) for the 5 Excalidraw C4 views + Mermaid flows, and [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md) for exact `REV-01` event schemas, dedupe keys, `as_of` SQL & DynamoDB snapshots, `REV-03` completeness options, `image_key`-clustered LogReg + calibrated CUSUM math, IAM policies, and the `21.5 h` `P0`–`P8` schedule.
- **KPIs Kept:** `CV-02`, `LAK-01`, `AGT-01` (adapted), `AGT-03`, `PM-02`.
- **KPIs Cut:** `CV-01` (mIoU), `CV-03` (ECE), `STR-01`/`STR-02` (replaced by clean-manifest linkage precision/recall), `AGT-02`, `SYS-01`, `PM-01`.

---

## 5. Key Risks (`RK-1`–`RK-11`)

| ID | Risk | Mitigation |
|---|---|---|
| `RK-1` / `RK-3` | SageMaker / Bedrock quota or model access | Verified on existing `us-east-1` account; confirm with `p0_check_bedrock.py` |
| `RK-2` / `RK-8` | PyFlink failure or `P4`–`P8` schedule slip | Python/pandas baseline; `60-min` Flink abort; AgentCore pre-cut (`21.5 h` plan) |
| `RK-4` / `RK-9` | Pre-augmented dataset leakage / 715-image reuse | 8-way dihedral `pHash` or ResNet18 embeddings; `image_key`-clustered SEs |
| `RK-5` | Simulator circularity | Separate dev vs. eval seeds, frozen rules, honest limitations |
| `RK-6` / `RK-7` | Scope/cost overrun across 8–24 h Budgets lag | Documented `DV` cuts, Batch Transform (`$0` idle), `$40` alarm, `check_running_resources.py` |
| `RK-10` / `RK-11` | Kaggle/Colab disconnects / Python wheel gaps | Checkpoint every epoch; Colab backup; pin Python `3.12` via `uv` |

---

## 6. Confirmed Decisions (`D-01`–`D-20`)

Full chronological log and pending `REV-01`–`REV-06` gates live in [DECISIONS.md](DECISIONS.md):
- **Scope & Demo (`D-01`–`D-06`, `D-16`):** Focused `P0`–`P8` scope (`21.5 h` planned), recorded demo, `S1`+`S8` with `vibration` distractor, binary ResNet18, no camera shift/Rogan–Gladen.
- **ML & Pipeline (`D-07`, `D-10`, `D-11`, `D-13`, `D-14`, `D-17`–`D-20`):** Kaggle GPU training (Colab backup), Batch Transform scoring 715 test images once before stream join, `M1` `[ts_enter, ts_exit)` attribution, Python/pandas baseline (`OPTIONAL` 60-min Flink spike), local Bedrock `converse()` (AgentCore cut), Linux Python `3.12`.
- **Governance & Safety (`D-08`, `D-09`, `D-12`):** `us-east-1`, `< $50` cap (`$40` alarm), DynamoDB evidence requests `PROPOSED` only.
