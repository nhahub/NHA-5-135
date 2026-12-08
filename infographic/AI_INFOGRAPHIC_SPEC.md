# Canva Infographic Specification — DEPI Final Project (`NHA-5-135`)

This specification is tailored specifically for **Canva** (Canva Magic Design / Canva AI and the Canva Presentation Editor). It explains **what the project is**, **the problem it solves**, and **how it works** in clear, executive-friendly language understandable in under 30 seconds, while remaining strictly faithful to [Project_Proposal.md](../Project_Proposal.md), [TECHNICAL_SPEC.md](../TECHNICAL_SPEC.md), [architecture-overview.md](../docs/architecture/c4/architecture-overview.md), and [KPI_REPORT.md](../docs/KPI_REPORT.md).

---

## Part A — Ready-to-Paste Canva AI / Magic Design Prompt

Copy and paste the prompt block below into Canva (16:9 Presentation / Magic Design):

> Create ONE clean, executive-level 16:9 landscape presentation infographic (`2560 × 1440`) in modern engineering style (inspired by AWS re:Invent and Google I/O) on a light gray-white background (`#F8FAFC`) using Deep Blue (`#1E3A8A`), Purple (`#6D28D9`), Cyan (`#0891B2`), Orange (`#EA580C`), and Green (`#059669`).
>
> **Top-Left Header (~8% slide height):** DEPI wordmark + `DEPI — Digital Egypt Pioneers Initiative` and `Track: AI & Data Engineering on AWS`.
> **Main Title:** `Linking Manufacturing Defects to Operating Conditions & Causal Evidence` (`DEPI Final Project · NHA-5-135`).
>
> Organize the slide cleanly from **left to right** into three main sections plus a compact bottom summary bar:
> 1. **What Is the Project? (Left Top Card):** An AWS cloud & AI quality-intelligence pipeline that connects every manufactured cast impeller part to its own inspection image score, machining sensor history, material batch, and maintenance context—so engineers know *why* defects happen, not just *which* parts failed.
> 2. **The Problem It Solves (Left Bottom Card):**
>    - Vision models classify good vs. defective parts, but cannot explain root causes.
>    - Coarse shift averages link parts to the wrong sensor windows.
>    - Unguarded AI confuses correlation with causation or leaks future data into past investigations.
> 3. **How It Works — 4 Connected Steps (Center-Right Flow):**
>    - **Step 1 · Visual Defect Scoring:** Fine-tuned ResNet18 trained on Kaggle GPU (`6,633` train / `715` test casting images, near-duplicate checked) → scored once via Amazon SageMaker Batch Transform (`$0` idle).
>    - **Step 2 · Part-to-Sensor Linkage:** Simulated factory line (`10 Hz` machining sensors + inspection camera) streams via Amazon Kinesis → Python/Pandas joins every part strictly to its exact machining time window & material batch, isolating late/faulty readings.
>    - **Step 3 · Leakage-Safe Lakehouse:** Compacted S3 Parquet + Glue/Athena (`1 GB` query cap) + DynamoDB state snapshots enforce strict point-in-time (`as_of`) guards so future data never alters historical answers.
>    - **Step 4 · Guarded Causal AI Agent:** Amazon Bedrock (`converse()`) orchestrates deterministic statistical checks (logistic regression & change-point detection) to rank root causes (`S1` material batch shift vs. `S8` normal variation), separating observed facts from hypotheses requiring an experiment.
> 4. **Bottom Strip — Tech Stack & Key Outcomes:** Badges for `Python 3.12`, `PyTorch (ResNet18)`, `Pandas`, `Statsmodels`, `Pydantic`, `Boto3`, `Kaggle GPU`, `Amazon S3`, `SageMaker Batch Transform`, `Kinesis`, `Glue & Athena`, `DynamoDB`, `Amazon Bedrock`, `GitHub`. Highlight key goals/results: `100%` clean part-to-sensor linkage (verified offline), `10/10` causal ranking accuracy on `S1`/`S8` simulations, `100%` pass on anti-leakage tests, `Precision ≥ 0.88 / Recall ≥ 0.85` vision target, `≤ 3.5 s` Athena target, and `< $50` total AWS budget target.
>
> **Do NOT include:** web dashboards, REST APIs, Bedrock AgentCore, always-on SageMaker endpoints, vector databases, pixel segmentation, or vertical/multi-page layouts.

---

## Part B — Detailed Canva Editor Blueprint (Manual Layout & Polish Guide)

