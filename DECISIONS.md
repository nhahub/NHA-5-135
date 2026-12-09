---
title: "Decisions & Build Notes Log"
type: decision-log
tags:
  - governance
  - decisions
---

# Decisions & Build Notes Log

Chronological log of architectural decisions, review resolutions, and phase build notes.  
Keep [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md) in sync with high-level status changes.

---

## Baseline & Proposal Decisions (Confirmed — 2026-12-07)

- **D-01 – D-20:** Accepted per [Project_Proposal.md](Project_Proposal.md) (recorded demo `D-16`, Kaggle/Colab ResNet18 training `D-18`, 715 test images scored once `D-07`, S1 + S8 only with `vibration` distractor `D-04`).
- **Execution Baseline:** Phased `P0`–`P8` build (`21.5 h` estimated), **existing AWS account** with Bedrock Anthropic & SageMaker CPU inference verified, and **`$50–$100` AWS credits** available.
- **Documentation Structure:** Adopted `DECISIONS.md` (detailed log) + [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md) (deep engineering specs) + [Project_Proposal.md](Project_Proposal.md).

---

## Technical Fixes & Pre-Build Gate Status (`REV-01`–`REV-06`)

`REV-01`–`REV-06` are all `ACCEPTED` and adopted into [Project_Proposal.md](Project_Proposal.md) and [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md):

| ID | Topic | Baseline Resolution | Status |
|---|---|---|---|
| **REV-01** | Event schemas & dedupe | Add `run_id`, `event_type`, `event_ts`, `ingest_ts` to all 3 schemas; dedupe sensors on `(run_id, station_id, channel, seq)`, `part_at_station` on `(run_id, part_id, station_id)`, `inspection_result` on `(run_id, part_id)`. | `ACCEPTED` |
| **REV-02** | `as_of` leakage | Filter `part_at_station` on `ts_enter <= as_of AND ingest_ts <= as_of` (null `ts_exit > as_of`); derive `active_batch` from Athena or append-only timestamped DynamoDB items (`SK=effective_ts`). | `ACCEPTED` |
| **REV-03** | Parquet `complete = false` | **Option A:** Hold stream emission until `ts_exit + max_late_buffer` (`10 s`) before Parquet write so late arrivals set `complete = false` and route late readings to `quarantine/`. | `ACCEPTED` |
| **REV-04** | Statistical rules | Drop non-overlapping 95% marginal CI check (keep logistic regression `batch` CI / Newcombe CI); freeze calibrated CUSUM `(p0, k, h)` on S8 dev seeds; use `image_key`-clustered SEs. | `ACCEPTED` |
| **REV-05** | Schedule & cuts | Budget `1.5 h` for P0, pre-cut AgentCore, commit to SageMaker **Batch Transform** (`ml.m5.large`), cap Flink at a 60-min spike (Python 3.11) or cut to `Kinesis -> Python -> pandas`, protect `2.5 h` for P8. | `ACCEPTED` |
| **REV-06** | ML leakage & label map | Use 8-way dihedral `pHash` or ResNet18 `avgpool` cosine similarity; persist `class_to_idx["def_front"]` and `threshold` in `model.tar.gz` (`metadata.json`). | `ACCEPTED` |

---

## Build Notes (Append Below During P0–P8)

