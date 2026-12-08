---
excalidraw-plugin: parsed
tags:
  - excalidraw
  - c4-architecture
---
==⚠ Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==

# Excalidraw Data

## Text Elements
C4 Level 2 — Container Diagram Applications, Processing Runtimes, AWS Data Stores & Trust Boundaries ^t0000001

Project Operator / Developer [Person] ^t0000003

Kaggle Training Env [Zero AWS Creds] ^t0000005

Model Training Notebook [PLANNED / RECOMMENDED] Kaggle GPU (Colab Optional) Dihedral pHash + ResNet18 -> model.tar.gz + metadata.json ^t0000007

Casting Product Dataset [EXTERNAL • CC BY-NC-ND 4.0] 6,633 train / 715 test (300x300) ^t0000009

Workstation [Linux, Python 3.12 uv .venv, AWS CLI/SSO] ^t0000011

Ops & Governance CLI [IMPLEMENTED scaffold + tools] [PLANNED P0 / teardown] uv .venv, S3 uploads, p0_bootstrap ^t0000013

Simulator & Kinesis Producer [PLANNED / RECOMMENDED] 1,000 parts/run (S1/S8), M1/CAM1, 10 Hz sensors, faults, manifest, PutRecords (~750 rec/s) ^t0000015

Python Consumer & Pandas [RECOMMENDED Baseline] Dedupe, M1 window join, quarantine, Snappy Parquet writer (no imputation) ^t0000017

Local Investigation & AI Agent [PLANNED / RECOMMENDED] Bedrock Converse loop, Pydantic, as_of guards, LogReg+CUSUM, Verifier ^t0000019

AWS Account — us-east-1 [IAM Least-Privilege & Private Storage Boundary] ^t0000021

SageMaker Batch Transform [RECOMMENDED • Ephemeral] ml.m5.large scores 715 images once Auto-terminates ($0 idle) ^t0000023

Amazon S3 Bucket [PLANNED • Private SSE-S3] raw/, images/, models/, lake/, quarantine/, docs/, athena-results/ ^t0000025

Kinesis Data Streams [PLANNED • 1 Shard] partition key: station_id ~750 rec/s (<1,000 cap) ^t0000027

Managed Apache Flink [OPTIONAL • 60-min Spike] PyFlink 3.11 + JVM JARs (2 KPUs) Mutually exclusive w/ Consumer ^t0000029

Amazon DynamoDB [PLANNED / RECOMMENDED] Timestamped snapshots (SK<=as_of) PROPOSED-only evidence requests ^t0000031

Amazon Athena Workgroup [PLANNED / RECOMMENDED] EnforceWorkGroupConfiguration=true 1 GB scan cutoff, as_of SQL ^t0000033

AWS Glue Data Catalog [PLANNED / RECOMMENDED] Athena DDL + Partition Projection (run_id, no Crawlers) ^t0000035

Amazon Bedrock Runtime [RECOMMENDED] Converse API (us.anthropic.claude-*) AgentCore excluded from baseline ^t0000037

Reads images ^t0000039

Trains & downloads ^t0000041

P0 & staging ^t0000043

Runs S1/S8 ^t0000045

as_of query ^t0000047

Uploads artifacts ^t0000049

Triggers 1x job ^t0000051

715 scores ^t0000053

Cached scores ^t0000055

PutRecords ~750/s ^t0000057

SK snapshots ^t0000059

GetRecords ^t0000061

Parquet lake/quarantine ^t0000063

OPTIONAL ALT ^t0000065

OPTIONAL Parquet ^t0000067

Schemas ^t0000069

Scans Parquet ^t0000071

Parameterized SQL ^t0000073

SK<=as_of / PROPOSED ^t0000075

docs/ manual ^t0000077

Converse API ^t0000079

Legend ^t0000080

Implemented (Scaffold) ^t0000082

Planned (Proposal) ^t0000084

Recommended (Review) ^t0000086

Optional (60-min Alt) ^t0000088