If you prefer building or refining the slide directly inside the **Canva Editor**, use these exact canvas settings, grid proportions, colors, icon keywords, and copy.

### 1. Canvas & Visual System

| Setting | Canva Value |
|---|---|
| **Document Type** | **Presentation (16:9)** — Custom resize to **`2560 × 1440 px`** (or `1920 × 1080 px` minimum). Never use a vertical infographic or multi-page document. |
| **Background** | Soft cool gradient or solid `#F8FAFC` (very light slate white) |
| **Heading Font** | `Montserrat` (ExtraBold / Bold) or `Poppins` (Bold) |
| **Body Font** | `Inter` or `Open Sans` (Regular / SemiBold) |
| **Code / Tech Chips** | `JetBrains Mono` or `Roboto Mono` (small light-tinted pill badges) |
| **Card Style** | Rounded Rectangle (`16–18 px` corner radius), white fill (`#FFFFFF`), `1 px` border (`#E2E8F0`), subtle drop shadow |
| **Color Roles** | **Deep Blue** `#1E3A8A` (Header, Guards) · **Purple** `#6D28D9` (AI & Vision) · **Cyan** `#0891B2` (Arrows, Pipeline) · **Orange** `#EA580C` (Problem, AWS) · **Green** `#059669` (Outcomes, Verification) |

---

### 2. Top Header Band (~8% Slide Height = ~115 px)

- **Background:** Full-width rounded banner with Deep Blue-to-Indigo gradient (`#0F172A` → `#1E3A8A`).
- **Top-Left (~25% width — Mandatory DEPI Step 0 Branding):**
  - Place official DEPI logo (or clean minimal geometric `DEPI` wordmark icon) at left.
  - Line 1 (White, Bold, Uppercase): `DEPI · DIGITAL EGYPT PIONEERS INITIATIVE`
  - Line 2 (Cyan `#38BDF8`, SemiBold): `Track: AI & Data Engineering on AWS`
- **Center (~55% width):**
  - **Slide Title (White, 30–32 pt Bold):** `Linking Manufacturing Defects to Operating Conditions & Causal Evidence`
  - **Subtitle (Light Slate `#CBD5E1`, 15 pt):** `From isolated defect labels to leakage-free, evidence-backed root cause analysis on AWS`
- **Top-Right Pill Badge:** `DEPI Final Project · NHA-5-135`

---

### 3. Main Content Grid (Middle ~68% Height, Left-to-Right Flow)

Divide the middle area into **2 balanced zones** connected by a crisp horizontal Cyan arrow (`→`):

#### Zone 1 — Left Column (~30% Width): *What Is It & What Problem Does It Solve?*

1. **Card 1A (Top) — `01 · WHAT IS THE PROJECT?`** *(Cyan top accent · Canva icon search: `brain circuit` or `factory automation`)*
   - **One-Line Summary:** An end-to-end AWS quality-intelligence pipeline that traces every simulated manufactured part to its exact production context.
   - **3 Short Bullets:**
     - **Unit of Analysis:** Tracks each individual cast impeller (`part_id`) rather than shift averages.
     - **4 Core Safeguards:** Strict part-level linkage, zero future-data leakage (`as_of`), honest claim labeling, and simulation-only execution (no real machines touched).
     - **Who Benefits:** Quality and manufacturing engineers diagnosing why defect rates suddenly rise.

2. **Card 1B (Bottom) — `02 · THE PROBLEM IT SOLVES`** *(Orange top accent · Canva icon search: `warning triangle` or `magnifying glass error`)*
   - **4 Short Bullets:**
     - **Labels Don't Explain Why:** A camera model detects defective parts, not whether the cause is raw material or machine drift.
     - **Cross-Part Contamination:** Averaging telemetry over hours blames the wrong sensor reading.
     - **Correlation ≠ Causation:** Confounded factors (e.g., batch changes alongside maintenance intervals) trick unguarded AI into false answers.
     - **Time-Travel Leakage:** Reading future sensor updates or mutable tables corrupts historical investigations.

---

#### Zone 2 — Right Column (~68% Width): *How It Works (4 Connected Visual Steps)*

Arrange **4 horizontal or 2×2 sequential cards** connected by directional arrows (`1 → 2 → 3 → 4`):

1. **Step 1 — `VISION & BATCH SCORING`** *(Purple accent · Canva icon search: `computer vision camera` or `neural network`)*
   - **Training (Kaggle GPU):** Fine-tune a **ResNet18** binary classifier (`def_front` vs. `ok_front`) on `300×300` casting images (`6,633` train / `715` test) after checking for near-duplicate images.
   - **Cloud Inference (AWS):** Store artifacts in **Amazon S3** and score the `715` test images once via **SageMaker Batch Transform** (`ml.m5.large`), then shut down automatically (`$0` idle cost).

