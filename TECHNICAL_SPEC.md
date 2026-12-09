---
title: "Technical Specification — DEPI AWS Capstone"
type: technical-spec
status: implemented
tags:
  - spec
  - engineering
  - aws
  - causal-inference
---

# Technical Specification — Manufacturing Defect & Causal Evidence System

**Decisions Log:** [DECISIONS.md](DECISIONS.md)  
**Authoritative Proposal:** [Project_Proposal.md](Project_Proposal.md)

> [!IMPORTANT]
> All specifications below represent the **Recommended Baseline** (`PLANNED` / `RECOMMENDED`). `REV-01`–`REV-06` are all `ACCEPTED` (with `REV-03` locked to **Option A** in [DECISIONS.md](DECISIONS.md)).

---

## 1. Pre-Build Review Gates (`REV-01`–`REV-06`)

| Gate | Target Phase | Resolution Summary | Status |
|---|---|---|---|
| **REV-01** | `P2`, `P4` | Add `run_id`, `event_type`, `event_ts`, `ingest_ts` to all 3 schemas; use per-type dedupe keys. | `ACCEPTED` |
| **REV-02** | `P4`, `P5`, `P6` | Filter `part_at_station` on `ts_enter <= as_of AND ingest_ts <= as_of` (null `ts_exit > as_of`); use append-only DynamoDB `SK = effective_ts <= as_of` or Athena derivation. | `ACCEPTED` |
| **REV-03** | `P4`, `P5` | **Option A:** Hold stream emission until `ts_exit + max_late_buffer` (`10 s`) before Parquet write; route late readings to `quarantine/`. | `ACCEPTED` |
| **REV-04** | `P6` | Drop non-overlapping 95% marginal CI check; freeze S8-calibrated Bernoulli CUSUM `(p0, k, h)`; use `image_key`-clustered SEs; Bonferroni `k = 3`. | `ACCEPTED` |
| **REV-05** | `P0`, `P3`, `P4`, `P7` | Budget `1.5 h` for `P0`, pre-cut AgentCore, commit to SageMaker **Batch Transform** (`ml.m5.large`), cap Flink at 60-min spike (or cut to `Kinesis -> Python -> pandas`), protect `2.5 h` for `P8`. | `ACCEPTED` |
| **REV-06** | `P1`, `P3` | Use 8-way dihedral `pHash` or ResNet18 `avgpool` 512-d cosine similarity; persist `class_to_idx["def_front"]` & `threshold` in `model.tar.gz` (`metadata.json`). | `ACCEPTED` |

---

## 2. Event Schemas, Simulation & Stream Processing (`P2` / `P4`)

### 2.1 Line Parameters & Scenarios
- **Stations:** Machining `M1` (~2 s dwell, 0.5 s inter-part gap) → Inspection `CAM1`.
- **Sensor Channels (`10 Hz` at `M1`):** `spindle_temp`, `feed_rate`, `vibration` (nominal distractor; must never be blamed).
- **Maintenance:** `1` synthetic routine maintenance event placed before each run (non-causal).
- **Injected Faults (post-manifest):** `~1%` duplicate events, `~1%` late `sensor_reading` events, `~0.5%` missing readings.
- **Scenarios (`1,000` parts/run, `5` eval seeds each + separate dev seeds):**
  - **S1 (Batch shift):** Parts `1..500` Batch A ($p = 0.10$), parts `501..1000` Batch B ($p = 0.18$), nominal sensors.
  - **S8 (Null baseline):** `1,000` parts single batch ($p = 0.10$ throughout), nominal sensors.

### 2.2 Corrected Event Schemas & Deduplication Keys (`REV-01`)

| Event Type | Required Fields | Deduplication Key (Keep Earliest `ingest_ts`) |
|---|---|---|
| `sensor_reading` | `run_id`, `event_type`, `station_id`, `channel`, `event_ts`, `ingest_ts`, `value`, `seq` | `(run_id, station_id, channel, seq)` |
| `part_at_station` | `run_id`, `event_type`, `part_id`, `station_id`, `ts_enter`, `ts_exit`, `event_ts` (`= ts_exit`), `ingest_ts`, `batch_id` | `(run_id, part_id, station_id)` |
| `inspection_result` | `run_id`, `event_type`, `part_id`, `station_id`, `image_key`, `defect_score`, `predicted_label`, `event_ts`, `ingest_ts`, `model_version` | `(run_id, part_id)` |

