---
title: "Architecture Overview"
type: architecture-overview
tags:
  - architecture
  - c4
  - excalidraw
  - mermaid
---

# Architecture Overview — Manufacturing Defect & Causal Evidence System

**Project:** DEPI Final Project • Project 19 • `AI & Data Engineering on AWS`  
**Deep Engineering Spec:** [TECHNICAL_SPEC.md](../../../TECHNICAL_SPEC.md) · **ADRs:** [architecture-decisions.md](architecture-decisions.md)

> [!NOTE]
> This note focuses on the **visual C4 architecture** (Excalidraw + Mermaid) and system boundaries. Exact event schemas, `as_of` SQL filters, LogReg/CUSUM formulas, IAM policies, and `OBJ` test contracts live in [TECHNICAL_SPEC.md](../../../TECHNICAL_SPEC.md).

---

## 1. Purpose & Core Rules

The system links each individual simulated cast part (`part_id`) to its own cached ResNet18 defect score, `10 Hz` machining sensor window (`M1`), material batch, and maintenance context, then ranks causal hypotheses via a guarded Bedrock AI agent backed by deterministic statistics.

1. **Part-only attribution:** A part links exclusively to its own image, `M1` sensor window, and batch.
2. **Temporal `as_of` integrity:** Future events or state updates never leak into historical diagnoses.
3. **Honest causality:** Correlation $\neq$ causation; claims are typed (`OBSERVED`, `INFERRED`, `HYPOTHESIS-NEEDS-EXPERIMENT`) with `evidence_id`s, and DynamoDB requests are `PROPOSED` only (`D-12`).
4. **Simulation only:** Zero real-machine or PLC contact; zero AWS credentials in Kaggle/Colab.

---

## 2. System Boundary & Baseline Decisions

- **Included (`PLANNED` / `RECOMMENDED`):** Local `uv` Python `3.12` runtime (`IMPLEMENTED` scaffold + `doc2md` / `excalidraw_c4` tools), Kaggle GPU ResNet18 training, 1× **SageMaker Batch Transform** (`ml.m5.large`), **Kinesis (1 shard)** → **Python Consumer + Pandas** (`OPTIONAL` 60-min Flink spike), **S3** Snappy Parquet (`7` prefixes), **Glue + Athena** (`1 GB` scan cap), **DynamoDB** (timestamped snapshots + `PROPOSED` requests), and local **Bedrock `converse()`** + Pydantic + LogReg/CUSUM + verifier.
- **Excluded:** Always-on SageMaker endpoints, **Bedrock AgentCore Runtime**, real PLCs, pixel segmentation, camera-shift / Rogan–Gladen, `S2`–`S7`, `100 Hz` streams, Glue Crawlers, vector stores, arbitrary LLM SQL, and uninvented VPC/Lambda/EC2/ALB components.

---

## 3. C4 Architecture Diagrams (Excalidraw)

### 3.1 Level 1 — System Context ([c4-context.excalidraw.md](diagrams/c4-context.excalidraw.md))
Shows the project operator, explicit system boundary, and three external dependencies (Kaggle, AWS `us-east-1`, Bedrock Foundation Models).

[Open Excalidraw scene: c4-context.excalidraw.md](diagrams/c4-context.excalidraw.md)

### 3.2 Level 2 — Container ([c4-container.excalidraw.md](diagrams/c4-container.excalidraw.md))
Decomposes the system across three trust boundaries: Kaggle (zero AWS creds), Local Workstation (`uv` Python `3.12`), and AWS `us-east-1`.

[Open Excalidraw scene: c4-container.excalidraw.md](diagrams/c4-container.excalidraw.md)

### 3.3 Level 3a — Component: Data Processing ([c4-components-data-processing.excalidraw.md](diagrams/c4-components-data-processing.excalidraw.md))
Details the 13 components across Simulator/Producer and Consumer/Pandas, with the clean pre-fault `Simulator Ground-Truth Manifest` as the independent `OBJ-2` oracle.

[Open Excalidraw scene: c4-components-data-processing.excalidraw.md](diagrams/c4-components-data-processing.excalidraw.md)

### 3.4 Level 3b — Component: AI Agent ([c4-components-ai-agent.excalidraw.md](diagrams/c4-components-ai-agent.excalidraw.md))
Details the 14 components separating Bedrock `Converse` orchestration + Pydantic validation from `as_of` data tools, deterministic LogReg/CUSUM, and `evidence_id`/claim verification.

[Open Excalidraw scene: c4-components-ai-agent.excalidraw.md](diagrams/c4-components-ai-agent.excalidraw.md)