External Dataset ^t0000090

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
      "width": 850.1,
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
      "text": "C4 Level 2 \u2014 Container Diagram\nApplications, Processing Runtimes, AWS Data Stores & Trust Boundaries",
      "originalText": "C4 Level 2 \u2014 Container Diagram\nApplications, Processing Runtimes, AWS Data Stores & Trust Boundaries",
      "rawText": "C4 Level 2 \u2014 Container Diagram\nApplications, Processing Runtimes, AWS Data Stores & Trust Boundaries",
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
      "x": 660,
      "y": 80,
      "width": 260,
      "height": 80,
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
          "id": "a0000040",
          "type": "arrow"
        },
        {
          "id": "a0000042",
          "type": "arrow"
        },
        {
          "id": "a0000044",
          "type": "arrow"
        },
        {
          "id": "a0000046",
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
      "x": 670,
      "y": 90,
      "width": 240,
      "height": 33.8,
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
      "text": "Project Operator / Developer\n[Person]",
      "originalText": "Project Operator / Developer\n[Person]",
      "rawText": "Project Operator / Developer\n[Person]",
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
      "x": 40,
      "y": 200,
      "width": 330,
      "height": 285,
      "angle": 0,
      "strokeColor": "#718096",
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
      "x": 54,
      "y": 208,
      "width": 282.2,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#2D3748",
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
      "text": "Kaggle Training Env [Zero AWS Creds]",
      "originalText": "Kaggle Training Env [Zero AWS Creds]",
      "rawText": "Kaggle Training Env [Zero AWS Creds]",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000006",
      "type": "rectangle",
      "x": 60,
      "y": 240,
      "width": 290,
      "height": 125,
      "angle": 0,
      "strokeColor": "#00B5D8",
      "backgroundColor": "#2B6CB0",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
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
      "boundElements": [
        {
          "id": "t0000007",
          "type": "text"
        },
        {
          "id": "a0000038",
          "type": "arrow"
        },
        {
          "id": "a0000040",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000007",
      "type": "text",
      "x": 70,
      "y": 250,
      "width": 270,
      "height": 84.5,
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
      "text": "Model Training Notebook\n[PLANNED / RECOMMENDED]\nKaggle GPU (Colab Optional)\nDihedral pHash + ResNet18\n-> model.tar.gz + metadata.json",
      "originalText": "Model Training Notebook\n[PLANNED / RECOMMENDED]\nKaggle GPU (Colab Optional)\nDihedral pHash + ResNet18\n-> model.tar.gz + metadata.json",
      "rawText": "Model Training Notebook\n[PLANNED / RECOMMENDED]\nKaggle GPU (Colab Optional)\nDihedral pHash + ResNet18\n-> model.tar.gz + metadata.json",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000006",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000008",
      "type": "rectangle",
      "x": 60,
      "y": 385,
      "width": 290,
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
      "index": "a0008",
      "roundness": null,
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
          "id": "a0000038",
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
      "x": 70,
      "y": 395,
      "width": 270,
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
      "text": "Casting Product Dataset\n[EXTERNAL \u2022 CC BY-NC-ND 4.0]\n6,633 train / 715 test (300x300)",
      "originalText": "Casting Product Dataset\n[EXTERNAL \u2022 CC BY-NC-ND 4.0]\n6,633 train / 715 test (300x300)",
      "rawText": "Casting Product Dataset\n[EXTERNAL \u2022 CC BY-NC-ND 4.0]\n6,633 train / 715 test (300x300)",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000008",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000010",
      "type": "rectangle",
      "x": 400,
      "y": 200,
      "width": 1340,
      "height": 245,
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
      "index": "a0010",
      "roundness": {
        "type": 3
      },
      "seed": 1010,
      "version": 1,
      "versionNonce": 2010,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000011",
      "type": "text",
      "x": 414,
      "y": 208,
      "width": 423.4,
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
      "text": "Workstation [Linux, Python 3.12 uv .venv, AWS CLI/SSO]",
      "originalText": "Workstation [Linux, Python 3.12 uv .venv, AWS CLI/SSO]",
      "rawText": "Workstation [Linux, Python 3.12 uv .venv, AWS CLI/SSO]",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000012",
      "type": "rectangle",
      "x": 420,
      "y": 255,
      "width": 285,
      "height": 155,
      "angle": 0,
      "strokeColor": "#1C4532",
      "backgroundColor": "#2F855A",
      "fillStyle": "solid",
      "strokeWidth": 3,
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
          "id": "a0000042",
          "type": "arrow"
        },
        {
          "id": "a0000048",
          "type": "arrow"
        },
        {
          "id": "a0000050",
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
      "x": 430,
      "y": 265,
      "width": 265,
      "height": 67.6,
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
      "text": "Ops & Governance CLI\n[IMPLEMENTED scaffold + tools]\n[PLANNED P0 / teardown]\nuv .venv, S3 uploads, p0_bootstrap",
      "originalText": "Ops & Governance CLI\n[IMPLEMENTED scaffold + tools]\n[PLANNED P0 / teardown]\nuv .venv, S3 uploads, p0_bootstrap",
      "rawText": "Ops & Governance CLI\n[IMPLEMENTED scaffold + tools]\n[PLANNED P0 / teardown]\nuv .venv, S3 uploads, p0_bootstrap",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000012",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000014",
      "type": "rectangle",
      "x": 745,
      "y": 255,
      "width": 285,
      "height": 155,
      "angle": 0,
      "strokeColor": "#00B5D8",
      "backgroundColor": "#2B6CB0",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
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
      "boundElements": [
        {
          "id": "t0000015",
          "type": "text"
        },
        {
          "id": "a0000044",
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
          "id": "a0000058",
          "type": "arrow"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000015",
      "type": "text",
      "x": 755,
      "y": 265,
      "width": 265,
      "height": 84.5,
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
      "text": "Simulator & Kinesis Producer\n[PLANNED / RECOMMENDED]\n1,000 parts/run (S1/S8), M1/CAM1,\n10 Hz sensors, faults, manifest,\nPutRecords (~750 rec/s)",
      "originalText": "Simulator & Kinesis Producer\n[PLANNED / RECOMMENDED]\n1,000 parts/run (S1/S8), M1/CAM1,\n10 Hz sensors, faults, manifest,\nPutRecords (~750 rec/s)",
      "rawText": "Simulator & Kinesis Producer\n[PLANNED / RECOMMENDED]\n1,000 parts/run (S1/S8), M1/CAM1,\n10 Hz sensors, faults, manifest,\nPutRecords (~750 rec/s)",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000014",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000016",
      "type": "rectangle",
      "x": 1070,
      "y": 255,
      "width": 310,
      "height": 155,
      "angle": 0,
      "strokeColor": "#00B5D8",
      "backgroundColor": "#2B6CB0",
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
          "id": "a0000060",
          "type": "arrow"
        },
        {
          "id": "a0000062",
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
      "x": 1080,
      "y": 265,
      "width": 290,
      "height": 67.6,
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
      "text": "Python Consumer & Pandas\n[RECOMMENDED Baseline]\nDedupe, M1 window join, quarantine,\nSnappy Parquet writer (no imputation)",
      "originalText": "Python Consumer & Pandas\n[RECOMMENDED Baseline]\nDedupe, M1 window join, quarantine,\nSnappy Parquet writer (no imputation)",
      "rawText": "Python Consumer & Pandas\n[RECOMMENDED Baseline]\nDedupe, M1 window join, quarantine,\nSnappy Parquet writer (no imputation)",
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
      "x": 1420,
      "y": 255,
      "width": 300,
      "height": 155,
      "angle": 0,
      "strokeColor": "#00B5D8",
      "backgroundColor": "#2B6CB0",
      "fillStyle": "solid",
      "strokeWidth": 3,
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
          "id": "a0000046",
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
      "id": "t0000019",
      "type": "text",
      "x": 1430,
      "y": 265,
      "width": 280,
      "height": 67.6,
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
      "text": "Local Investigation & AI Agent\n[PLANNED / RECOMMENDED]\nBedrock Converse loop, Pydantic,\nas_of guards, LogReg+CUSUM, Verifier",
      "originalText": "Local Investigation & AI Agent\n[PLANNED / RECOMMENDED]\nBedrock Converse loop, Pydantic,\nas_of guards, LogReg+CUSUM, Verifier",
      "rawText": "Local Investigation & AI Agent\n[PLANNED / RECOMMENDED]\nBedrock Converse loop, Pydantic,\nas_of guards, LogReg+CUSUM, Verifier",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000018",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000020",
      "type": "rectangle",
      "x": 40,
      "y": 535,
      "width": 1700,
      "height": 375,
      "angle": 0,
      "strokeColor": "#DD6B20",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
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
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000021",
      "type": "text",
      "x": 54,
      "y": 543,
      "width": 564.5,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#9C4221",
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
      "text": "AWS Account \u2014 us-east-1 [IAM Least-Privilege & Private Storage Boundary]",
      "originalText": "AWS Account \u2014 us-east-1 [IAM Least-Privilege & Private Storage Boundary]",
      "rawText": "AWS Account \u2014 us-east-1 [IAM Least-Privilege & Private Storage Boundary]",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000022",
      "type": "rectangle",
      "x": 60,
      "y": 585,
      "width": 295,
      "height": 120,
      "angle": 0,
      "strokeColor": "#00B5D8",
      "backgroundColor": "#2B6CB0",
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
          "id": "a0000050",
          "type": "arrow"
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
      "id": "t0000023",
      "type": "text",
      "x": 70,
      "y": 595,
      "width": 275,
      "height": 67.6,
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
      "text": "SageMaker Batch Transform\n[RECOMMENDED \u2022 Ephemeral]\nml.m5.large scores 715 images once\nAuto-terminates ($0 idle)",
      "originalText": "SageMaker Batch Transform\n[RECOMMENDED \u2022 Ephemeral]\nml.m5.large scores 715 images once\nAuto-terminates ($0 idle)",
      "rawText": "SageMaker Batch Transform\n[RECOMMENDED \u2022 Ephemeral]\nml.m5.large scores 715 images once\nAuto-terminates ($0 idle)",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000022",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000024",
      "type": "rectangle",
      "x": 410,
      "y": 585,
      "width": 305,
      "height": 125,
      "angle": 0,
      "strokeColor": "#1A365D",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0024",
      "roundness": null,
      "seed": 1024,
      "version": 1,
      "versionNonce": 2024,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000025",
          "type": "text"
        },
        {
          "id": "a0000048",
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
          "id": "a0000062",
          "type": "arrow"
        },
        {
          "id": "a0000066",
          "type": "arrow"
        },
        {
          "id": "a0000070",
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
      "id": "t0000025",
      "type": "text",
      "x": 420,
      "y": 595,
      "width": 285,
      "height": 67.6,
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
      "text": "Amazon S3 Bucket\n[PLANNED \u2022 Private SSE-S3]\nraw/, images/, models/, lake/,\nquarantine/, docs/, athena-results/",
      "originalText": "Amazon S3 Bucket\n[PLANNED \u2022 Private SSE-S3]\nraw/, images/, models/, lake/,\nquarantine/, docs/, athena-results/",
      "rawText": "Amazon S3 Bucket\n[PLANNED \u2022 Private SSE-S3]\nraw/, images/, models/, lake/,\nquarantine/, docs/, athena-results/",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000024",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000026",
      "type": "rectangle",
      "x": 755,
      "y": 585,
      "width": 270,
      "height": 120,
      "angle": 0,
      "strokeColor": "#1A365D",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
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
          "id": "a0000056",
          "type": "arrow"
        },
        {
          "id": "a0000060",
          "type": "arrow"
        },
        {
          "id": "a0000064",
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
      "x": 765,
      "y": 595,
      "width": 250,
      "height": 67.6,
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
      "text": "Kinesis Data Streams\n[PLANNED \u2022 1 Shard]\npartition key: station_id\n~750 rec/s (<1,000 cap)",
      "originalText": "Kinesis Data Streams\n[PLANNED \u2022 1 Shard]\npartition key: station_id\n~750 rec/s (<1,000 cap)",
      "rawText": "Kinesis Data Streams\n[PLANNED \u2022 1 Shard]\npartition key: station_id\n~750 rec/s (<1,000 cap)",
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
      "x": 755,
      "y": 750,
      "width": 270,
      "height": 120,
      "angle": 0,
      "strokeColor": "#D69E2E",
      "backgroundColor": "#FEFCBF",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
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
      "id": "t0000029",
      "type": "text",
      "x": 765,
      "y": 760,
      "width": 250,
      "height": 67.6,
      "angle": 0,
      "strokeColor": "#744210",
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
      "text": "Managed Apache Flink\n[OPTIONAL \u2022 60-min Spike]\nPyFlink 3.11 + JVM JARs (2 KPUs)\nMutually exclusive w/ Consumer",
      "originalText": "Managed Apache Flink\n[OPTIONAL \u2022 60-min Spike]\nPyFlink 3.11 + JVM JARs (2 KPUs)\nMutually exclusive w/ Consumer",
      "rawText": "Managed Apache Flink\n[OPTIONAL \u2022 60-min Spike]\nPyFlink 3.11 + JVM JARs (2 KPUs)\nMutually exclusive w/ Consumer",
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
      "x": 1070,
      "y": 585,
      "width": 290,
      "height": 120,
      "angle": 0,
      "strokeColor": "#00B5D8",
      "backgroundColor": "#2B6CB0",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0030",
      "roundness": null,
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
          "id": "a0000058",
          "type": "arrow"
        },
        {
          "id": "a0000074",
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
      "x": 1080,
      "y": 595,
      "width": 270,
      "height": 67.6,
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
      "text": "Amazon DynamoDB\n[PLANNED / RECOMMENDED]\nTimestamped snapshots (SK<=as_of)\nPROPOSED-only evidence requests",
      "originalText": "Amazon DynamoDB\n[PLANNED / RECOMMENDED]\nTimestamped snapshots (SK<=as_of)\nPROPOSED-only evidence requests",
      "rawText": "Amazon DynamoDB\n[PLANNED / RECOMMENDED]\nTimestamped snapshots (SK<=as_of)\nPROPOSED-only evidence requests",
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
      "x": 1070,
      "y": 750,
      "width": 290,
      "height": 120,
      "angle": 0,
      "strokeColor": "#00B5D8",
      "backgroundColor": "#2B6CB0",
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
          "id": "a0000068",
          "type": "arrow"
        },
        {
          "id": "a0000070",
          "type": "arrow"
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
      "id": "t0000033",
      "type": "text",
      "x": 1080,
      "y": 760,
      "width": 270,
      "height": 67.6,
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
      "text": "Amazon Athena Workgroup\n[PLANNED / RECOMMENDED]\nEnforceWorkGroupConfiguration=true\n1 GB scan cutoff, as_of SQL",
      "originalText": "Amazon Athena Workgroup\n[PLANNED / RECOMMENDED]\nEnforceWorkGroupConfiguration=true\n1 GB scan cutoff, as_of SQL",
      "rawText": "Amazon Athena Workgroup\n[PLANNED / RECOMMENDED]\nEnforceWorkGroupConfiguration=true\n1 GB scan cutoff, as_of SQL",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000032",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000034",
      "type": "rectangle",
      "x": 1420,
      "y": 750,
      "width": 300,
      "height": 120,
      "angle": 0,
      "strokeColor": "#00B5D8",
      "backgroundColor": "#2B6CB0",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0034",
      "roundness": null,
      "seed": 1034,
      "version": 1,
      "versionNonce": 2034,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000035",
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
      "id": "t0000035",
      "type": "text",
      "x": 1430,
      "y": 760,
      "width": 280,
      "height": 67.6,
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
      "text": "AWS Glue Data Catalog\n[PLANNED / RECOMMENDED]\nAthena DDL + Partition Projection\n(run_id, no Crawlers)",
      "originalText": "AWS Glue Data Catalog\n[PLANNED / RECOMMENDED]\nAthena DDL + Partition Projection\n(run_id, no Crawlers)",
      "rawText": "AWS Glue Data Catalog\n[PLANNED / RECOMMENDED]\nAthena DDL + Partition Projection\n(run_id, no Crawlers)",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000034",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000036",
      "type": "rectangle",
      "x": 1420,
      "y": 585,
      "width": 300,
      "height": 120,
      "angle": 0,
      "strokeColor": "#00B5D8",
      "backgroundColor": "#2B6CB0",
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
      "x": 1430,
      "y": 595,
      "width": 280,
      "height": 67.6,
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
      "text": "Amazon Bedrock Runtime\n[RECOMMENDED]\nConverse API (us.anthropic.claude-*)\nAgentCore excluded from baseline",
      "originalText": "Amazon Bedrock Runtime\n[RECOMMENDED]\nConverse API (us.anthropic.claude-*)\nAgentCore excluded from baseline",
      "rawText": "Amazon Bedrock Runtime\n[RECOMMENDED]\nConverse API (us.anthropic.claude-*)\nAgentCore excluded from baseline",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000036",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000038",
      "type": "arrow",
      "x": 205.0,
      "y": 365.0,
      "width": 1.0,
      "height": 20.0,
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
      "index": "a0038",
      "roundness": {
        "type": 2
      },
      "seed": 1038,
      "version": 1,
      "versionNonce": 2038,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000039",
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
          20.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000006",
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
      "id": "t0000039",
      "type": "text",
      "x": 135.0,
      "y": 363.0,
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
      "text": "Reads images",
      "originalText": "Reads images",
      "rawText": "Reads images",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000038",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000040",
      "type": "arrow",
      "x": 660.0,
      "y": 122.2,
      "width": 455.0,
      "height": 117.8,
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
      "index": "a0040",
      "roundness": {
        "type": 2
      },
      "seed": 1040,
      "version": 1,
      "versionNonce": 2040,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000041",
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
          -455.0,
          7.8
        ],
        [
          -455.0,
          117.8
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000002",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000006",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000041",
      "type": "text",
      "x": 362.5,
      "y": 114.1,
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
      "text": "Trains & downloads",
      "originalText": "Trains & downloads",
      "rawText": "Trains & downloads",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000040",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000042",
      "type": "arrow",
      "x": 747.2,
      "y": 160.0,
      "width": 101.7,
      "height": 95.0,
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
      "index": "a0042",
      "roundness": {
        "type": 2
      },
      "seed": 1042,
      "version": 1,
      "versionNonce": 2042,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000043",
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
          -101.7,
          95.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000002",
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
      "id": "t0000043",
      "type": "text",
      "x": 626.3,
      "y": 195.5,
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
      "text": "P0 & staging",
      "originalText": "P0 & staging",
      "rawText": "P0 & staging",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000042",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000044",
      "type": "arrow",
      "x": 808.4,
      "y": 160.0,
      "width": 43.6,
      "height": 95.0,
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
      "index": "a0044",
      "roundness": {
        "type": 2
      },
      "seed": 1044,
      "version": 1,
      "versionNonce": 2044,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000045",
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
          43.6,
          95.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000002",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000014",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000045",
      "type": "text",
      "x": 760.1,
      "y": 195.5,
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
      "text": "Runs S1/S8",
      "originalText": "Runs S1/S8",
      "rawText": "Runs S1/S8",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000044",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000046",
      "type": "arrow",
      "x": 920.0,
      "y": 121.7,
      "width": 650.0,
      "height": 133.3,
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
      "index": "a0046",
      "roundness": {
        "type": 2
      },
      "seed": 1046,
      "version": 1,
      "versionNonce": 2046,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000047",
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
          650.0,
          8.3
        ],
        [
          650.0,
          133.3
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000002",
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
      "id": "t0000047",
      "type": "text",
      "x": 1175.0,
      "y": 113.8,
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
      "text": "as_of query",
      "originalText": "as_of query",
      "rawText": "as_of query",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000046",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000048",
      "type": "arrow",
      "x": 562.5,
      "y": 410.0,
      "width": 1.0,
      "height": 175.0,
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
      "index": "a0048",
      "roundness": {
        "type": 2
      },
      "seed": 1048,
      "version": 1,
      "versionNonce": 2048,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000049",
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
          175.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000012",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000024",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000049",
      "type": "text",
      "x": 492.5,
      "y": 485.5,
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
      "text": "Uploads artifacts",
      "originalText": "Uploads artifacts",
      "rawText": "Uploads artifacts",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000048",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000050",
      "type": "arrow",
      "x": 478.3,
      "y": 410.0,
      "width": 273.3,
      "height": 175.0,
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
          -92.3,
          85.0
        ],
        [
          -273.3,
          98.0
        ],
        [
          -271.9,
          175.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000012",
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
      "id": "t0000051",
      "type": "text",
      "x": 225.5,
      "y": 489.5,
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
      "text": "Triggers 1x job",
      "originalText": "Triggers 1x job",
      "rawText": "Triggers 1x job",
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
      "x": 355.0,
      "y": 646.0,
      "width": 55.0,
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
          55.0,
          0.4
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000022",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000024",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000053",
      "type": "text",
      "x": 312.5,
      "y": 634.2,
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
      "text": "715 scores",
      "originalText": "715 scores",
      "rawText": "715 scores",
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
      "x": 627.0,
      "y": 585.0,
      "width": 180.6,
      "height": 175.0,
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
          180.6,
          -175.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000024",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000014",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000055",
      "type": "text",
      "x": 647.3,
      "y": 485.5,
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
      "text": "Cached scores",
      "originalText": "Cached scores",
      "rawText": "Cached scores",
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
      "x": 888.1,
      "y": 410.0,
      "width": 1.4,
      "height": 175.0,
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
          1.4,
          175.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000014",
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
      "id": "t0000057",
      "type": "text",
      "x": 818.8,
      "y": 485.5,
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
      "text": "PutRecords ~750/s",
      "originalText": "PutRecords ~750/s",
      "rawText": "PutRecords ~750/s",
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
      "x": 925.6,
      "y": 410.0,
      "width": 276.7,
      "height": 175.0,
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
          34.4,
          70.0
        ],
        [
          254.4,
          70.0
        ],
        [
          276.7,
          175.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000014",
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
      "id": "t0000059",
      "type": "text",
      "x": 1000.0,
      "y": 468.0,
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
      "text": "SK snapshots",
      "originalText": "SK snapshots",
      "rawText": "SK snapshots",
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
      "x": 954.3,
      "y": 585.0,
      "width": 187.6,
      "height": 175.0,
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
          187.6,
          -175.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000026",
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
      "id": "t0000061",
      "type": "text",
      "x": 978.1,
      "y": 485.5,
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
      "text": "GetRecords",
      "originalText": "GetRecords",
      "rawText": "GetRecords",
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
      "x": 1174.1,
      "y": 410.0,
      "width": 592.3,
      "height": 175.0,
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
          -34.1,
          52.0
        ],
        [
          -554.1,
          52.0
        ],
        [
          -592.3,
          175.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000016",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000024",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000063",
      "type": "text",
      "x": 810.0,
      "y": 450.0,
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
      "text": "Parquet lake/quarantine",
      "originalText": "Parquet lake/quarantine",
      "rawText": "Parquet lake/quarantine",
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
      "x": 890.0,
      "y": 705.0,
      "width": 1.0,
      "height": 45.0,
      "angle": 0,
      "strokeColor": "#B7791F",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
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
          0.0,
          45.0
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
      "id": "t0000065",
      "type": "text",
      "x": 820.0,
      "y": 715.5,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#975A16",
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
      "text": "OPTIONAL ALT",
      "originalText": "OPTIONAL ALT",
      "rawText": "OPTIONAL ALT",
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
      "x": 755.0,
      "y": 810.0,
      "width": 170.4,
      "height": 100.0,
      "angle": 0,
      "strokeColor": "#B7791F",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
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
          -135.0,
          0.0
        ],
        [
          -170.4,
          -100.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000028",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000024",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000067",
      "type": "text",
      "x": 617.5,
      "y": 798.0,
      "width": 140,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#975A16",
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
      "text": "OPTIONAL Parquet",
      "originalText": "OPTIONAL Parquet",
      "rawText": "OPTIONAL Parquet",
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
      "x": 1360.0,
      "y": 810.0,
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
          60.0,
          0.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000032",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000034",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000069",
      "type": "text",
      "x": 1320.0,
      "y": 798.0,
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
      "text": "Schemas",
      "originalText": "Schemas",
      "rawText": "Schemas",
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
      "x": 1079.0,
      "y": 870.0,
      "width": 519.0,
      "height": 175.0,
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
          -34.0,
          15.0
        ],
        [
          -519.0,
          15.0
        ],
        [
          -517.2,
          -160.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000032",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000024",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000071",
      "type": "text",
      "x": 732.5,
      "y": 873.0,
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
      "text": "Scans Parquet",
      "originalText": "Scans Parquet",
      "rawText": "Scans Parquet",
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
      "x": 1493.6,
      "y": 410.0,
      "width": 133.6,
      "height": 371.0,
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
          -103.6,
          105.0
        ],
        [
          -103.6,
          365.0
        ],
        [
          -133.6,
          371.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000018",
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
      "id": "t0000073",
      "type": "text",
      "x": 1320.0,
      "y": 633.0,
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
      "text": "Parameterized SQL",
      "originalText": "Parameterized SQL",
      "rawText": "Parameterized SQL",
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
      "x": 1482.0,
      "y": 410.0,
      "width": 198.8,
      "height": 175.0,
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
          -198.8,
          175.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000018",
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
      "id": "t0000075",
      "type": "text",
      "x": 1312.6,
      "y": 485.5,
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
      "text": "SK<=as_of / PROPOSED",
      "originalText": "SK<=as_of / PROPOSED",
      "rawText": "SK<=as_of / PROPOSED",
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
      "x": 1523.7,
      "y": 410.0,
      "width": 924.2,
      "height": 175.0,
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
          -53.7,
          90.0
        ],
        [
          -873.7,
          90.0
        ],
        [
          -924.2,
          175.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000018",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "n0000024",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000077",
      "type": "text",
      "x": 990.0,
      "y": 488.0,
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
      "text": "docs/ manual",
      "originalText": "docs/ manual",
      "rawText": "docs/ manual",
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
      "x": 1570.0,
      "y": 410.0,
      "width": 1.0,
      "height": 175.0,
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
          0.0,
          175.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000018",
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
      "id": "t0000079",
      "type": "text",
      "x": 1500.0,
      "y": 485.5,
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
      "text": "Converse API",
      "originalText": "Converse API",
      "rawText": "Converse API",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000078",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "t0000080",
      "type": "text",
      "x": 40,
      "y": 935,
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
      "index": "a0080",
      "roundness": null,
      "seed": 1080,
      "version": 1,
      "versionNonce": 2080,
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
      "id": "n0000081",
      "type": "rectangle",
      "x": 40,
      "y": 959,
      "width": 175,
      "height": 38,
      "angle": 0,
      "strokeColor": "#1C4532",
      "backgroundColor": "#2F855A",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0081",
      "roundness": {
        "type": 3
      },
      "seed": 1081,
      "version": 1,
      "versionNonce": 2081,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000082",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000082",
      "type": "text",
      "x": 50,
      "y": 969,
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
      "index": "a0082",
      "roundness": null,
      "seed": 1082,
      "version": 1,
      "versionNonce": 2082,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Implemented (Scaffold)",
      "originalText": "Implemented (Scaffold)",
      "rawText": "Implemented (Scaffold)",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000081",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000083",
      "type": "rectangle",
      "x": 231,
      "y": 959,
      "width": 175,
      "height": 38,
      "angle": 0,
      "strokeColor": "#1A365D",
      "backgroundColor": "#438DD5",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0083",
      "roundness": {
        "type": 3
      },
      "seed": 1083,
      "version": 1,
      "versionNonce": 2083,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000084",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000084",
      "type": "text",
      "x": 241,
      "y": 969,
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
      "index": "a0084",
      "roundness": null,
      "seed": 1084,
      "version": 1,
      "versionNonce": 2084,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Planned (Proposal)",
      "originalText": "Planned (Proposal)",
      "rawText": "Planned (Proposal)",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000083",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000085",
      "type": "rectangle",
      "x": 422,
      "y": 959,
      "width": 175,
      "height": 38,
      "angle": 0,
      "strokeColor": "#00B5D8",
      "backgroundColor": "#2B6CB0",
      "fillStyle": "solid",
      "strokeWidth": 3,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0085",
      "roundness": {
        "type": 3
      },
      "seed": 1085,
      "version": 1,
      "versionNonce": 2085,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000086",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000086",
      "type": "text",
      "x": 432,
      "y": 969,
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
      "index": "a0086",
      "roundness": null,
      "seed": 1086,
      "version": 1,
      "versionNonce": 2086,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Recommended (Review)",
      "originalText": "Recommended (Review)",
      "rawText": "Recommended (Review)",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000085",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000087",
      "type": "rectangle",
      "x": 613,
      "y": 959,
      "width": 175,
      "height": 38,
      "angle": 0,
      "strokeColor": "#D69E2E",
      "backgroundColor": "#FEFCBF",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0087",
      "roundness": {
        "type": 3
      },
      "seed": 1087,
      "version": 1,
      "versionNonce": 2087,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000088",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000088",
      "type": "text",
      "x": 623,
      "y": 969,
      "width": 155,
      "height": 20.0,
      "angle": 0,
      "strokeColor": "#744210",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "solid",
      "roughness": 0,
      "opacity": 100,
      "groupIds": [],
      "frameId": null,
      "index": "a0088",
      "roundness": null,
      "seed": 1088,
      "version": 1,
      "versionNonce": 2088,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "Optional (60-min Alt)",
      "originalText": "Optional (60-min Alt)",
      "rawText": "Optional (60-min Alt)",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000087",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000089",
      "type": "rectangle",
      "x": 804,
      "y": 959,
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
      "index": "a0089",
      "roundness": {
        "type": 3
      },
      "seed": 1089,
      "version": 1,
      "versionNonce": 2089,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000090",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000090",
      "type": "text",
      "x": 814,
      "y": 969,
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
      "index": "a0090",
      "roundness": null,
      "seed": 1090,
      "version": 1,
      "versionNonce": 2090,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false,
      "text": "External Dataset",
      "originalText": "External Dataset",
      "rawText": "External Dataset",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000089",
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