### 2.3 Attribution, Aggregation & Kinesis Rules
- **Kinesis Producer:** `PutRecords` (up to `500` records/call), partition key `station_id`, rate-limited to `~750 rec/s` (`< 1,000 rec/s` and `< 1 MB/s` 1-shard limit; ~78,000 events/run).
- **Sensor-to-Part Attribution:** Restrict exclusively to `station_id = 'M1'` and `ts_enter <= event_ts < ts_exit`. Flag overlapping `M1` part windows rather than guessing. Join `inspection_result` on `(run_id, part_id)`.
- **Window Stats & Missing Data:** Compute `mean`, `max`, `std` (`ddof=1`), `count`, and `expected_count` per channel. Partial windows (`0 < count < expected_count`) are flagged; missing channels (`count = 0`) remain `null` (zero imputation).
- **Ground-Truth Oracle (`OBJ-2`):** Recorded by the simulator **before** fault injection (`Simulator Ground-Truth Manifest`). Pandas is **not** the oracle. If optional Flink is attempted (`Python 3.11` + Maven JVM JARs, hard 60-min cap), equivalence requires `ddof=1`, deterministic replay `ingest_ts`, and `abs_tol = 1e-9`.

---

## 3. Temporal `as_of`, S3 Lakehouse & DynamoDB Contracts (`P4` / `P5`)

### 3.1 S3 Bucket Layout & Parquet Format
- **Bucket:** `rcia-<env>-<account>-data` (private, SSE-S3, HTTPS-only, all 4 Block Public Access settings enabled, 7-day lifecycle on scratch prefixes).
- **Prefixes:** `raw/`, `images/`, `models/`, `lake/`, `quarantine/`, `docs/` (1–2 page manual), `athena-results/`.
- **Parquet Layout:** Immutable compacted Snappy Parquet (`1` file per `run_id` partition).

### 3.2 `as_of` Filtering & Completeness (`REV-02`, `REV-03`)
- **Events:** Filter `event_ts <= as_of AND ingest_ts <= as_of`.
- **In-flight `part_at_station`:** Filter `ts_enter <= as_of AND ingest_ts <= as_of`; exclude or null `ts_exit > as_of`.
- **Late-Event Completeness (`REV-03` — Option A Accepted):** Hold stream emission until `ts_exit + max_late_buffer` (`10 s`) so late arrivals set `complete = false` before immutable Parquet write while routing late readings to `quarantine/`.
- **Glue & Athena:** Schema via Athena DDL (no Crawlers) + Partition Projection on `run_id`; Athena Workgroup with `EnforceWorkGroupConfiguration=true` and `BytesScannedCutoffPerQuery = 1 GB`.
- **DynamoDB:** On-Demand table storing append-only timestamped snapshots (`SK = effective_ts`, queried with `SK <= as_of`; never mutable `active_batch`) and evidence requests with server-hardcoded `status = "PROPOSED"` (`D-12`).

---

## 4. ML Pipeline & SageMaker Batch Transform (`P1` / `P3`)

- **Dataset:** Kaggle Casting Product Dataset (`300×300` grayscale, `6,633` train [`3,758 def_front`, `2,875 ok_front`], `715` test [`453 def_front`, `262 ok_front`], `CC BY-NC-ND 4.0`). Do not mix `512×512` and `300×300` folders.
- **Leakage Check (`REV-06`):** Run **8-way dihedral `pHash`** (4 rotations × 2 flips) or pretrained **ResNet18 `avgpool` 512-d cosine similarity** to cluster near-duplicates before cluster-grouped stratified train/val splitting.
- **Label Mapping Trap (`REV-06`):** `torchvision.datasets.ImageFolder` assigns `def_front -> 0`, `ok_front -> 1` alphabetically. Explicitly read `class_to_idx["def_front"]`, optimize decision `threshold` on validation F1, and persist both in `metadata.json`.
- **Training & Export:** Kaggle GPU (Colab backup, checkpoint every epoch, **zero AWS credentials**). Export `model.tar.gz` (`state_dict()`, `code/inference.py` loading `resnet18(weights=None)`, `metadata.json`), split manifests, and metrics JSON. Treat `F1 < 0.96` as a debugging red flag; target `FPR <= 0.02`.
- **Inference:** Upload artifacts via local AWS CLI, run **SageMaker AI Batch Transform** (`ml.m5.large`) once on the `715` test images, cache prediction JSON in S3, and auto-terminate (`$0` idle).

---

## 5. Statistical Engine & Guarded Bedrock Agent (`P6` / `P7`)