### 3.5 Deployment View ([c4-deployment.excalidraw.md](diagrams/c4-deployment.excalidraw.md))
Maps persistent/serverless resources (`S3`, `Glue`, `Athena`, `DynamoDB`, `Bedrock`) vs. ephemeral/teardown-gated resources (`Batch Transform`, `Kinesis`, `OPTIONAL Flink`).

[Open Excalidraw scene: c4-deployment.excalidraw.md](diagrams/c4-deployment.excalidraw.md)

---

## 4. End-to-End & Temporal Flows (Mermaid)

```mermaid
flowchart LR
    K["Kaggle GPU Notebook<br/>(ResNet18 + Dihedral pHash)"] -->|"CLI Upload (No Creds)"| S3M["S3: models/ & images/"]
    S3M -->|"Batch Transform (1x)"| S3S["S3: Cached 715 Scores"]
    S3S --> SIM["Local Simulator + Manifest<br/>(10 Hz M1 + CAM1 + Faults)"]
    SIM -->|"PutRecords (~750 rec/s)"| KIN["Kinesis (1 Shard)"]
    SIM -->|"SK snapshots"| DDB["DynamoDB (On-Demand)"]
    KIN -->|"Python Consumer + Pandas<br/>(or 60m Flink spike)"| PARQ["S3 Parquet:<br/>lake/ & quarantine/"]
    PARQ -->|"Athena DDL + Partition Proj.<br/>(1 GB limit)"| ATH["Glue + Athena"]
    ATH -->|"as_of tools"| AGT["Bedrock Nova Agent<br/>(Converse + Pydantic + Scorer)"]
    DDB -->|"SK<=as_of / PROPOSED"| AGT
    AGT <-->|"Converse toolConfig"| BED["Bedrock Runtime"]
    AGT -->|"evidence_id + Typed Verifier"| RPT["Verified Evidence Report"]
    S3M -->|"S3 Part Images"| ECS["ECS Fargate + Public ALB<br/>(Factorio 1/s Streamlit Viewer)"]
    ATH --> ECS
    DDB --> ECS
    AGT --> ECS
```

```mermaid
sequenceDiagram
    actor Op as Operator
    participant Loop as Agent Loop
    participant Bed as Bedrock Converse
    participant Guard as Pydantic + as_of Guard
    participant Data as Athena / DynamoDB / S3
    participant Stat as LogReg + CUSUM Scorer
    participant Ver as Evidence & Claim Verifier

    Op->>Loop: Investigate (run_id, as_of)
    Loop->>Bed: Prompt + toolConfig (zero raw SQL)
    Bed-->>Loop: toolUse(name, input)
    Loop->>Guard: Validate input & clamp as_of
    Guard->>Data: Parameterized SQL / SK<=as_of / docs/
    Data-->>Guard: Filtered records + evidence_ids
    Guard->>Stat: Run clustered LogReg + CUSUM
    Stat-->>Loop: Ranked hypotheses + CIs + evidence_ids
    Loop->>Bed: Tool results (narrative synthesis)
    Bed-->>Loop: Draft report claims
    Loop->>Ver: Verify evidence_ids & claim types
    Ver-->>Op: Verified Report + PROPOSED requests
```

```mermaid
flowchart TD
    Q["Agent Query (run_id, as_of)"] --> G1["Filter events:<br/>event_ts <= as_of AND ingest_ts <= as_of"]
    Q --> G2["Filter part_at_station:<br/>ts_enter <= as_of AND ingest_ts <= as_of<br/>(exclude/null ts_exit > as_of)"]
    Q --> G3["Filter DynamoDB state:<br/>SK = effective_ts <= as_of"]
    LATE["Late Sensor Reading (> ts_exit)"] --> QUAR["Write to S3 quarantine/"]
    LATE --> REV03{"REV-03: Option A Accepted"}
    REV03 -->|"Option A (Implemented)"| BUF["Hold emit until ts_exit + max_late_buffer;<br/>set complete = false pre-write"]
```

---

## 5. Key Limitations & Current Repo State

- **Limitations:** Validates association ranking on `S1` (step batch shift) and `S8` (null) rather than general causal discovery; `parts_since_maintenance` is structurally confounded with `batch` ($r \approx 0.866$); `715` test images are resampled across runs (mitigated via `image_key`-clustered SEs).
- **Repo State (Simplified Baseline):** `P0`–`P8` pipeline (`ops/`, `ml/`, `sim/`, `stream/`, `lakehouse/`, `agent/`, `eval/`, `cli_demo.py`, slim `viewer/app.py`, `tools/doc2md.py`), `notebooks/p1_kaggle_resnet18.ipynb`, `scripts/excalidraw_c4.py`, `tests/`, and aligned docs/C4 diagrams are implemented and verified offline.
