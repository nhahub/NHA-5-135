---
title: "C4 Architecture Documentation Hub"
type: architecture-index
tags:
  - architecture
  - c4
  - excalidraw
  - mermaid
---

# C4 Architecture Documentation — DEPI AWS Capstone

**Project:** Linking Manufacturing Defects to Operating Conditions and Causal Evidence  
**Visualizers:** **Excalidraw** (`.excalidraw.md` interactive C4 diagrams) + **Mermaid** (inline flows inside Markdown notes)  
**Baseline:** Recommended Baseline ([Project_Proposal.md](../../../Project_Proposal.md) + [TECHNICAL_SPEC.md](../../../TECHNICAL_SPEC.md) + [DECISIONS.md](../../../DECISIONS.md))

---

## 1. Deliverables Index

| Artifact | Purpose | Vault Link / Embed |
|---|---|---|
| **Architecture Overview** | End-to-end purpose, principles, boundaries, Mermaid data flows, trust/temporal controls & repo mapping | [architecture-overview.md](architecture-overview.md) |
| **Architecture Decision Records** | 11 structured ADRs covering proposal, review corrections, unresolved choices & Excalidraw/Mermaid workflow | [architecture-decisions.md](architecture-decisions.md) |
| **L1 — System Context** | User, explicit system boundary & external systems (Kaggle, AWS, Bedrock) | [c4-context.excalidraw.md](diagrams/c4-context.excalidraw.md) |
| **L2 — Container** | Major applications, processing runtimes, AWS data stores, protocols & trust boundaries | [c4-container.excalidraw.md](diagrams/c4-container.excalidraw.md) |
| **L3a — Component: Data Processing** | 13 components across Simulator/Producer & Consumer/Pandas Join + manifest oracle | [c4-components-data-processing.excalidraw.md](diagrams/c4-components-data-processing.excalidraw.md) |
| **L3b — Component: AI Agent** | 14 components separating Bedrock `Converse` orchestration from deterministic scoring, `as_of` guards & verification | [c4-components-ai-agent.excalidraw.md](diagrams/c4-components-ai-agent.excalidraw.md) |
| **Deployment View** | Local workstation (Linux, `uv` Python 3.12), Kaggle GPU & AWS `us-east-1` persistent vs. ephemeral resources | [c4-deployment.excalidraw.md](diagrams/c4-deployment.excalidraw.md) |

---

## 2. Implementation Status & Verification Disclaimer

> [!note] Repository State (Verified 2026-12-08)
> Only the `uv` Python `3.12` scaffold (`pyproject.toml`, `.python-version`, `src/aws_capstone_project/__init__.py`), documentation utilities (`src/aws_capstone_project/tools/`), unit/geometry tests (`tests/`), `TECHNICAL_SPEC.md`, and architecture notes (`docs/architecture/`) exist. **No simulation, ML, streaming, or AWS application code is implemented yet.**

- `IMPLEMENTED`: Confirmed in repository code (scaffold + `doc2md` & `excalidraw_c4` doc tools).
- `PLANNED`: Specified in [Project_Proposal.md](../../../Project_Proposal.md), not yet built.
- `RECOMMENDED`: Added or corrected per [TECHNICAL_SPEC.md](../../../TECHNICAL_SPEC.md) and [DECISIONS.md](../../../DECISIONS.md) (`REV-01`–`REV-06`).
- `OPTIONAL`: Time-boxed or backup alternative (Managed Service for Apache Flink under a 60-minute cap; Google Colab backup).

---

## 3. Viewing & Regenerating Diagrams

- **Viewing:** Open the `.excalidraw.md` files under `diagrams/` with any Excalidraw-compatible viewer, or view the inline Mermaid diagrams in [architecture-overview.md](architecture-overview.md).
- **Regenerating C4 Excalidraw Scenes:**
  ```bash
  uv run python -m aws_capstone_project.tools.excalidraw_c4
  ```