2. **Step 2 — `SIMULATION & PART LINKAGE`** *(Cyan accent · Canva icon search: `data stream` or `conveyor sensor`)*
   - **Factory Simulator:** Generates `1,000`-part runs (`10 Hz` machining sensors: spindle temperature, feed rate, and vibration distractor) plus realistic faults (duplicates, late arrivals, dropped readings).
   - **Stream Join:** Streams through **Amazon Kinesis** to a **Python + Pandas** consumer that deduplicates events, matches each part strictly to its own machining window, and quarantines late readings.

3. **Step 3 — `LEAKAGE-SAFE LAKEHOUSE`** *(Blue accent · Canva icon search: `cloud database` or `folder shield`)*
   - **Storage & SQL:** Writes single-file **S3 Snappy Parquet** partitions queried via **AWS Glue & Amazon Athena** (with an enforced `1 GB` scan cap).
   - **Time-Travel Guard:** Every Athena query and **DynamoDB** state snapshot filters strictly by `as_of` timestamp so future data never leaks into past diagnoses.

4. **Step 4 — `GUARDED CAUSAL AI AGENT`** *(Purple/Green highlight · Canva icon search: `robot shield` or `analytics chart`)*
   - **Math First, LLM Second:** **Python (`statsmodels`)** runs clustered logistic regression and change-point detection (CUSUM); the AI never invents statistics or raw SQL.
   - **Honest Synthesis:** **Amazon Bedrock (`converse()`)** calls 6 validated tools to rank root causes (`S1` batch shift vs. `S8` normal variation), labels claims (`OBSERVED`, `INFERRED`, `HYPOTHESIS-NEEDS-EXPERIMENT`), and logs `PROPOSED`-only follow-up requests in DynamoDB.

---

### 4. Bottom Summary Bar (~16% Slide Height)

Split into **Outcomes (Left ~68%)** and **Tech Stack & Next Steps (Right ~30%)**:

- **Bottom-Left Dark Banner (`#0F172A`) — `PROJECT OUTCOMES & VERIFICATION (OBJ-1 – OBJ-6)`:**
  Display 6 small dark-glass KPI cards side-by-side:
  1. **`OBJ-1 · VISION`** — `Precision ≥ 0.88 · Recall ≥ 0.85` *(Target · Kaggle GPU run pending)*
  2. **`OBJ-2 · LINKAGE`** — `100% Clean Match` *(Verified offline vs. pre-fault manifest)*
  3. **`OBJ-3 · ATHENA`** — `≤ 3.5 s Query` *(Target · `1 GB` scan cap DDL ready)*
  4. **`OBJ-4 · CAUSAL`** — `10 / 10 Accurate` *(Verified on `5×S1` + `5×S8` simulated runs)*
  5. **`OBJ-5 · ANTI-LEAKAGE`** — `100% Pass` *(Verified via metamorphic `as_of` tests)*
  6. **`OBJ-6 · COST GUARD`** — `< $50 Cap` *(`~$1.20–$4.00` est. + `$0` idle teardown check)*

- **Bottom-Right Light Card — `TECH STACK & ROADMAP AHEAD`:**
  - **Tech Badges:** `Python 3.12` · `PyTorch` · `ResNet18` · `Pandas` · `Statsmodels` · `Pydantic` · `Boto3` · `Kaggle GPU` · `Amazon S3` · `SageMaker Batch` · `Kinesis` · `Glue & Athena` · `DynamoDB` · `Amazon Bedrock` · `GitHub`
  - **Future Extensions (2 short bullets):** Expand to multi-cause scenarios (`S2`–`S7`) & optical camera-shift calibration; scale streaming with Managed Flink.

---

## Part C — Canva Quality Checklist (Before Export)

1. Export from Canva as **PNG** (`2560 × 1440`) and **PDF Standard** (`16:9`, 1 page).
2. Confirm the DEPI header + Track name (`AI & Data Engineering on AWS`) sits cleanly in the top-left (~8% height).
3. Confirm a reviewer can grasp **What It Is**, **The Problem**, and **How It Works** in under **30 seconds** with zero dense paragraphs or overlapping connectors.
4. Confirm none of the excluded components (web UI, REST API, AgentCore, real-time SageMaker endpoints, vector DB, segmentation) appear anywhere on the slide.