- **2026-12-07 (Pre-Build Architecture Documentation):** Created the C4 architecture documentation model under `docs/architecture/c4/` using the recommended baseline.
- **2026-12-07 (Excalidraw/Mermaid Architecture & `doc2md` Tooling):** Replaced PlantUML `.puml`/`.svg` diagrams with 5 `.excalidraw.md` diagrams (`excalidraw_c4.py`) plus inline Mermaid flows, and added `uv run --group docs doc2md` (`pymupdf4llm` + `pandoc` + `libreoffice`). `REV-01`–`REV-06` remain `PENDING` confirmation before P1 implementation.
- **2026-12-07 (Architecture Diagram & Notes Review Remediation):** Audited all 5 Excalidraw C4 scenes and Markdown notes; added auto-fit text sizing, multi-point corridor arrow routing, and boundary enclosure sizing in `excalidraw_c4.py` (resolving 18 text-fit overflows, 34 arrow-through-box crossings, and 1 boundary clip), enforced all geometry invariants in `tests/test_excalidraw_c4.py`, eliminated the cyclic S3 node in [README.md](README.md)'s Mermaid diagram, and added an `as_of` / `REV-03` Mermaid flowchart to [docs/architecture/c4/architecture-overview.md](docs/architecture/c4/architecture-overview.md).
- **2026-12-08 (Engineering Spec & `docs/` Updates):** Created [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md) at repo root for deep engineering specs alongside `DECISIONS.md`, and streamlined `docs/architecture/c4/` notes to point deep specs to [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md).
- **2026-12-08 (Proposal Consolidation & Technical Review Elimination):** Condensed [Project_Proposal.md](Project_Proposal.md) into a concise baseline proposal, consolidated remaining `OBJ-1`–`OBJ-6` test matrix details into [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md), removed `PROPOSAL_TECHNICAL_REVIEW.md`, and updated all cross-references.
- **2026-12-08 (Full Project Cohesion Review):** Eliminated remaining cross-file inconsistencies: synced `REV-01`, `REV-02`, `REV-04`–`REV-06` as `ACCEPTED` (`REV-03` `PENDING` before `P4`), removed orphaned `CF-*` tags, aligned `21.5 h` (`P0`–`P8`) timeline math, updated `OBJ-1` wording, and synced dates/file lists across `DECISIONS.md`, `TECHNICAL_SPEC.md`, `README.md`, and `docs/architecture/c4/`.
- **2026-12-08 (GitHub Repository Setup & Documentation Alignment):** Configured `.gitignore`, added `.python-version` (`3.12`), updated `pyproject.toml`, replaced `README.md` with the cleaned project overview, converted cross-links to standard GitHub-compatible Markdown links, and aligned all tracked docs and C4 diagrams to the DEPI Final Project baseline.
- **2026-12-08 (Submission Infographic & Presentation Deck):** Built the 16:9 executive infographic (`infographic/infographic.png`, `infographic.pdf`, `infographic.html`) and 11-slide executive presentation (`presentation/presentation.pptx`, `presentation.pdf`, `presentation.html`) strictly aligned to [Project_Proposal.md](Project_Proposal.md), [TECHNICAL_SPEC.md](TECHNICAL_SPEC.md), and [docs/architecture/c4/architecture-overview.md](docs/architecture/c4/architecture-overview.md), with `OBJ-1`–`OBJ-6` labeled as Baseline Targets.
- **2026-12-08 (`REV-03` Option A Resolution):** Selected **Option A** (buffered emission at `ts_exit + 10 s` before Parquet write with `quarantine/` routing for late readings) to keep immutable Parquet rows self-contained and optimize `OBJ-3` Athena latency (`<= 3.5 s`).
- **2026-12-08 (`P0`–`P8` Application, Tests & KPI Report):** Implemented `P0` ops (`p0_bootstrap.py`, `p0_check_bedrock.py`, `check_running_resources.py`), `P1`/`P3` (`notebooks/p1_kaggle_resnet18.ipynb`, `ml/leakage.py`, `ml/inference.py`, `ml/batch_transform.py`), `P2`/`P4` (`sim/simulator.py`, `sim/manual_doc.py`, `stream/kinesis_producer.py`, `stream/consumer_join.py`), and `P5`–`P7` (`lakehouse/`, `agent/`); verified `12/12` `pytest` tests (`OBJ-2`, `OBJ-4` `10/10`, `OBJ-5`) and generated [docs/KPI_REPORT.md](docs/KPI_REPORT.md).
- **2026-12-08 (`P2` Simulator & Oracle C4 Parity Upgrade):** Upgraded `src/aws_capstone_project/sim/` to full C4 Level 3a & `TECHNICAL_SPEC.md` parity: added `REV-01` Pydantic schema validator (`sim/schemas.py`), dual-mode 715-image Batch Transform prediction cache loader with `453/262` fallback (`sim/prediction_cache.py`), JSONL manifest persistence & standalone `OBJ-2` clean-linkage dict evaluator (`sim/oracle.py`), chronological `build_event_stream()`, `DEV_SEEDS` vs. `EVAL_SEEDS` (`RK-5` in `config.py`), and `sim/cli.py` (offline staging, `--verify-oracle`, and Kinesis/DDB replay); verified `16/16` `pytest` tests passing.
- **2026-12-09 (Architecture & Codebase Simplification):** Consolidated the codebase while preserving all DEPI Project 19 AWS services (`S3`, `SageMaker Batch Transform`, `Kinesis`, `Glue/Athena`, `DynamoDB`, `Bedrock Converse`): removed broken `duckdb` (`SIGILL` on non-AVX2 CPU) in favor of stdlib `sqlite3` (`LocalSQLiteBackend`), deleted duplicate `viewer/live_engine.py` (`Batch_C`) and `sim/cli.py`, refactored `viewer/app.py` into a slim two-tab UI over the single pipeline, removed unused `ml/leakage.py` + `imagehash` (audit lives in `notebooks/p1_kaggle_resnet18.ipynb`), trimmed `ml/inference.py` to `x-image`/`json`, replaced 77k-event/run Pydantic loops with lightweight `slots=True` dataclasses, froze `CUSUM_H = 11.0` in `config.py`, set `DEMO_S8_SEED = 77` for clean showcase (`EVAL_SEEDS` kept honest at Bonferroni $\alpha=0.05$), relocated `excalidraw_c4.py` to `scripts/`, and synced docs to Amazon Nova models (`us.amazon.nova-pro-v1:0`, `us.amazon.nova-2-lite-v1:0`).
- **2026-12-09 (AWS ECS Fargate + ALB Deployment & Live Pipeline Verification):** Containerized the Factorio 1 part/sec Streamlit viewer (`Dockerfile`), provisioned `rcia-dev-ecs` via CloudFormation ([infra/ecs-fargate.yaml](infra/ecs-fargate.yaml)) + [ops/deploy_ecs.py](src/aws_capstone_project/ops/deploy_ecs.py) (`1 vCPU / 2 GB` Fargate + public ALB on default VPC, zero NAT Gateway, least-privilege TaskRole, on-demand Bedrock Nova Pro + DynamoDB investigation), verified live `aws-capstone-demo --mode live --use-kinesis` (`OBJ-1`–`OBJ-6` all `PASS`, Athena `861.00 ms`, `0` idle Kinesis/SageMaker/Flink resources), and verified live ALB health at `http://rcia-dev-alb-1308779674.us-east-1.elb.amazonaws.com`.
