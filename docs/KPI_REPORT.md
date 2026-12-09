# KPI & Verification Report — DEPI Final Project (`NHA-5-135`)

**Proposal:** [Project_Proposal.md](../Project_Proposal.md) · **Spec:** [TECHNICAL_SPEC.md](../TECHNICAL_SPEC.md) · **Decisions:** [DECISIONS.md](../DECISIONS.md)

> [!NOTE]
> Both **offline verification** (`LocalSQLiteBackend`) and **live AWS end-to-end verification** (`uv run aws-capstone-demo --mode live --use-kinesis --output-dir outputs/demo`) passed all `OBJ-1`–`OBJ-6` gates (`all_objectives_passed: true`). The Factorio `1 part/sec` Streamlit viewer is deployed on `ECS Fargate + Public ALB` (`rcia-dev-ecs` in `us-east-1`).

---

## 1. Objectives Matrix (`OBJ-1`–`OBJ-6`)

| ID | Target | Verification Scope | Observed Result | Status |
|---|---|---|---|---|
| **OBJ-1** | `Precision >= 0.88`, `Recall >= 0.85` (`FPR <= 0.02`, `F1 >= 0.96`) + leakage audit | Executed `p1_kaggle_resnet18.ipynb` (`6,633` train / `715` test, `879` cross-split duplicates dropped from train only) + `ml/inference.py` CPU smoke test | Notebook: `P=0.996`, `R=1.000`, `FPR=0.0076`, `F1=0.998` (`tn=260, fp=2, fn=0, tp=453`); synthetic offline demo cache: `P=0.996`, `R=0.985`, `FPR=0.0076`, `F1=0.990` | `VERIFIED` |
| **OBJ-2** | `100%` clean-run linkage vs. Simulator Pre-Fault Manifest (`ddof=1`, `abs_tol=1e-9`) | Offline & live Kinesis stream join (`tests/test_sim_and_oracle_obj2.py`, `cli_demo.py`) + `REV-03` quarantine verification | **100% exact match** (`15,000/15,000` stat checks, `P=1.0000`, `R=1.0000`, `0` overlaps); faulted runs route late arrivals to `quarantine/` & set `complete = False` | `VERIFIED (LIVE & OFFLINE)` |
| **OBJ-3** | Athena batch-comparison query `<= 3.5 s` (`1 GB` scan cap) | `LocalSQLiteBackend` offline + live `AthenaBackend` (`--mode live --use-kinesis`) with Partition Projection & `1 GB` workgroup cap | Live Athena `861.00 ms` (`24,664` bytes scanned); offline SQLite `369.02 ms` | `VERIFIED (LIVE & OFFLINE)` |
| **OBJ-4** | `>= 9/10` correct cause rankings (`5 × S1`, `5 × S8`) | Deterministic `image_key`-clustered LogReg (Bonferroni `k=3`, $\alpha=0.05$) + frozen CUSUM (`h=11.0`) + Bedrock Nova Pro (`us.amazon.nova-pro-v1:0`) | **9 / 10 (90%)** (`5/5` `S1` ranked `material_batch` #1; `4/5` `S8` `normal_variation`; `S8 seed 66` honest Type-I `feed_rate` false alarm at $\alpha=0.05$; `0%` CUSUM FPR) | `VERIFIED (LIVE & OFFLINE)` |
| **OBJ-5** | `100%` pass on metamorphic `as_of` leakage tests | Post-`as_of` row/ingest/DynamoDB snapshot injection (`tests/test_eval_cli_viewer_smoke.py`, `tests/test_lakehouse_as_of_rev02_obj5.py`) | **100% identical outputs** across batch, sensor, and scorer tools (`diffs = {}`) | `VERIFIED (LIVE & OFFLINE)` |
| **OBJ-6** | Total spend `< $50` (`$40` alarm) + `$0` idle ephemeral resources | `p0_bootstrap.py` (`$40` budget + HTTPS/BPA S3 + scoped IAM) + `check_running_resources.py` after live Kinesis run | `active_billable_count: 0` (ephemeral Kinesis/SageMaker/Flink torn down); ECS Fargate viewer (`rcia-dev-ecs`) running on-demand | `VERIFIED (LIVE)` |

---

## 2. Ten-Seed Evaluation Details (`OBJ-4` — `5 × S1`, `5 × S8`)

| Scenario | Seed | Scorer Status | Top Ranked Factor | CUSUM Max (`h=11.0`) | Correct |
|---|---:|---|---|---:|---|
| `S1` | `11` | `cause_ranked` | `material_batch` | `17.78` (alarm) | `True` |
| `S1` | `22` | `cause_ranked` | `material_batch` | `28.34` (alarm) | `True` |
| `S1` | `33` | `cause_ranked` | `material_batch` | `27.60` (alarm) | `True` |
| `S1` | `44` | `cause_ranked` | `material_batch` | `20.87` (alarm) | `True` |
| `S1` | `55` | `cause_ranked` | `material_batch` | `36.63` (alarm) | `True` |
| `S8` | `66` | `cause_ranked` | `feed_rate` (Type-I $\alpha=0.05$) | `4.34` | `False` |
| `S8` | `77` | `normal_variation` | `normal_variation` | — | `True` |
| `S8` | `99` | `normal_variation` | `normal_variation` | — | `True` |
| `S8` | `111` | `normal_variation` | `normal_variation` | — | `True` |
| `S8` | `133` | `normal_variation` | `normal_variation` | — | `True` |

---

## 3. Repository Submission & Privacy Status

- **Secret Scan:** `git log -p --all` verified zero hardcoded AWS keys or credentials.
- **GitHub Repository Visibility:** `gh repo view nhahub/NHA-5-135` previously reported `"visibility": "public"` with `"admin": false` on the local `gh` token; an `nhahub` organization administrator must switch `nhahub/NHA-5-135` to **Private** prior to cohort discussion.
