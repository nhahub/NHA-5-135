# NHA-5-135 — Linking Manufacturing Defects to Operating Conditions and Causal Evidence

**DEPI Final Project • `AI & Data Engineering on AWS`**

An AWS data engineering and causal-inference pipeline that links inspected manufacturing parts to their own sensor windows, material batches, and maintenance context, then uses a guarded Amazon Bedrock AI agent with deterministic statistical tools to rank causal hypotheses and report uncertainty honestly.

> [!NOTE]
> - **Project Proposal:** [Project_Proposal.md](Project_Proposal.md)
> - **Engineering Specification:** [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md)
> - **KPI & Verification Report:** [docs/KPI_REPORT.md](docs/KPI_REPORT.md)
> - **Decisions & Build Log:** [DECISIONS.md](DECISIONS.md)
> - **C4 Architecture:** [C4 Architecture Hub](docs/architecture/c4/README.md) · [Architecture Overview](docs/architecture/c4/architecture-overview.md) · [ADRs](docs/architecture/c4/architecture-decisions.md)
> - **Infographic:** [Infographic.pdf](infographic/Infographic.pdf)
> - **Presentation:** [presentation.pptx](presentation/presentation.pptx) · [presentation.pdf](presentation/presentation.pdf)

---

## 1. Core Rules

> [!IMPORTANT]
> 1. **Part-level attribution:** A part is only ever linked to its own image, sensor window, and batch.
> 2. **No future leakage (`as_of`):** Future events or state updates can never influence a historical diagnosis.
> 3. **Honest causality:** Correlation is never presented as proven causation; claims are typed (`OBSERVED`, `INFERRED`, `HYPOTHESIS-NEEDS-EXPERIMENT`) with `evidence_id`s, and DynamoDB evidence requests are `PROPOSED` only.
> 4. **Simulation only:** Nothing touches a real machine or PLC.

---

## 2. End-to-End Architecture

```mermaid
flowchart LR
    K["Kaggle GPU<br/>ResNet18 + Dihedral pHash"] -->|"CLI Upload"| S3M["Amazon S3<br/>(models/, images/, docs/)"]
    S3M -->|"Batch Transform (1x)"| S3S["S3: Cached 715 Scores"]
    S3S --> SIM["Local Simulator + Manifest<br/>(10 Hz M1 + CAM1 + Faults)"]
    SIM -->|"PutRecords (~750 rec/s)"| KIN["Kinesis (1 Shard)"]
    KIN -->|"Python Consumer<br/>(StreamMicroBatcher)"| S3L["S3 Parquet:<br/>lake/ & quarantine/"]
    S3L -->|"Athena DDL + Partition Proj.<br/>(1 GB limit)"| ATH["Glue + Athena"]
    SIM -->|"SK snapshots"| DDB["DynamoDB"]
    ATH -->|"as_of tools"| AGT["Bedrock Nova Agent<br/>(Converse + LogReg/CUSUM + Verifier)"]
    DDB -->|"SK<=as_of / PROPOSED"| AGT
    S3M -->|"S3 Part Images"| ECS["ECS Fargate + ALB<br/>(Factorio 1/s Viewer)"]
    ATH --> ECS
    DDB --> ECS
    AGT --> ECS
```

> [!TIP]
> Open [Architecture Overview](docs/architecture/c4/architecture-overview.md) to view all five C4 Excalidraw diagrams (`c4-context`, `c4-container`, `c4-components-data-processing`, `c4-components-ai-agent`, and `c4-deployment`).

---

## 3. Data, Scenarios & Objectives

- **Real Image Data:** Kaggle casting product dataset (`300×300` grayscale impeller images: `6,633` train, `715` test). A pretrained **ResNet18** is fine-tuned in a **Kaggle notebook** (free GPU, zero AWS credentials), then **SageMaker Batch Transform** scores the `715` test images once and caches the scores in S3.
- **Simulated Factory Line:** Local Python simulator generates `1,000` parts/run across machining (`M1`, ~2 s dwell) and inspection (`CAM1`), `3` sensor channels at `10 Hz` (`spindle_temp`, `feed_rate`, and `vibration` as a distractor), `1` routine maintenance event, and injected data faults (~1% duplicates, ~1% late readings, ~0.5% missing).
- **Evaluation Scenarios:**
  - **S1 (Batch shift):** 500 parts in Batch A (`p = 0.10`), then 500 in Batch B (`p = 0.18`), sensors nominal → agent ranks **batch** first.
  - **S8 (Null baseline):** 1,000 parts in a single batch (`p = 0.10`) → agent reports **normal variation** with no false blame.

| ID | Target |
|---|---|
| **OBJ-1** | Classifier Precision `>= 0.88`, Recall `>= 0.85` on 715 test images + near-duplicate leakage report (`F1 < 0.96` red flag) |
| **OBJ-2** | 100% part-to-data linkage precision/recall on clean data vs. simulator ground-truth manifest |
| **OBJ-3** | Athena batch-comparison query `<= 3.5 s` |
| **OBJ-4** | At least `9/10` correct cause rankings (`5 × S1`, `5 × S8`) |
| **OBJ-5** | 100% pass on metamorphic `as_of` leakage tests |
| **OBJ-6** | Total spend `< $50` (`$40` budget alarm; estimated run spend `~$1.20–$4.00`) + clean teardown check |

---

## 4. Utilities

- **Convert `.pdf`, `.doc`, or `.docx` into Markdown:**
  ```bash
  uv run --group docs doc2md <input_file_or_dir> -o <output_dir> --overwrite
  ```
- **Regenerate C4 Excalidraw Diagrams:**
  ```bash
  uv run python scripts/excalidraw_c4.py
  ```
- **Run End-to-End Demo & Factorio `1 part/sec` Viewer:**
  ```bash
  uv run aws-capstone-demo --mode offline --output-dir outputs/demo
  uv run aws-capstone-demo --mode live --use-kinesis --output-dir outputs/demo
  uv run aws-capstone-project viewer -- --output-dir outputs/demo
  ```
- **Deploy Cloud Viewer (`ECS Fargate + ALB`) & Audit Resources:**
  ```bash
  uv run aws-capstone-project deploy-ecs --env dev --region us-east-1
  uv run aws-capstone-project check-resources --region us-east-1
  ```
