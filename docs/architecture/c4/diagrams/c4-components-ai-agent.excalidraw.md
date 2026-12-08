---
excalidraw-plugin: parsed
tags:
  - excalidraw
  - c4-architecture
---
==⚠ Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==

# Excalidraw Data

## Text Elements
C4 Level 3b — Component Diagram: Local Investigation & AI Agent Strict Separation: LLM Orchestration vs. Guarded as_of Data & Deterministic Scorer ^t0000001

Project Operator [Person] Submits (run_id, as_of) ^t0000003

Container: Local Investigation & AI Agent App [Python 3.12] ^t0000005

4. Verification & Reporting Layer ^t0000007

Evidence ID Verifier [RECOMMENDED] Cross-checks IDs vs. tool pool ^t0000009

Typed Claim Validator [RECOMMENDED] OBSERVED/INFERRED/HYPOTHESIS Blocks causal proof claims ^t0000011

Report Generator [PLANNED] Fixed-section JSON + MD ^t0000013

1. LLM Orchestration & Tool Guard Layer (Zero SQL / Math) ^t0000015

Agent Orchestration Loop [PLANNED / REC] Drives Converse turns & verification ^t0000017

Tool Registry [PLANNED] 6 parameterized tools ^t0000019

Server-Side Input Validation [RECOMMENDED • Pydantic] Checks toolUse.input ^t0000021

Bedrock Converse Adapter [RECOMMENDED] boto3 converse() (no AgentCore) ^t0000023

2. Guarded Data Access & as_of Temporal Layer ^t0000025

as_of Filtering Layer [RECOMMENDED] event_ts<=as_of, ingest_ts<=as_of, ts_enter<=as_of (null ts_exit>as_of), SK<=as_of ^t0000027

Evidence Retrieval [PLANNED] docs/ lookup + evidence_ids ^t0000029

Athena Query Tools [PLANNED / REC] Parameterized SQL templates ^t0000031

DynamoDB Request Interface [PLANNED / REC] SK<=as_of & status='PROPOSED' ^t0000033

3. Deterministic Statistical & Ranking Engine (Zero LLM Math) ^t0000035

Deterministic LogReg Scorer [RECOMMENDED • statsmodels] image_key-clustered SEs, 95% CI, Bonferroni k=3, N>=200 guard ^t0000037

CUSUM Detector [RECOMMENDED • numpy] Frozen (p0, k, h) calibrated on S8 dev seeds (<2% FPR) ^t0000039

Hypothesis Ranking Engine [RECOMMENDED] Ranks batch, sensors, distractor, faults & normal variation ^t0000041

Amazon Bedrock Runtime [External AWS] Converse API ^t0000043

Amazon Athena [External AWS] 1 GB scan limit ^t0000045

Amazon DynamoDB [External AWS] Snapshots & PROPOSED ^t0000047

Amazon S3: docs/ [External AWS] 1-2p synthetic manual ^t0000049

Investigation ^t0000051

Schemas ^t0000053

toolUse.input ^t0000055

toolConfig ^t0000057

converse() ^t0000059

Validated args ^t0000061

Tag IDs ^t0000063

Clamped params ^t0000065

SK<=as_of ^t0000067

Parameterized SQL ^t0000069

Query / PutItem ^t0000071

GetObject ^t0000073

Part records ^t0000075

Defect series ^t0000077

CIs & caveats ^t0000079

Shift date ^t0000081

Ranked claims ^t0000083

Draft + pool ^t0000085

Checked IDs ^t0000087

Typed claims ^t0000089

Evidence Report ^t0000091

Legend ^t0000092

Planned Component ^t0000094

Recommended Component ^t0000096

External AWS Service ^t0000098