### 5.1 Deterministic Scorer (`REV-04`)
- **Primary Model:** Logistic regression `defect ~ batch + standardized(spindle_temp, vibration, feed_rate)` using `statsmodels` with **`image_key`-clustered SEs** (or image-cluster bootstrap) to account for 715-image resampling.
- **Decision Rules:**
  - Evaluate `batch` via logistic regression Wald/LRT 95% CI or two-proportion Newcombe CI against `0` (**do not** require non-overlapping marginal 95% CIs).
  - Flag a sensor channel only if its coefficient CI excludes `0` after **Bonferroni `k = 3`** ($\alpha = 0.0167$).
  - Minimum sample guard: `< 200` parts or `< 20` defects or severe collinearity → `inconclusive` (`N = 200` provides `~37%` power for `0.10 -> 0.18`, serving strictly as an early-window guard).
- **Bernoulli CUSUM:** Frozen `(p0=0.10, p1=0.18, k=0.1367, h=11.0)` calibrated on S8 dev seeds for `< 2%` false-alarm rate (`CUSUM_FROZEN` in `config.py`).
- **Confounding Caveat:** `parts_since_maintenance` correlates at $r = \sqrt{3}/2 \approx 0.866$ ($\text{VIF} = 4.0$) with `batch` in S1; keep out of primary regression and emit explicit `HYPOTHESIS-NEEDS-EXPERIMENT` caveat.

### 5.2 Bedrock Agent & Verifier
- **Runtime:** Local Python `boto3` `bedrock-runtime` `converse()` with `toolConfig` (`us.amazon.nova-pro-v1:0` / `us.amazon.nova-2-lite-v1:0` verified by `p0_check_bedrock.py`). **AgentCore excluded.** Offline lakehouse queries use stdlib `sqlite3` (`LocalSQLiteBackend`) over PyArrow-loaded Parquet; live AWS queries use `AthenaBackend`.
- **6 Guarded Tools:** `defect_rate_by_batch_and_window`, `sensor_summaries`, `maintenance_history`, `hypothesis_scorer`, `manual_lookup` (section lookup in S3 `docs/`, no vector DB), `propose_evidence_request` (`status = "PROPOSED"` hardcoded server-side).
- **Validation & Verification:** Strict **Pydantic** validation on all `toolUse.input` (Bedrock Guardrails do not inspect `toolUse.input`). `Evidence ID Verifier` confirms every cited `evidence_id` exists in the current `as_of`-filtered tool pool; `Typed Claim Validator` enforces `OBSERVED` / `INFERRED` / `HYPOTHESIS-NEEDS-EXPERIMENT` (never `OBSERVED` cause on `batch`, never claims an experiment ran).

---

## 6. Security, IAM & Cost Controls (`P0` / `P8`)

- **IAM:** Local SSO/role profile; no credentials in code/notebooks. S3 policies include `s3:ListBucket` with `s3:prefix` condition. Bedrock policies allow `bedrock:InvokeModel` on both `inference-profile/*` (`us-east-1`) and multi-region `foundation-model/*`.
- **Network & Logs:** Stay on default VPC (avoiding NAT Gateway `~$32/mo`). Set 7-day retention and delete created CloudWatch Log Groups during teardown.
- **Budget & Teardown:** `$40` AWS Budget alarm (`50/75/90/100%`, credits excluded; 8–24 h lag). Run `check_running_resources.py` (checking Flink, SageMaker, Kinesis, ECR, CW Logs) before every stop. Estimated run spend: `~$1.20–$4.00` (covered by `$50–$100` credits).

| Service / Item | `us-east-1` Rate | Est. Run Cost | Idle Risk |
|---|---|---:|---|
| **Managed Flink** (2 KPUs, optional) | `$0.22/hr` (10-min min) | `~$0.44–$0.88` (`$0` if cut) | `~$158.40/mo` if left running |
| **SageMaker Batch Transform** (`ml.m5.large`) | `~$0.10–$0.13/hr` | `~$0.05–$0.25` | `$0` (auto-terminates) |
| **Kinesis Data Streams** (1 shard) | `$0.015/hr` + `$0.014/1M PUTs` | `~$0.06–$0.12` | `~$10.80/mo` if left running |
| **Amazon Bedrock** (Nova Pro / Nova 2 Lite) | Pay-per-token | `~$0.10–$0.50` (~200k tok) | `$0` |
| **Athena, DynamoDB, S3, Budgets** | `$5/TB`, `$1.25/1M W`, `$0.023/GB-mo` | `< $0.05` | `$0` |

---

## 7. Evaluation Matrix (`OBJ-1`–`OBJ-6`) & 21.5-Hour Schedule

