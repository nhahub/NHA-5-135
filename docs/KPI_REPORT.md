# KPI & Verification Report — DEPI Final Project (`NHA-5-135`)

**Proposal:** [Project_Proposal.md](../Project_Proposal.md) · **Spec:** [TECHNICAL_SPEC.md](../TECHNICAL_SPEC.md) · **Decisions:** [DECISIONS.md](../DECISIONS.md)

> [!NOTE]
> Local unit, linkage, scorer, and metamorphic `as_of` verification executed cleanly (`12/12` tests passing via `uv run pytest -v`). Live AWS (`P0`, `P3`, `P5`, `P7`, `P8`) and Kaggle GPU (`P1`) execution require external AWS `us-east-1` credentials (`~/.aws/` not configured locally) and running [p1_kaggle_resnet18.ipynb](../notebooks/p1_kaggle_resnet18.ipynb) on Kaggle GPU.

---

## 1. Objectives Matrix (`OBJ-1`–`OBJ-6`)

| ID | Target | Verification Scope | Observed Result | Status |
|---|---|---|---|---|
| **OBJ-1** | `Precision >= 0.88`, `Recall >= 0.85` on 715 test split + leakage audit | Local dihedral clustering & `class_to_idx` inference test (`tests/test_simulator_linkage.py`); full training in `notebooks/p1_kaggle_resnet18.ipynb` | Local `REV-06` unit checks pass; awaiting Kaggle GPU training run | `CODE READY / AWAITING KAGGLE RUN` |
| **OBJ-2** | `100%` clean-run linkage vs. Simulator Pre-Fault Manifest (`ddof=1`, `abs_tol=1e-9`) | Offline full stream join (`tests/test_simulator_linkage.py`) + `REV-03` Option A quarantine verification | **100% exact match** on clean manifest (`abs_tol = 1e-9`), `0` overlaps; faulted runs route late arrivals to `quarantine/` & set `complete = False` | `VERIFIED (OFFLINE)` |
| **OBJ-3** | Athena batch-comparison query `<= 3.5 s` (`1 GB` scan cap) | DDL & Partition Projection (`run_id`) + `1 GB` workgroup config implemented in `src/aws_capstone_project/lakehouse/athena_lakehouse.py` | DDL/workgroup generator implemented; live Athena benchmark requires AWS `us-east-1` credentials | `CODE READY / AWAITING AWS RUN` |
| **OBJ-4** | `>= 9/10` correct cause rankings (`5 × S1`, `5 × S8`) | Deterministic `image_key`-clustered LogReg (Bonferroni `k=3`) + frozen CUSUM across `10` faulted 1,000-part runs (`tests/test_scorer_and_verifier.py`) | **10 / 10 (100%)** (`5/5` `S1` ranked `material_batch` #1; `5/5` `S8` reported `normal_variation`) + mocked Bedrock `converse()` verifier pass | `VERIFIED (SIMULATED)` |
| **OBJ-5** | `100%` pass on metamorphic `as_of` leakage tests | Post-`as_of` row/ingest/DynamoDB snapshot injection (`tests/test_as_of_metamorphic.py`) | **100% identical outputs** across batch, sensor, and scorer tools; `active_batch_as_of` preserved (`Batch_A`) | `VERIFIED (OFFLINE)` |
| **OBJ-6** | Total spend `< $50` (`$40` alarm) + `$0` idle resources | `p0_bootstrap.py --dry-run` (`$40` budget + HTTPS/BPA S3 + scoped IAM) + `check_running_resources.py` | Dry-run IAM/S3/Budget specs verified; live AWS check requires `us-east-1` credentials | `CODE READY / AWAITING AWS RUN` |

---

## 2. Ten-Seed Evaluation Details (`OBJ-4` — `5 × S1`, `5 × S8`)

| Scenario | Seed | Scorer Status | Top Ranked Factor | Quarantine Rows |
|---|---:|---|---|---:|
| `S1` | `11` | `cause_ranked` | `material_batch` | `578` |
| `S1` | `22` | `cause_ranked` | `material_batch` | `601` |
| `S1` | `33` | `cause_ranked` | `material_batch` | `562` |
| `S1` | `44` | `cause_ranked` | `material_batch` | `596` |
| `S1` | `55` | `cause_ranked` | `material_batch` | `618` |
| `S8` | `66` | `normal_variation` | `normal_variation` | `603` |
| `S8` | `77` | `normal_variation` | `normal_variation` | `577` |
| `S8` | `88` | `normal_variation` | `normal_variation` | `593` |
| `S8` | `99` | `normal_variation` | `normal_variation` | `631` |
| `S8` | `111` | `normal_variation` | `normal_variation` | `580` |

---

## 3. Repository Submission & Privacy Status

- **Secret Scan:** `git log -p --all` verified zero hardcoded AWS keys or credentials.
- **GitHub Repository Visibility:** `gh repo view nhahub/NHA-5-135` currently reports `"visibility": "public"` with `"admin": false` on the local `gh` token; an `nhahub` organization administrator must switch `nhahub/NHA-5-135` to **Private** prior to cohort discussion.