%%
## Drawing
```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin/releases/tag/2.29.2",
  "elements": [
    {
      "id": "t0000001",
      "type": "text",
      "x": 40,
      "y": 16,
      "width": 1010.2,
      "height": 57.2,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0001",
      "roundness": null,
      "seed": 1001,
      "version": 1,
      "versionNonce": 2001,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "C4 Level 3b \u2014 Component Diagram: Local Investigation & AI Agent\nStrict Separation: LLM Orchestration vs. Guarded as_of Data & Deterministic Scorer",
      "originalText": "C4 Level 3b \u2014 Component Diagram: Local Investigation & AI Agent\nStrict Separation: LLM Orchestration vs. Guarded as_of Data & Deterministic Scorer",
      "rawText": "C4 Level 3b \u2014 Component Diagram: Local Investigation & AI Agent\nStrict Separation: LLM Orchestration vs. Guarded as_of Data & Deterministic Scorer",
      "fontSize": 22,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000002",
      "type": "rectangle",
      "x": 40,
      "y": 145,
      "width": 195,
      "height": 90,
      "angle": 0,
      "strokeColor": "#052E56",
      "backgroundColor": "#08427B",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0002",
      "roundness": {
        "type": 3
      },
      "seed": 1002,
      "version": 1,
      "versionNonce": 2002,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000003",
          "type": "text"
        },
        {
          "id": "a0000050",
          "type": "arrow"
        },
        {
          "id": "a0000090",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000003",
      "type": "text",
      "x": 50,
      "y": 155,
      "width": 175,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#FFFFFF",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0003",
      "roundness": null,
      "seed": 1003,
      "version": 1,
      "versionNonce": 2003,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Project Operator\n[Person]\nSubmits (run_id, as_of)",
      "originalText": "Project Operator\n[Person]\nSubmits (run_id, as_of)",
      "rawText": "Project Operator\n[Person]\nSubmits (run_id, as_of)",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000002",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000004",
      "type": "rectangle",
      "x": 265,
      "y": 95,
      "width": 1105,
      "height": 840,
      "angle": 0,
      "strokeColor": "#2B6CB0",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0004",
      "roundness": {
        "type": 3
      },
      "seed": 1004,
      "version": 1,
      "versionNonce": 2004,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000005",
      "type": "text",
      "x": 279,
      "y": 103,
      "width": 462.6,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#1A365D",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0005",
      "roundness": null,
      "seed": 1005,
      "version": 1,
      "versionNonce": 2005,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Container: Local Investigation & AI Agent App [Python 3.12]",
      "originalText": "Container: Local Investigation & AI Agent App [Python 3.12]",
      "rawText": "Container: Local Investigation & AI Agent App [Python 3.12]",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000006",
      "type": "rectangle",
      "x": 285,
      "y": 130,
      "width": 295,
      "height": 375,
      "angle": 0,
      "strokeColor": "#64748B",
      "backgroundColor": "#F8FAFC",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0006",
      "roundness": {
        "type": 3
      },
      "seed": 1006,
      "version": 1,
      "versionNonce": 2006,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000007",
      "type": "text",
      "x": 299,
      "y": 138,
      "width": 258.7,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0007",
      "roundness": null,
      "seed": 1007,
      "version": 1,
      "versionNonce": 2007,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "4. Verification & Reporting Layer",
      "originalText": "4. Verification & Reporting Layer",
      "rawText": "4. Verification & Reporting Layer",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000008",
      "type": "rectangle",
      "x": 305,
      "y": 170,
      "width": 255,
      "height": 85,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0008",
      "roundness": {
        "type": 3
      },
      "seed": 1008,
      "version": 1,
      "versionNonce": 2008,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000009",
          "type": "text"
        },
        {
          "id": "a0000084",
          "type": "arrow"
        },
        {
          "id": "a0000086",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000009",
      "type": "text",
      "x": 315,
      "y": 180,
      "width": 235,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0009",
      "roundness": null,
      "seed": 1009,
      "version": 1,
      "versionNonce": 2009,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Evidence ID Verifier\n[RECOMMENDED]\nCross-checks IDs vs. tool pool",
      "originalText": "Evidence ID Verifier\n[RECOMMENDED]\nCross-checks IDs vs. tool pool",
      "rawText": "Evidence ID Verifier\n[RECOMMENDED]\nCross-checks IDs vs. tool pool",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000008",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000010",
      "type": "rectangle",
      "x": 305,
      "y": 280,
      "width": 255,
      "height": 95,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0010",
      "roundness": {
        "type": 3
      },
      "seed": 1010,
      "version": 1,
      "versionNonce": 2010,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000011",
          "type": "text"
        },
        {
          "id": "a0000086",
          "type": "arrow"
        },
        {
          "id": "a0000088",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000011",
      "type": "text",
      "x": 315,
      "y": 290,
      "width": 235,
      "height": 67.6,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0011",
      "roundness": null,
      "seed": 1011,
      "version": 1,
      "versionNonce": 2011,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Typed Claim Validator\n[RECOMMENDED]\nOBSERVED/INFERRED/HYPOTHESIS\nBlocks causal proof claims",
      "originalText": "Typed Claim Validator\n[RECOMMENDED]\nOBSERVED/INFERRED/HYPOTHESIS\nBlocks causal proof claims",
      "rawText": "Typed Claim Validator\n[RECOMMENDED]\nOBSERVED/INFERRED/HYPOTHESIS\nBlocks causal proof claims",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000010",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000012",
      "type": "rectangle",
      "x": 305,
      "y": 400,
      "width": 255,
      "height": 85,
      "angle": 0,
      "strokeColor": "#1A365D",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0012",
      "roundness": {
        "type": 3
      },
      "seed": 1012,
      "version": 1,
      "versionNonce": 2012,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000013",
          "type": "text"
        },
        {
          "id": "a0000088",
          "type": "arrow"
        },
        {
          "id": "a0000090",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000013",
      "type": "text",
      "x": 315,
      "y": 410,
      "width": 235,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0013",
      "roundness": null,
      "seed": 1013,
      "version": 1,
      "versionNonce": 2013,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Report Generator\n[PLANNED]\nFixed-section JSON + MD",
      "originalText": "Report Generator\n[PLANNED]\nFixed-section JSON + MD",
      "rawText": "Report Generator\n[PLANNED]\nFixed-section JSON + MD",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000012",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000014",
      "type": "rectangle",
      "x": 615,
      "y": 130,
      "width": 735,
      "height": 245,
      "angle": 0,
      "strokeColor": "#64748B",
      "backgroundColor": "#F8FAFC",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0014",
      "roundness": {
        "type": 3
      },
      "seed": 1014,
      "version": 1,
      "versionNonce": 2014,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000015",
      "type": "text",
      "x": 629,
      "y": 138,
      "width": 446.9,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0015",
      "roundness": null,
      "seed": 1015,
      "version": 1,
      "versionNonce": 2015,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "1. LLM Orchestration & Tool Guard Layer (Zero SQL / Math)",
      "originalText": "1. LLM Orchestration & Tool Guard Layer (Zero SQL / Math)",
      "rawText": "1. LLM Orchestration & Tool Guard Layer (Zero SQL / Math)",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000016",
      "type": "rectangle",
      "x": 820,
      "y": 168,
      "width": 290,
      "height": 85,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0016",
      "roundness": {
        "type": 3
      },
      "seed": 1016,
      "version": 1,
      "versionNonce": 2016,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000017",
          "type": "text"
        },
        {
          "id": "a0000050",
          "type": "arrow"
        },
        {
          "id": "a0000052",
          "type": "arrow"
        },
        {
          "id": "a0000054",
          "type": "arrow"
        },
        {
          "id": "a0000056",
          "type": "arrow"
        },
        {
          "id": "a0000082",
          "type": "arrow"
        },
        {
          "id": "a0000084",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000017",
      "type": "text",
      "x": 830,
      "y": 178,
      "width": 270,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0017",
      "roundness": null,
      "seed": 1017,
      "version": 1,
      "versionNonce": 2017,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Agent Orchestration Loop\n[PLANNED / REC]\nDrives Converse turns & verification",
      "originalText": "Agent Orchestration Loop\n[PLANNED / REC]\nDrives Converse turns & verification",
      "rawText": "Agent Orchestration Loop\n[PLANNED / REC]\nDrives Converse turns & verification",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000016",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000018",
      "type": "rectangle",
      "x": 635,
      "y": 275,
      "width": 185,
      "height": 85,
      "angle": 0,
      "strokeColor": "#1A365D",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0018",
      "roundness": {
        "type": 3
      },
      "seed": 1018,
      "version": 1,
      "versionNonce": 2018,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000019",
          "type": "text"
        },
        {
          "id": "a0000052",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000019",
      "type": "text",
      "x": 645,
      "y": 285,
      "width": 165,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0019",
      "roundness": null,
      "seed": 1019,
      "version": 1,
      "versionNonce": 2019,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Tool Registry\n[PLANNED]\n6 parameterized tools",
      "originalText": "Tool Registry\n[PLANNED]\n6 parameterized tools",
      "rawText": "Tool Registry\n[PLANNED]\n6 parameterized tools",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000018",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000020",
      "type": "rectangle",
      "x": 845,
      "y": 275,
      "width": 228,
      "height": 85,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0020",
      "roundness": {
        "type": 3
      },
      "seed": 1020,
      "version": 1,
      "versionNonce": 2020,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000021",
          "type": "text"
        },
        {
          "id": "a0000054",
          "type": "arrow"
        },
        {
          "id": "a0000060",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000021",
      "type": "text",
      "x": 855,
      "y": 285,
      "width": 208,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0021",
      "roundness": null,
      "seed": 1021,
      "version": 1,
      "versionNonce": 2021,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Server-Side Input Validation\n[RECOMMENDED \u2022 Pydantic]\nChecks toolUse.input",
      "originalText": "Server-Side Input Validation\n[RECOMMENDED \u2022 Pydantic]\nChecks toolUse.input",
      "rawText": "Server-Side Input Validation\n[RECOMMENDED \u2022 Pydantic]\nChecks toolUse.input",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000020",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000022",
      "type": "rectangle",
      "x": 1095,
      "y": 275,
      "width": 250,
      "height": 85,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0022",
      "roundness": {
        "type": 3
      },
      "seed": 1022,
      "version": 1,
      "versionNonce": 2022,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000023",
          "type": "text"
        },
        {
          "id": "a0000056",
          "type": "arrow"
        },
        {
          "id": "a0000058",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000023",
      "type": "text",
      "x": 1105,
      "y": 285,
      "width": 230,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0023",
      "roundness": null,
      "seed": 1023,
      "version": 1,
      "versionNonce": 2023,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Bedrock Converse Adapter\n[RECOMMENDED]\nboto3 converse() (no AgentCore)",
      "originalText": "Bedrock Converse Adapter\n[RECOMMENDED]\nboto3 converse() (no AgentCore)",
      "rawText": "Bedrock Converse Adapter\n[RECOMMENDED]\nboto3 converse() (no AgentCore)",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000022",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000024",
      "type": "rectangle",
      "x": 615,
      "y": 400,
      "width": 735,
      "height": 255,
      "angle": 0,
      "strokeColor": "#64748B",
      "backgroundColor": "#F8FAFC",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0024",
      "roundness": {
        "type": 3
      },
      "seed": 1024,
      "version": 1,
      "versionNonce": 2024,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000025",
      "type": "text",
      "x": 629,
      "y": 408,
      "width": 352.8,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0025",
      "roundness": null,
      "seed": 1025,
      "version": 1,
      "versionNonce": 2025,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "2. Guarded Data Access & as_of Temporal Layer",
      "originalText": "2. Guarded Data Access & as_of Temporal Layer",
      "rawText": "2. Guarded Data Access & as_of Temporal Layer",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000026",
      "type": "rectangle",
      "x": 685,
      "y": 435,
      "width": 520,
      "height": 87,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0026",
      "roundness": {
        "type": 3
      },
      "seed": 1026,
      "version": 1,
      "versionNonce": 2026,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000027",
          "type": "text"
        },
        {
          "id": "a0000060",
          "type": "arrow"
        },
        {
          "id": "a0000062",
          "type": "arrow"
        },
        {
          "id": "a0000064",
          "type": "arrow"
        },
        {
          "id": "a0000066",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000027",
      "type": "text",
      "x": 695,
      "y": 445,
      "width": 500,
      "height": 67.6,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0027",
      "roundness": null,
      "seed": 1027,
      "version": 1,
      "versionNonce": 2027,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "as_of Filtering Layer\n[RECOMMENDED]\nevent_ts<=as_of, ingest_ts<=as_of,\nts_enter<=as_of (null ts_exit>as_of), SK<=as_of",
      "originalText": "as_of Filtering Layer\n[RECOMMENDED]\nevent_ts<=as_of, ingest_ts<=as_of,\nts_enter<=as_of (null ts_exit>as_of), SK<=as_of",
      "rawText": "as_of Filtering Layer\n[RECOMMENDED]\nevent_ts<=as_of, ingest_ts<=as_of,\nts_enter<=as_of (null ts_exit>as_of), SK<=as_of",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000026",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000028",
      "type": "rectangle",
      "x": 635,
      "y": 545,
      "width": 221,
      "height": 90,
      "angle": 0,
      "strokeColor": "#1A365D",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0028",
      "roundness": {
        "type": 3
      },
      "seed": 1028,
      "version": 1,
      "versionNonce": 2028,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000029",
          "type": "text"
        },
        {
          "id": "a0000062",
          "type": "arrow"
        },
        {
          "id": "a0000072",
          "type": "arrow"
        },
        {
          "id": "a0000074",
          "type": "arrow"
        },
        {
          "id": "a0000076",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000029",
      "type": "text",
      "x": 645,
      "y": 555,
      "width": 201,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0029",
      "roundness": null,
      "seed": 1029,
      "version": 1,
      "versionNonce": 2029,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Evidence Retrieval\n[PLANNED]\ndocs/ lookup + evidence_ids",
      "originalText": "Evidence Retrieval\n[PLANNED]\ndocs/ lookup + evidence_ids",
      "rawText": "Evidence Retrieval\n[PLANNED]\ndocs/ lookup + evidence_ids",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000028",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000030",
      "type": "rectangle",
      "x": 870,
      "y": 545,
      "width": 221,
      "height": 90,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0030",
      "roundness": {
        "type": 3
      },
      "seed": 1030,
      "version": 1,
      "versionNonce": 2030,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000031",
          "type": "text"
        },
        {
          "id": "a0000064",
          "type": "arrow"
        },
        {
          "id": "a0000068",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000031",
      "type": "text",
      "x": 880,
      "y": 555,
      "width": 201,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0031",
      "roundness": null,
      "seed": 1031,
      "version": 1,
      "versionNonce": 2031,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Athena Query Tools\n[PLANNED / REC]\nParameterized SQL templates",
      "originalText": "Athena Query Tools\n[PLANNED / REC]\nParameterized SQL templates",
      "rawText": "Athena Query Tools\n[PLANNED / REC]\nParameterized SQL templates",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000030",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000032",
      "type": "rectangle",
      "x": 1110,
      "y": 545,
      "width": 236,
      "height": 90,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0032",
      "roundness": {
        "type": 3
      },
      "seed": 1032,
      "version": 1,
      "versionNonce": 2032,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000033",
          "type": "text"
        },
        {
          "id": "a0000066",
          "type": "arrow"
        },
        {
          "id": "a0000070",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000033",
      "type": "text",
      "x": 1120,
      "y": 555,
      "width": 216,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0033",
      "roundness": null,
      "seed": 1033,
      "version": 1,
      "versionNonce": 2033,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "DynamoDB Request Interface\n[PLANNED / REC]\nSK<=as_of & status='PROPOSED'",
      "originalText": "DynamoDB Request Interface\n[PLANNED / REC]\nSK<=as_of & status='PROPOSED'",
      "rawText": "DynamoDB Request Interface\n[PLANNED / REC]\nSK<=as_of & status='PROPOSED'",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000032",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000034",
      "type": "rectangle",
      "x": 285,
      "y": 675,
      "width": 1065,
      "height": 240,
      "angle": 0,
      "strokeColor": "#64748B",
      "backgroundColor": "#F8FAFC",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0034",
      "roundness": {
        "type": 3
      },
      "seed": 1034,
      "version": 1,
      "versionNonce": 2034,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000035",
      "type": "text",
      "x": 299,
      "y": 683,
      "width": 478.2,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0035",
      "roundness": null,
      "seed": 1035,
      "version": 1,
      "versionNonce": 2035,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "3. Deterministic Statistical & Ranking Engine (Zero LLM Math)",
      "originalText": "3. Deterministic Statistical & Ranking Engine (Zero LLM Math)",
      "rawText": "3. Deterministic Statistical & Ranking Engine (Zero LLM Math)",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000036",
      "type": "rectangle",
      "x": 310,
      "y": 715,
      "width": 275,
      "height": 110,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0036",
      "roundness": {
        "type": 3
      },
      "seed": 1036,
      "version": 1,
      "versionNonce": 2036,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000037",
          "type": "text"
        },
        {
          "id": "a0000074",
          "type": "arrow"
        },
        {
          "id": "a0000078",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000037",
      "type": "text",
      "x": 320,
      "y": 725,
      "width": 255,
      "height": 67.6,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0037",
      "roundness": null,
      "seed": 1037,
      "version": 1,
      "versionNonce": 2037,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Deterministic LogReg Scorer\n[RECOMMENDED \u2022 statsmodels]\nimage_key-clustered SEs, 95% CI,\nBonferroni k=3, N>=200 guard",
      "originalText": "Deterministic LogReg Scorer\n[RECOMMENDED \u2022 statsmodels]\nimage_key-clustered SEs, 95% CI,\nBonferroni k=3, N>=200 guard",
      "rawText": "Deterministic LogReg Scorer\n[RECOMMENDED \u2022 statsmodels]\nimage_key-clustered SEs, 95% CI,\nBonferroni k=3, N>=200 guard",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000036",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000038",
      "type": "rectangle",
      "x": 640,
      "y": 715,
      "width": 265,
      "height": 110,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0038",
      "roundness": {
        "type": 3
      },
      "seed": 1038,
      "version": 1,
      "versionNonce": 2038,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000039",
          "type": "text"
        },
        {
          "id": "a0000076",
          "type": "arrow"
        },
        {
          "id": "a0000080",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000039",
      "type": "text",
      "x": 650,
      "y": 725,
      "width": 245,
      "height": 67.6,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0039",
      "roundness": null,
      "seed": 1039,
      "version": 1,
      "versionNonce": 2039,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "CUSUM Detector\n[RECOMMENDED \u2022 numpy]\nFrozen (p0, k, h) calibrated\non S8 dev seeds (<2% FPR)",
      "originalText": "CUSUM Detector\n[RECOMMENDED \u2022 numpy]\nFrozen (p0, k, h) calibrated\non S8 dev seeds (<2% FPR)",
      "rawText": "CUSUM Detector\n[RECOMMENDED \u2022 numpy]\nFrozen (p0, k, h) calibrated\non S8 dev seeds (<2% FPR)",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000038",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000040",
      "type": "rectangle",
      "x": 975,
      "y": 715,
      "width": 330,
      "height": 110,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0040",
      "roundness": {
        "type": 3
      },
      "seed": 1040,
      "version": 1,
      "versionNonce": 2040,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000041",
          "type": "text"
        },
        {
          "id": "a0000078",
          "type": "arrow"
        },
        {
          "id": "a0000080",
          "type": "arrow"
        },
        {
          "id": "a0000082",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000041",
      "type": "text",
      "x": 985,
      "y": 725,
      "width": 310,
      "height": 67.6,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0041",
      "roundness": null,
      "seed": 1041,
      "version": 1,
      "versionNonce": 2041,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Hypothesis Ranking Engine\n[RECOMMENDED]\nRanks batch, sensors, distractor,\nfaults & normal variation",
      "originalText": "Hypothesis Ranking Engine\n[RECOMMENDED]\nRanks batch, sensors, distractor,\nfaults & normal variation",
      "rawText": "Hypothesis Ranking Engine\n[RECOMMENDED]\nRanks batch, sensors, distractor,\nfaults & normal variation",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000040",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000042",
      "type": "rectangle",
      "x": 1405,
      "y": 275,
      "width": 225,
      "height": 85,
      "angle": 0,
      "strokeColor": "#4A5568",
      "backgroundColor": "#718096",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0042",
      "roundness": {
        "type": 3
      },
      "seed": 1042,
      "version": 1,
      "versionNonce": 2042,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000043",
          "type": "text"
        },
        {
          "id": "a0000058",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000043",
      "type": "text",
      "x": 1415,
      "y": 285,
      "width": 205,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#FFFFFF",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0043",
      "roundness": null,
      "seed": 1043,
      "version": 1,
      "versionNonce": 2043,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Amazon Bedrock Runtime\n[External AWS]\nConverse API",
      "originalText": "Amazon Bedrock Runtime\n[External AWS]\nConverse API",
      "rawText": "Amazon Bedrock Runtime\n[External AWS]\nConverse API",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000042",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000044",
      "type": "rectangle",
      "x": 1405,
      "y": 420,
      "width": 225,
      "height": 85,
      "angle": 0,
      "strokeColor": "#4A5568",
      "backgroundColor": "#718096",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0044",
      "roundness": {
        "type": 3
      },
      "seed": 1044,
      "version": 1,
      "versionNonce": 2044,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000045",
          "type": "text"
        },
        {
          "id": "a0000068",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000045",
      "type": "text",
      "x": 1415,
      "y": 430,
      "width": 205,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#FFFFFF",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0045",
      "roundness": null,
      "seed": 1045,
      "version": 1,
      "versionNonce": 2045,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Amazon Athena\n[External AWS]\n1 GB scan limit",
      "originalText": "Amazon Athena\n[External AWS]\n1 GB scan limit",
      "rawText": "Amazon Athena\n[External AWS]\n1 GB scan limit",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000044",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000046",
      "type": "rectangle",
      "x": 1405,
      "y": 545,
      "width": 225,
      "height": 85,
      "angle": 0,
      "strokeColor": "#4A5568",
      "backgroundColor": "#718096",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0046",
      "roundness": null,
      "seed": 1046,
      "version": 1,
      "versionNonce": 2046,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000047",
          "type": "text"
        },
        {
          "id": "a0000070",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000047",
      "type": "text",
      "x": 1415,
      "y": 555,
      "width": 205,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#FFFFFF",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0047",
      "roundness": null,
      "seed": 1047,
      "version": 1,
      "versionNonce": 2047,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Amazon DynamoDB\n[External AWS]\nSnapshots & PROPOSED",
      "originalText": "Amazon DynamoDB\n[External AWS]\nSnapshots & PROPOSED",
      "rawText": "Amazon DynamoDB\n[External AWS]\nSnapshots & PROPOSED",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000046",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000048",
      "type": "rectangle",
      "x": 1405,
      "y": 670,
      "width": 225,
      "height": 85,
      "angle": 0,
      "strokeColor": "#4A5568",
      "backgroundColor": "#718096",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0048",
      "roundness": null,
      "seed": 1048,
      "version": 1,
      "versionNonce": 2048,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000049",
          "type": "text"
        },
        {
          "id": "a0000072",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000049",
      "type": "text",
      "x": 1415,
      "y": 680,
      "width": 205,
      "height": 50.7,
      "angle": 0,
      "strokeColor": "#FFFFFF",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0049",
      "roundness": null,
      "seed": 1049,
      "version": 1,
      "versionNonce": 2049,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Amazon S3: docs/\n[External AWS]\n1-2p synthetic manual",
      "originalText": "Amazon S3: docs/\n[External AWS]\n1-2p synthetic manual",
      "rawText": "Amazon S3: docs/\n[External AWS]\n1-2p synthetic manual",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000048",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000050",
      "type": "arrow",
      "x": 136.1,
      "y": 145.0,
      "width": 830.0,
      "height": 56.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0050",
      "roundness": {
        "type": 2
      },
      "seed": 1050,
      "version": 1,
      "versionNonce": 2050,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000051",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          -1.1,
          -33.0
        ],
        [
          828.9,
          -33.0
        ],
        [
          828.9,
          23.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000002",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000016",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000051",
      "type": "text",
      "x": 480.0,
      "y": 100.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0051",
      "roundness": null,
      "seed": 1051,
      "version": 1,
      "versionNonce": 2051,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Investigation",
      "originalText": "Investigation",
      "rawText": "Investigation",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000050",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000052",
      "type": "arrow",
      "x": 870.7,
      "y": 253.0,
      "width": 50.7,
      "height": 22.8,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0052",
      "roundness": {
        "type": 2
      },
      "seed": 1052,
      "version": 1,
      "versionNonce": 2052,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000053",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          -50.7,
          22.8
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000016",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000018",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000053",
      "type": "text",
      "x": 775.3,
      "y": 252.4,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0053",
      "roundness": null,
      "seed": 1053,
      "version": 1,
      "versionNonce": 2053,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Schemas",
      "originalText": "Schemas",
      "rawText": "Schemas",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000052",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000054",
      "type": "arrow",
      "x": 962.6,
      "y": 253.0,
      "width": 1.2,
      "height": 22.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0054",
      "roundness": {
        "type": 2
      },
      "seed": 1054,
      "version": 1,
      "versionNonce": 2054,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000055",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          -1.2,
          22.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000016",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000020",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000055",
      "type": "text",
      "x": 892.0,
      "y": 252.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0055",
      "roundness": null,
      "seed": 1055,
      "version": 1,
      "versionNonce": 2055,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "toolUse.input",
      "originalText": "toolUse.input",
      "rawText": "toolUse.input",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000054",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000056",
      "type": "arrow",
      "x": 1066.3,
      "y": 253.0,
      "width": 52.4,
      "height": 22.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0056",
      "roundness": {
        "type": 2
      },
      "seed": 1056,
      "version": 1,
      "versionNonce": 2056,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000057",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          52.4,
          22.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000016",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000022",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000057",
      "type": "text",
      "x": 1022.5,
      "y": 252.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0057",
      "roundness": null,
      "seed": 1057,
      "version": 1,
      "versionNonce": 2057,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "toolConfig",
      "originalText": "toolConfig",
      "rawText": "toolConfig",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000056",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000058",
      "type": "arrow",
      "x": 1345.0,
      "y": 317.5,
      "width": 60.0,
      "height": 1.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0058",
      "roundness": {
        "type": 2
      },
      "seed": 1058,
      "version": 1,
      "versionNonce": 2058,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000059",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          60.0,
          0.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000022",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000042",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000059",
      "type": "text",
      "x": 1305.0,
      "y": 305.5,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0059",
      "roundness": null,
      "seed": 1059,
      "version": 1,
      "versionNonce": 2059,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "converse()",
      "originalText": "converse()",
      "rawText": "converse()",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000058",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000060",
      "type": "arrow",
      "x": 955.3,
      "y": 360.0,
      "width": 6.5,
      "height": 75.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0060",
      "roundness": {
        "type": 2
      },
      "seed": 1060,
      "version": 1,
      "versionNonce": 2060,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000061",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          -6.5,
          75.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000020",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000026",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000061",
      "type": "text",
      "x": 882.0,
      "y": 385.5,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0061",
      "roundness": null,
      "seed": 1061,
      "version": 1,
      "versionNonce": 2061,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Validated args",
      "originalText": "Validated args",
      "rawText": "Validated args",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000060",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000062",
      "type": "arrow",
      "x": 867.2,
      "y": 522.0,
      "width": 41.2,
      "height": 23.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0062",
      "roundness": {
        "type": 2
      },
      "seed": 1062,
      "version": 1,
      "versionNonce": 2062,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000063",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          -41.2,
          23.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000026",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000028",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000063",
      "type": "text",
      "x": 776.6,
      "y": 521.5,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0063",
      "roundness": null,
      "seed": 1063,
      "version": 1,
      "versionNonce": 2063,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Tag IDs",
      "originalText": "Tag IDs",
      "rawText": "Tag IDs",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000062",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000064",
      "type": "arrow",
      "x": 958.8,
      "y": 522.0,
      "width": 7.3,
      "height": 23.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0064",
      "roundness": {
        "type": 2
      },
      "seed": 1064,
      "version": 1,
      "versionNonce": 2064,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000065",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          7.3,
          23.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000026",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000030",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000065",
      "type": "text",
      "x": 892.5,
      "y": 521.5,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0065",
      "roundness": null,
      "seed": 1065,
      "version": 1,
      "versionNonce": 2065,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Clamped params",
      "originalText": "Clamped params",
      "rawText": "Clamped params",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000064",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000066",
      "type": "arrow",
      "x": 1055.4,
      "y": 522.0,
      "width": 58.4,
      "height": 23.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0066",
      "roundness": {
        "type": 2
      },
      "seed": 1066,
      "version": 1,
      "versionNonce": 2066,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000067",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          58.4,
          23.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000026",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000032",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000067",
      "type": "text",
      "x": 1014.6,
      "y": 521.5,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0067",
      "roundness": null,
      "seed": 1067,
      "version": 1,
      "versionNonce": 2067,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "SK<=as_of",
      "originalText": "SK<=as_of",
      "rawText": "SK<=as_of",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000066",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000068",
      "type": "arrow",
      "x": 1052.7,
      "y": 545.0,
      "width": 352.3,
      "height": 83.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0068",
      "roundness": {
        "type": 2
      },
      "seed": 1068,
      "version": 1,
      "versionNonce": 2068,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000069",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          27.3,
          -17.0
        ],
        [
          232.3,
          -17.0
        ],
        [
          232.3,
          -83.0
        ],
        [
          352.3,
          -82.7
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000030",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000044",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000069",
      "type": "text",
      "x": 1112.5,
      "y": 516.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0069",
      "roundness": null,
      "seed": 1069,
      "version": 1,
      "versionNonce": 2069,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Parameterized SQL",
      "originalText": "Parameterized SQL",
      "rawText": "Parameterized SQL",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000068",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000070",
      "type": "arrow",
      "x": 1346.0,
      "y": 589.0,
      "width": 59.0,
      "height": 1.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0070",
      "roundness": {
        "type": 2
      },
      "seed": 1070,
      "version": 1,
      "versionNonce": 2070,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000071",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          59.0,
          -0.5
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000032",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000046",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000071",
      "type": "text",
      "x": 1305.5,
      "y": 576.7,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0071",
      "roundness": null,
      "seed": 1071,
      "version": 1,
      "versionNonce": 2071,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Query / PutItem",
      "originalText": "Query / PutItem",
      "rawText": "Query / PutItem",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000070",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000072",
      "type": "arrow",
      "x": 745.2,
      "y": 635.0,
      "width": 661.2,
      "height": 35.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0072",
      "roundness": {
        "type": 2
      },
      "seed": 1072,
      "version": 1,
      "versionNonce": 2072,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000073",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          -0.2,
          25.0
        ],
        [
          634.8,
          25.0
        ],
        [
          661.0,
          35.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000028",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000048",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000073",
      "type": "text",
      "x": 992.5,
      "y": 648.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0073",
      "roundness": null,
      "seed": 1073,
      "version": 1,
      "versionNonce": 2073,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "GetObject",
      "originalText": "GetObject",
      "rawText": "GetObject",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000072",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000074",
      "type": "arrow",
      "x": 635.0,
      "y": 590.0,
      "width": 188.0,
      "height": 125.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0074",
      "roundness": {
        "type": 2
      },
      "seed": 1074,
      "version": 1,
      "versionNonce": 2074,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000075",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          -25.0,
          0.0
        ],
        [
          -25.0,
          110.0
        ],
        [
          -188.0,
          110.0
        ],
        [
          -187.9,
          125.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000028",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000036",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000075",
      "type": "text",
      "x": 458.5,
      "y": 688.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0075",
      "roundness": null,
      "seed": 1075,
      "version": 1,
      "versionNonce": 2075,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Part records",
      "originalText": "Part records",
      "rawText": "Part records",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000074",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000076",
      "type": "arrow",
      "x": 752.2,
      "y": 635.0,
      "width": 12.0,
      "height": 80.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0076",
      "roundness": {
        "type": 2
      },
      "seed": 1076,
      "version": 1,
      "versionNonce": 2076,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000077",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          12.0,
          80.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000028",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000038",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000077",
      "type": "text",
      "x": 688.2,
      "y": 663.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0077",
      "roundness": null,
      "seed": 1077,
      "version": 1,
      "versionNonce": 2077,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Defect series",
      "originalText": "Defect series",
      "rawText": "Defect series",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000076",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000078",
      "type": "arrow",
      "x": 447.2,
      "y": 825.0,
      "width": 693.0,
      "height": 40.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0078",
      "roundness": {
        "type": 2
      },
      "seed": 1078,
      "version": 1,
      "versionNonce": 2078,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000079",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          -0.2,
          40.0
        ],
        [
          692.8,
          40.0
        ],
        [
          692.8,
          0.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000036",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000040",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000079",
      "type": "text",
      "x": 723.5,
      "y": 853.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0079",
      "roundness": null,
      "seed": 1079,
      "version": 1,
      "versionNonce": 2079,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "CIs & caveats",
      "originalText": "CIs & caveats",
      "rawText": "CIs & caveats",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000078",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000080",
      "type": "arrow",
      "x": 905.0,
      "y": 770.0,
      "width": 70.0,
      "height": 1.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0080",
      "roundness": {
        "type": 2
      },
      "seed": 1080,
      "version": 1,
      "versionNonce": 2080,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000081",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          70.0,
          0.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000038",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000040",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000081",
      "type": "text",
      "x": 870.0,
      "y": 758.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0081",
      "roundness": null,
      "seed": 1081,
      "version": 1,
      "versionNonce": 2081,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Shift date",
      "originalText": "Shift date",
      "rawText": "Shift date",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000080",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000082",
      "type": "arrow",
      "x": 1140.0,
      "y": 715.0,
      "width": 542.0,
      "height": 462.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0082",
      "roundness": {
        "type": 2
      },
      "seed": 1082,
      "version": 1,
      "versionNonce": 2082,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000083",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          0.0,
          -50.0
        ],
        [
          -542.0,
          -50.0
        ],
        [
          -542.0,
          -457.0
        ],
        [
          -265.0,
          -457.0
        ],
        [
          -255.5,
          -462.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000040",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000016",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000083",
      "type": "text",
      "x": 799.0,
      "y": 653.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0083",
      "roundness": null,
      "seed": 1083,
      "version": 1,
      "versionNonce": 2083,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Ranked claims",
      "originalText": "Ranked claims",
      "rawText": "Ranked claims",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000082",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000084",
      "type": "arrow",
      "x": 820.0,
      "y": 211.0,
      "width": 260.0,
      "height": 1.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0084",
      "roundness": {
        "type": 2
      },
      "seed": 1084,
      "version": 1,
      "versionNonce": 2084,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000085",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          -260.0,
          1.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000016",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000008",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000085",
      "type": "text",
      "x": 620.0,
      "y": 199.5,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0085",
      "roundness": null,
      "seed": 1085,
      "version": 1,
      "versionNonce": 2085,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Draft + pool",
      "originalText": "Draft + pool",
      "rawText": "Draft + pool",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000084",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000086",
      "type": "arrow",
      "x": 432.5,
      "y": 255.0,
      "width": 1.0,
      "height": 25.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0086",
      "roundness": {
        "type": 2
      },
      "seed": 1086,
      "version": 1,
      "versionNonce": 2086,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000087",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          0.0,
          25.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000008",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000010",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000087",
      "type": "text",
      "x": 362.5,
      "y": 255.5,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0087",
      "roundness": null,
      "seed": 1087,
      "version": 1,
      "versionNonce": 2087,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Checked IDs",
      "originalText": "Checked IDs",
      "rawText": "Checked IDs",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000086",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000088",
      "type": "arrow",
      "x": 432.5,
      "y": 375.0,
      "width": 1.0,
      "height": 25.0,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0088",
      "roundness": {
        "type": 2
      },
      "seed": 1088,
      "version": 1,
      "versionNonce": 2088,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000089",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          0.0,
          25.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000010",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000012",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000089",
      "type": "text",
      "x": 362.5,
      "y": 375.5,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0089",
      "roundness": null,
      "seed": 1089,
      "version": 1,
      "versionNonce": 2089,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Typed claims",
      "originalText": "Typed claims",
      "rawText": "Typed claims",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000088",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000090",
      "type": "arrow",
      "x": 305.0,
      "y": 442.3,
      "width": 170.0,
      "height": 207.3,
      "angle": 0,
      "strokeColor": "#475569",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0090",
      "roundness": {
        "type": 2
      },
      "seed": 1090,
      "version": 1,
      "versionNonce": 2090,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000091",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "points": [
        [
          0.0,
          0.0
        ],
        [
          -170.0,
          -0.3
        ],
        [
          -167.9,
          -207.3
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000012",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000002",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000091",
      "type": "text",
      "x": 66.0,
      "y": 326.5,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#334155",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0091",
      "roundness": null,
      "seed": 1091,
      "version": 1,
      "versionNonce": 2091,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Evidence Report",
      "originalText": "Evidence Report",
      "rawText": "Evidence Report",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000090",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "t0000092",
      "type": "text",
      "x": 40,
      "y": 960,
      "width": 43.7,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0092",
      "roundness": null,
      "seed": 1092,
      "version": 1,
      "versionNonce": 2092,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Legend",
      "originalText": "Legend",
      "rawText": "Legend",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000093",
      "type": "rectangle",
      "x": 40,
      "y": 984,
      "width": 175,
      "height": 38,
      "angle": 0,
      "strokeColor": "#1A365D",
      "backgroundColor": "#85BBF0",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0093",
      "roundness": {
        "type": 3
      },
      "seed": 1093,
      "version": 1,
      "versionNonce": 2093,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000094",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000094",
      "type": "text",
      "x": 50,
      "y": 994,
      "width": 155,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0094",
      "roundness": null,
      "seed": 1094,
      "version": 1,
      "versionNonce": 2094,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Planned Component",
      "originalText": "Planned Component",
      "rawText": "Planned Component",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000093",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000095",
      "type": "rectangle",
      "x": 231,
      "y": 984,
      "width": 175,
      "height": 38,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "#63B3ED",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0095",
      "roundness": {
        "type": 3
      },
      "seed": 1095,
      "version": 1,
      "versionNonce": 2095,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000096",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000096",
      "type": "text",
      "x": 241,
      "y": 994,
      "width": 155,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#0F172A",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0096",
      "roundness": null,
      "seed": 1096,
      "version": 1,
      "versionNonce": 2096,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Recommended Component",
      "originalText": "Recommended Component",
      "rawText": "Recommended Component",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000095",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000097",
      "type": "rectangle",
      "x": 422,
      "y": 984,
      "width": 175,
      "height": 38,
      "angle": 0,
      "strokeColor": "#4A5568",
      "backgroundColor": "#718096",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0097",
      "roundness": {
        "type": 3
      },
      "seed": 1097,
      "version": 1,
      "versionNonce": 2097,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000098",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000098",
      "type": "text",
      "x": 432,
      "y": 994,
      "width": 155,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#FFFFFF",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0098",
      "roundness": null,
      "seed": 1098,
      "version": 1,
      "versionNonce": 2098,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "External AWS Service",
      "originalText": "External AWS Service",
      "rawText": "External AWS Service",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000097",
      "lineHeight": 1.25,
      "autoResize": true
    }
  ],
  "appState": {
    "gridSize": null,
    "viewBackgroundColor": "#ffffff"
  },
  "files": {}
}
```
%%