| ID | Objective & Target | Verification Method | Oracle / Guard |
|---|---|---|---|
| **OBJ-1** | Classifier `Precision >= 0.88`, `Recall >= 0.85` (`F1 < 0.96` red flag) | Metrics + confusion matrix on 715 test split + leakage report | 8-way dihedral `pHash` / embedding audit (`REV-06`) |
| **OBJ-2** | `100%` part-to-data linkage precision/recall on clean data | Offline evaluation on clean & faulted runs (`ddof=1`, `abs_tol = 1e-9`) | Simulator clean pre-fault manifest (NOT pandas) |
| **OBJ-3** | Athena batch-comparison query `<= 3.5 s` on real table | Measured latency on single-file-per-run Snappy Parquet | `EnforceWorkGroupConfiguration=true`, `1 GB` cutoff |
| **OBJ-4** | `>= 9/10` correct cause rankings (`5 × S1`, `5 × S8`) | Batch ranked first in S1; normal variation in S8 | Frozen S8-calibrated CUSUM + clustered SEs (`REV-04`) |
| **OBJ-5** | `100%` pass on metamorphic `as_of` leakage tests | Append post-`as_of` rows/snapshots; assert report JSON unchanged | `ts_enter <= as_of`, `ingest_ts <= as_of`, `SK <= as_of` |
| **OBJ-6** | Total spend `< $50` (`$40` alarm; est. `~$1.20–$4.00`) | Billing check + `check_running_resources.py` | `$0` active Flink/SageMaker/Kinesis/CW logs at end |

### Phased `P0`–`P8` Execution Schedule (`21.5 h` Estimated)

| Phase | Deliverable | Revised Est. | Fallback / Gate |
|---|---|---:|---|
| **P0** | `p0_bootstrap.py`, `p0_check_bedrock.py`, `check_running_resources.py` | **1.5 h** | Coarse scoped IAM roles if needed |
| **P1** | Kaggle notebook: dihedral pHash, ResNet18, `metadata.json`, `model.tar.gz` | **3.5 h** | Google Colab backup |
| **P2** | Simulator (`REV-01`), faults, manual, clean-manifest oracle, linkage tests | **3.5 h** | Keep 3 ch, 1,000 parts, 1 maintenance |
| **P3** | S3 upload + SageMaker Batch Transform (`ml.m5.large`) 715 scores | **2.0 h** | Local `inference.py` test pre-upload |
| **P4** | Kinesis `PutRecords` (`~750/s`) + 60-min Flink spike OR Python/pandas | **1.5 h** | Hard abort at 60 min → Python/pandas |
| **P5** | Glue DDL + Partition Projection, 1 GB Athena workgroup, `OBJ-3 <= 3.5 s` | **1.5 h** | Single Snappy Parquet per `run_id` |
| **P6** | LogReg (clustered SEs, Bonferroni `k=3`), CUSUM, 6 `as_of` tools, tests | **3.0 h** | Pre-calibrate CUSUM on 3 S8 dev seeds |
| **P7** | Local Bedrock `converse()` agent, JSON schema, `evidence_id` verifier | **2.5 h** | Schema-feedback retry loop |
| **P8** | 10 eval runs (`S1×5`, `S8×5`), `OBJ-5` metamorphic tests, demo MP4, teardown | **2.5 h** | Reduce eval seeds `5 -> 3` if needed |

- **Cut Order:** (1) AgentCore pre-cut → (2) Batch Transform pre-decided → (3) Hard 60-min Flink abort → (4) Eval seeds `5 -> 3` → (5) Never cut `P8` teardown & demo.

### Cloud Hosting (`ECS Fargate + Public ALB`)
- **Stack & Automation:** `infra/ecs-fargate.yaml` + `Dockerfile` + `src/aws_capstone_project/ops/deploy_ecs.py` (`deploy-ecs` CLI).
- **Runtime:** `ECS Fargate` (`0.5 vCPU`, `1 GB` RAM) behind a public `ALB` (`:80` -> `:8501`) serving the Factorio `1 part/sec` Streamlit viewer (`viewer/app.py`) with S3 part image preview (`images/test_715/`) and live Bedrock Nova Pro + DynamoDB investigation.
- **IAM Permissions:** Task role scoped to S3 (`GetObject`, `ListBucket`, `GetBucketLocation`, `PutObject` for Athena results), Glue/Athena (`StartQueryExecution`, `GetQueryResults`, etc.), DynamoDB (`Query`, `PutItem`, `UpdateItem`), and Bedrock (`InvokeModel`, `Converse`).
