---
excalidraw-plugin: parsed
tags:
  - excalidraw
  - c4-architecture
---
==⚠ Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==

# Excalidraw Data

## Text Elements
C4 Deployment — Developer Laptop, Kaggle GPU & AWS (us-east-1) Physical/Cloud Hosts, Ephemeral Jobs vs. Persistent Resources (Zero Invented VPC/Lambda/EC2) ^t0000001

Kaggle Environment [Zero AWS Creds; Colab Optional] ^t0000003

Kaggle GPU Notebook Session [EPHEMERAL SESSION] PyTorch + ResNet18 + Dihedral pHash ^t0000005

Casting Dataset [PERSISTENT EXT] 300x300 (6,633 / 715) ^t0000007

Exported Artifacts [EPHEMERAL] model.tar.gz, metrics ^t0000009

Local Workstation — Linux (x86_64) [Python 3.12 uv .venv + AWS CLI/SSO] ^t0000011

Local Staging & Manifests [Local Filesystem] model.tar.gz + Clean Oracle ^t0000013

Ops & Governance CLI [IMPLEMENTED scaffold] [PLANNED] p0_* & teardown [TOOL] doc2md ^t0000015

Local Simulator & Producer [PLANNED / REC] On-demand S1/S8 + PutRecords ^t0000017

Python Consumer & Pandas [RECOMMENDED] On-demand join + Parquet ^t0000019

Local Bedrock Agent & Scorer [PLANNED / REC] Converse + LogReg/CUSUM ^t0000021

AWS Account — us-east-1 [IAM Least-Privilege, Default VPC (No NAT GW), $40 Budget Alarm (8-24h Lag)] ^t0000023

Ephemeral Jobs & Teardown-Gated Streaming Resources ^t0000025

SageMaker Batch Transform [EPHEMERAL JOB] ml.m5.large • Auto-terminates ($0 idle) ^t0000027

Amazon Kinesis Data Streams [TEARDOWN-GATED] 1 Shard ($0.015/hr) • Delete on stop ^t0000029

Managed Apache Flink [OPTIONAL EPHEMERAL] 60-min spike ($0.22/hr) • Delete on stop ^t0000031

Persistent, Metadata & Serverless Pay-Per-Use Resources ^t0000033

Amazon S3 Bucket [PERSISTENT • Private SSE-S3] 7 prefixes, 7-day scratch lifecycle ^t0000035

Amazon Athena Workgroup [SERVERLESS ON-DEMAND] Enforced 1 GB scan cutoff ^t0000037

AWS Glue Data Catalog [PERSISTENT METADATA] Athena DDL + Partition Proj. ^t0000039

Amazon DynamoDB Table [PERSISTENT SERVERLESS] On-Demand • SK & PROPOSED ^t0000041

Amazon Bedrock Runtime [MANAGED SERVERLESS API] Converse (us.anthropic.claude-*) ^t0000043

Reads ^t0000045

Exports ^t0000047

Manual download ^t0000049

Staged ^t0000051

Starts 1x job ^t0000053

Uploads ^t0000055

Teardown check ^t0000057

715 scores ^t0000059

Cached scores ^t0000061

Oracle manifest ^t0000063

PutRecords ^t0000065

SK snapshots ^t0000067

GetRecords ^t0000069

Parquet ^t0000071

OPTIONAL ^t0000073

OPTIONAL ^t0000075

Schemas ^t0000077

Parquet ^t0000079

as_of SQL ^t0000081

PROPOSED ^t0000083

Converse ^t0000085

Legend ^t0000086

Implemented (Scaffold) ^t0000088

Planned / Teardown ^t0000090

Recommended ^t0000092

Optional Ephemeral ^t0000094

External Dataset ^t0000096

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
      "width": 1133.4,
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
      "text": "C4 Deployment \u2014 Developer Laptop, Kaggle GPU & AWS (us-east-1)\nPhysical/Cloud Hosts, Ephemeral Jobs vs. Persistent Resources (Zero Invented VPC/Lambda/EC2)",
      "originalText": "C4 Deployment \u2014 Developer Laptop, Kaggle GPU & AWS (us-east-1)\nPhysical/Cloud Hosts, Ephemeral Jobs vs. Persistent Resources (Zero Invented VPC/Lambda/EC2)",
      "rawText": "C4 Deployment \u2014 Developer Laptop, Kaggle GPU & AWS (us-east-1)\nPhysical/Cloud Hosts, Ephemeral Jobs vs. Persistent Resources (Zero Invented VPC/Lambda/EC2)",
      "fontSize": 22,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000002",
      "type": "rectangle",
      "x": 40,
      "y": 95,
      "width": 395,
      "height": 305,
      "angle": 0,
      "strokeColor": "#718096",
      "backgroundColor": "transparent",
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
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000003",
      "type": "text",
      "x": 54,
      "y": 103,
      "width": 399.8,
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
      "text": "Kaggle Environment [Zero AWS Creds; Colab Optional]",
      "originalText": "Kaggle Environment [Zero AWS Creds; Colab Optional]",
      "rawText": "Kaggle Environment [Zero AWS Creds; Colab Optional]",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000004",
      "type": "rectangle",
      "x": 60,
      "y": 140,
      "width": 355,
      "height": 90,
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
      "index": "a0004",
      "roundness": {
        "type": 3
      },
      "seed": 1004,
      "version": 1,
      "versionNonce": 2004,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000005",
          "type": "text"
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
      "id": "t0000005",
      "type": "text",
      "x": 70,
      "y": 150,
      "width": 335,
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
      "text": "Kaggle GPU Notebook Session\n[EPHEMERAL SESSION]\nPyTorch + ResNet18 + Dihedral pHash",
      "originalText": "Kaggle GPU Notebook Session\n[EPHEMERAL SESSION]\nPyTorch + ResNet18 + Dihedral pHash",
      "rawText": "Kaggle GPU Notebook Session\n[EPHEMERAL SESSION]\nPyTorch + ResNet18 + Dihedral pHash",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000004",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000006",
      "type": "rectangle",
      "x": 60,
      "y": 265,
      "width": 177,
      "height": 110,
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
      "index": "a0006",
      "roundness": null,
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
          "id": "a0000044",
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
      "y": 275,
      "width": 157,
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
      "text": "Casting Dataset\n[PERSISTENT EXT]\n300x300 (6,633 / 715)",
      "originalText": "Casting Dataset\n[PERSISTENT EXT]\n300x300 (6,633 / 715)",
      "rawText": "Casting Dataset\n[PERSISTENT EXT]\n300x300 (6,633 / 715)",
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
      "x": 245,
      "y": 265,
      "width": 177,
      "height": 110,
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
          "id": "a0000046",
          "type": "arrow"
        },
        {
          "id": "a0000048",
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
      "x": 255,
      "y": 275,
      "width": 157,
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
      "text": "Exported Artifacts\n[EPHEMERAL]\nmodel.tar.gz, metrics",
      "originalText": "Exported Artifacts\n[EPHEMERAL]\nmodel.tar.gz, metrics",
      "rawText": "Exported Artifacts\n[EPHEMERAL]\nmodel.tar.gz, metrics",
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
      "x": 465,
      "y": 95,
      "width": 1285,
      "height": 305,
      "angle": 0,
      "strokeColor": "#2B6CB0",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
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
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000011",
      "type": "text",
      "x": 479,
      "y": 103,
      "width": 556.6,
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
      "text": "Local Workstation \u2014 Linux (x86_64) [Python 3.12 uv .venv + AWS CLI/SSO]",
      "originalText": "Local Workstation \u2014 Linux (x86_64) [Python 3.12 uv .venv + AWS CLI/SSO]",
      "rawText": "Local Workstation \u2014 Linux (x86_64) [Python 3.12 uv .venv + AWS CLI/SSO]",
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
      "x": 485,
      "y": 165,
      "width": 225,
      "height": 130,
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
      "index": "a0012",
      "roundness": null,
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
          "id": "a0000048",
          "type": "arrow"
        },
        {
          "id": "a0000050",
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
      "id": "t0000013",
      "type": "text",
      "x": 495,
      "y": 175,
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
      "text": "Local Staging & Manifests\n[Local Filesystem]\nmodel.tar.gz + Clean Oracle",
      "originalText": "Local Staging & Manifests\n[Local Filesystem]\nmodel.tar.gz + Clean Oracle",
      "rawText": "Local Staging & Manifests\n[Local Filesystem]\nmodel.tar.gz + Clean Oracle",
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
      "x": 735,
      "y": 165,
      "width": 230,
      "height": 130,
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
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000015",
      "type": "text",
      "x": 745,
      "y": 175,
      "width": 210,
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
      "text": "Ops & Governance CLI\n[IMPLEMENTED scaffold]\n[PLANNED] p0_* & teardown\n[TOOL] doc2md",
      "originalText": "Ops & Governance CLI\n[IMPLEMENTED scaffold]\n[PLANNED] p0_* & teardown\n[TOOL] doc2md",
      "rawText": "Ops & Governance CLI\n[IMPLEMENTED scaffold]\n[PLANNED] p0_* & teardown\n[TOOL] doc2md",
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
      "x": 990,
      "y": 165,
      "width": 235,
      "height": 130,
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
      "id": "t0000017",
      "type": "text",
      "x": 1000,
      "y": 175,
      "width": 215,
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
      "text": "Local Simulator & Producer\n[PLANNED / REC]\nOn-demand S1/S8 + PutRecords",
      "originalText": "Local Simulator & Producer\n[PLANNED / REC]\nOn-demand S1/S8 + PutRecords",
      "rawText": "Local Simulator & Producer\n[PLANNED / REC]\nOn-demand S1/S8 + PutRecords",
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
      "x": 1250,
      "y": 165,
      "width": 225,
      "height": 130,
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
          "id": "a0000068",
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
      "id": "t0000019",
      "type": "text",
      "x": 1260,
      "y": 175,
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
      "text": "Python Consumer & Pandas\n[RECOMMENDED]\nOn-demand join + Parquet",
      "originalText": "Python Consumer & Pandas\n[RECOMMENDED]\nOn-demand join + Parquet",
      "rawText": "Python Consumer & Pandas\n[RECOMMENDED]\nOn-demand join + Parquet",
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
      "x": 1500,
      "y": 165,
      "width": 230,
      "height": 130,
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
          "id": "a0000080",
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
      "id": "t0000021",
      "type": "text",
      "x": 1510,
      "y": 175,
      "width": 210,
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
      "text": "Local Bedrock Agent & Scorer\n[PLANNED / REC]\nConverse + LogReg/CUSUM",
      "originalText": "Local Bedrock Agent & Scorer\n[PLANNED / REC]\nConverse + LogReg/CUSUM",
      "rawText": "Local Bedrock Agent & Scorer\n[PLANNED / REC]\nConverse + LogReg/CUSUM",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000020",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000022",
      "type": "rectangle",
      "x": 40,
      "y": 455,
      "width": 1755,
      "height": 410,
      "angle": 0,
      "strokeColor": "#DD6B20",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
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
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000023",
      "type": "text",
      "x": 54,
      "y": 463,
      "width": 784.0,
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
      "text": "AWS Account \u2014 us-east-1 [IAM Least-Privilege, Default VPC (No NAT GW), $40 Budget Alarm (8-24h Lag)]",
      "originalText": "AWS Account \u2014 us-east-1 [IAM Least-Privilege, Default VPC (No NAT GW), $40 Budget Alarm (8-24h Lag)]",
      "rawText": "AWS Account \u2014 us-east-1 [IAM Least-Privilege, Default VPC (No NAT GW), $40 Budget Alarm (8-24h Lag)]",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000024",
      "type": "rectangle",
      "x": 440,
      "y": 495,
      "width": 1170,
      "height": 135,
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
      "boundElements": [
        {
          "id": "a0000056",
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
      "x": 454,
      "y": 503,
      "width": 399.8,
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
      "text": "Ephemeral Jobs & Teardown-Gated Streaming Resources",
      "originalText": "Ephemeral Jobs & Teardown-Gated Streaming Resources",
      "rawText": "Ephemeral Jobs & Teardown-Gated Streaming Resources",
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
      "x": 470,
      "y": 535,
      "width": 340,
      "height": 80,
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
          "id": "a0000052",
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
      "id": "t0000027",
      "type": "text",
      "x": 480,
      "y": 545,
      "width": 320,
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
      "text": "SageMaker Batch Transform\n[EPHEMERAL JOB]\nml.m5.large \u2022 Auto-terminates ($0 idle)",
      "originalText": "SageMaker Batch Transform\n[EPHEMERAL JOB]\nml.m5.large \u2022 Auto-terminates ($0 idle)",
      "rawText": "SageMaker Batch Transform\n[EPHEMERAL JOB]\nml.m5.large \u2022 Auto-terminates ($0 idle)",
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
      "x": 880,
      "y": 535,
      "width": 330,
      "height": 80,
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
          "id": "a0000068",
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
      "id": "t0000029",
      "type": "text",
      "x": 890,
      "y": 545,
      "width": 310,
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
      "text": "Amazon Kinesis Data Streams\n[TEARDOWN-GATED]\n1 Shard ($0.015/hr) \u2022 Delete on stop",
      "originalText": "Amazon Kinesis Data Streams\n[TEARDOWN-GATED]\n1 Shard ($0.015/hr) \u2022 Delete on stop",
      "rawText": "Amazon Kinesis Data Streams\n[TEARDOWN-GATED]\n1 Shard ($0.015/hr) \u2022 Delete on stop",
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
      "x": 1255,
      "y": 535,
      "width": 335,
      "height": 80,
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
          "id": "a0000072",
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
      "x": 1265,
      "y": 545,
      "width": 315,
      "height": 50.7,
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
      "text": "Managed Apache Flink\n[OPTIONAL EPHEMERAL]\n60-min spike ($0.22/hr) \u2022 Delete on stop",
      "originalText": "Managed Apache Flink\n[OPTIONAL EPHEMERAL]\n60-min spike ($0.22/hr) \u2022 Delete on stop",
      "rawText": "Managed Apache Flink\n[OPTIONAL EPHEMERAL]\n60-min spike ($0.22/hr) \u2022 Delete on stop",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000030",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "b0000032",
      "type": "rectangle",
      "x": 440,
      "y": 665,
      "width": 1335,
      "height": 175,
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
      "index": "a0032",
      "roundness": {
        "type": 3
      },
      "seed": 1032,
      "version": 1,
      "versionNonce": 2032,
      "isDeleted": false,
      "boundElements": [],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000033",
      "type": "text",
      "x": 454,
      "y": 673,
      "width": 431.2,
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
      "text": "Persistent, Metadata & Serverless Pay-Per-Use Resources",
      "originalText": "Persistent, Metadata & Serverless Pay-Per-Use Resources",
      "rawText": "Persistent, Metadata & Serverless Pay-Per-Use Resources",
      "fontSize": 14,
      "fontFamily": 2,
      "textAlign": "left",
      "verticalAlign": "top",
      "containerId": null,
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000034",
      "type": "rectangle",
      "x": 460,
      "y": 710,
      "width": 279,
      "height": 105,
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
          "id": "a0000054",
          "type": "arrow"
        },
        {
          "id": "a0000058",
          "type": "arrow"
        },
        {
          "id": "a0000060",
          "type": "arrow"
        },
        {
          "id": "a0000070",
          "type": "arrow"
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
      "id": "t0000035",
      "type": "text",
      "x": 470,
      "y": 720,
      "width": 259,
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
      "text": "Amazon S3 Bucket\n[PERSISTENT \u2022 Private SSE-S3]\n7 prefixes, 7-day scratch lifecycle",
      "originalText": "Amazon S3 Bucket\n[PERSISTENT \u2022 Private SSE-S3]\n7 prefixes, 7-day scratch lifecycle",
      "rawText": "Amazon S3 Bucket\n[PERSISTENT \u2022 Private SSE-S3]\n7 prefixes, 7-day scratch lifecycle",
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
      "x": 745,
      "y": 710,
      "width": 240,
      "height": 105,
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
          "id": "a0000076",
          "type": "arrow"
        },
        {
          "id": "a0000078",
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
      "id": "t0000037",
      "type": "text",
      "x": 755,
      "y": 720,
      "width": 220,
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
      "text": "Amazon Athena Workgroup\n[SERVERLESS ON-DEMAND]\nEnforced 1 GB scan cutoff",
      "originalText": "Amazon Athena Workgroup\n[SERVERLESS ON-DEMAND]\nEnforced 1 GB scan cutoff",
      "rawText": "Amazon Athena Workgroup\n[SERVERLESS ON-DEMAND]\nEnforced 1 GB scan cutoff",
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
      "x": 1010,
      "y": 710,
      "width": 228,
      "height": 105,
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
      "index": "a0038",
      "roundness": null,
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
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000039",
      "type": "text",
      "x": 1020,
      "y": 720,
      "width": 208,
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
      "text": "AWS Glue Data Catalog\n[PERSISTENT METADATA]\nAthena DDL + Partition Proj.",
      "originalText": "AWS Glue Data Catalog\n[PERSISTENT METADATA]\nAthena DDL + Partition Proj.",
      "rawText": "AWS Glue Data Catalog\n[PERSISTENT METADATA]\nAthena DDL + Partition Proj.",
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
      "x": 1260,
      "y": 710,
      "width": 220,
      "height": 105,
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
      "index": "a0040",
      "roundness": null,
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
          "id": "a0000066",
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
      "x": 1270,
      "y": 720,
      "width": 200,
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
      "text": "Amazon DynamoDB Table\n[PERSISTENT SERVERLESS]\nOn-Demand \u2022 SK & PROPOSED",
      "originalText": "Amazon DynamoDB Table\n[PERSISTENT SERVERLESS]\nOn-Demand \u2022 SK & PROPOSED",
      "rawText": "Amazon DynamoDB Table\n[PERSISTENT SERVERLESS]\nOn-Demand \u2022 SK & PROPOSED",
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
      "x": 1500,
      "y": 710,
      "width": 257,
      "height": 105,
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
          "id": "a0000084",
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
      "x": 1510,
      "y": 720,
      "width": 237,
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
      "text": "Amazon Bedrock Runtime\n[MANAGED SERVERLESS API]\nConverse (us.anthropic.claude-*)",
      "originalText": "Amazon Bedrock Runtime\n[MANAGED SERVERLESS API]\nConverse (us.anthropic.claude-*)",
      "rawText": "Amazon Bedrock Runtime\n[MANAGED SERVERLESS API]\nConverse (us.anthropic.claude-*)",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000042",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000044",
      "type": "arrow",
      "x": 207.8,
      "y": 230.0,
      "width": 23.1,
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
          -23.1,
          35.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000004",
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
      "id": "t0000045",
      "type": "text",
      "x": 126.3,
      "y": 235.5,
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
      "text": "Reads",
      "originalText": "Reads",
      "rawText": "Reads",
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
      "x": 269.5,
      "y": 230.0,
      "width": 24.9,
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
          24.9,
          35.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000004",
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
      "id": "t0000047",
      "type": "text",
      "x": 211.9,
      "y": 235.5,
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
      "text": "Exports",
      "originalText": "Exports",
      "rawText": "Exports",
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
      "x": 422.0,
      "y": 320.0,
      "width": 63.0,
      "height": 90.0,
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
          23.0,
          0.0
        ],
        [
          23.0,
          -90.0
        ],
        [
          63.0,
          -90.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000008",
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
      "id": "t0000049",
      "type": "text",
      "x": 375.0,
      "y": 263.0,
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
      "text": "Manual download",
      "originalText": "Manual download",
      "rawText": "Manual download",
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
      "x": 710.0,
      "y": 230.0,
      "width": 25.0,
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
          25.0,
          0.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000012",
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
      "id": "t0000051",
      "type": "text",
      "x": 652.5,
      "y": 218.0,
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
      "text": "Staged",
      "originalText": "Staged",
      "rawText": "Staged",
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
      "x": 825.0,
      "y": 295.0,
      "width": 185.0,
      "height": 240.0,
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
          -50.0,
          130.0
        ],
        [
          -185.0,
          130.0
        ],
        [
          -185.0,
          240.0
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
      "id": "t0000053",
      "type": "text",
      "x": 730.0,
      "y": 348.0,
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
      "text": "Starts 1x job",
      "originalText": "Starts 1x job",
      "rawText": "Starts 1x job",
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
      "x": 794.6,
      "y": 295.0,
      "width": 379.6,
      "height": 465.6,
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
          -59.6,
          70.0
        ],
        [
          -379.6,
          70.0
        ],
        [
          -379.6,
          465.0
        ],
        [
          -334.6,
          465.6
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000014",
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
      "id": "t0000055",
      "type": "text",
      "x": 345.0,
      "y": 550.5,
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
      "text": "Uploads",
      "originalText": "Uploads",
      "rawText": "Uploads",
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
      "x": 848.3,
      "y": 295.0,
      "width": 91.6,
      "height": 200.0,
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
          -3.3,
          130.0
        ],
        [
          88.3,
          200.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000014",
        "focus": 0,
        "gap": 4
      },
      "endBinding": {
        "elementId": "b0000024",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000057",
      "type": "text",
      "x": 776.7,
      "y": 348.0,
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
      "text": "Teardown check",
      "originalText": "Teardown check",
      "rawText": "Teardown check",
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
      "x": 631.4,
      "y": 615.0,
      "width": 20.5,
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
          -20.5,
          95.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000026",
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
      "id": "t0000059",
      "type": "text",
      "x": 551.1,
      "y": 650.5,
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
      "text": "715 scores",
      "originalText": "715 scores",
      "rawText": "715 scores",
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
      "x": 618.4,
      "y": 710.0,
      "width": 471.6,
      "height": 415.0,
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
          21.6,
          -60.0
        ],
        [
          216.6,
          -60.0
        ],
        [
          216.6,
          -285.0
        ],
        [
          436.6,
          -285.0
        ],
        [
          471.6,
          -415.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000034",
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
      "x": 765.0,
      "y": 525.5,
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
      "text": "Cached scores",
      "originalText": "Cached scores",
      "rawText": "Cached scores",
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
      "x": 1100.1,
      "y": 295.0,
      "width": 505.1,
      "height": 45.0,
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
          -5.1,
          45.0
        ],
        [
          -505.1,
          45.0
        ],
        [
          -504.1,
          0.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000016",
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
      "id": "t0000063",
      "type": "text",
      "x": 775.0,
      "y": 328.0,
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
      "text": "Oracle manifest",
      "originalText": "Oracle manifest",
      "rawText": "Oracle manifest",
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
      "x": 1095.7,
      "y": 295.0,
      "width": 43.5,
      "height": 240.0,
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
          -43.5,
          240.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000016",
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
      "x": 1004.0,
      "y": 403.0,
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
      "text": "PutRecords",
      "originalText": "PutRecords",
      "rawText": "PutRecords",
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
      "x": 1149.0,
      "y": 295.0,
      "width": 207.6,
      "height": 415.0,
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
          83.0,
          130.0
        ],
        [
          83.0,
          350.0
        ],
        [
          191.0,
          350.0
        ],
        [
          207.6,
          415.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000016",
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
      "id": "t0000067",
      "type": "text",
      "x": 1162.0,
      "y": 523.0,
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
      "text": "SK snapshots",
      "originalText": "SK snapshots",
      "rawText": "SK snapshots",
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
      "x": 1078.1,
      "y": 535.0,
      "width": 272.2,
      "height": 240.0,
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
          86.9,
          -105.0
        ],
        [
          246.9,
          -105.0
        ],
        [
          272.2,
          -240.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000028",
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
      "id": "t0000069",
      "type": "text",
      "x": 1175.0,
      "y": 418.0,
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
      "text": "GetRecords",
      "originalText": "GetRecords",
      "rawText": "GetRecords",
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
      "x": 1320.0,
      "y": 295.0,
      "width": 716.0,
      "height": 415.0,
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
          -85.0,
          130.0
        ],
        [
          -470.0,
          130.0
        ],
        [
          -470.0,
          345.0
        ],
        [
          -710.0,
          345.0
        ],
        [
          -716.0,
          415.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000018",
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
      "id": "t0000071",
      "type": "text",
      "x": 972.5,
      "y": 413.0,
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
      "text": "Parquet",
      "originalText": "Parquet",
      "rawText": "Parquet",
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
      "x": 1210.0,
      "y": 575.0,
      "width": 45.0,
      "height": 1.0,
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
          45.0,
          0.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000028",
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
      "id": "t0000073",
      "type": "text",
      "x": 1162.5,
      "y": 563.0,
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
      "text": "OPTIONAL",
      "originalText": "OPTIONAL",
      "rawText": "OPTIONAL",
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
      "x": 1311.5,
      "y": 615.0,
      "width": 700.3,
      "height": 95.0,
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
          -91.5,
          33.0
        ],
        [
          -686.5,
          33.0
        ],
        [
          -700.3,
          95.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000030",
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
      "id": "t0000075",
      "type": "text",
      "x": 852.5,
      "y": 636.0,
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
      "text": "OPTIONAL",
      "originalText": "OPTIONAL",
      "rawText": "OPTIONAL",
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
      "x": 1010.0,
      "y": 762.5,
      "width": 25.0,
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
          -25.0,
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
        "elementId": "n0000036",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000077",
      "type": "text",
      "x": 927.5,
      "y": 750.5,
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
      "text": "Schemas",
      "originalText": "Schemas",
      "rawText": "Schemas",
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
      "x": 739.0,
      "y": 762.5,
      "width": 6.0,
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
          6.0,
          0.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000034",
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
      "x": 672.0,
      "y": 750.5,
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
      "text": "Parquet",
      "originalText": "Parquet",
      "rawText": "Parquet",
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
      "x": 1618.3,
      "y": 295.0,
      "width": 755.1,
      "height": 415.0,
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
          6.7,
          130.0
        ],
        [
          6.7,
          360.0
        ],
        [
          -743.3,
          360.0
        ],
        [
          -748.4,
          415.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000020",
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
      "id": "t0000081",
      "type": "text",
      "x": 1180.0,
      "y": 643.0,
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
      "text": "as_of SQL",
      "originalText": "as_of SQL",
      "rawText": "as_of SQL",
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
      "x": 1625.0,
      "y": 295.0,
      "width": 268.5,
      "height": 415.0,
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
          20.0,
          130.0
        ],
        [
          20.0,
          347.0
        ],
        [
          -240.0,
          347.0
        ],
        [
          -248.5,
          415.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000020",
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
      "id": "t0000083",
      "type": "text",
      "x": 1445.0,
      "y": 630.0,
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
      "text": "PROPOSED",
      "originalText": "PROPOSED",
      "rawText": "PROPOSED",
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
      "x": 1633.3,
      "y": 295.0,
      "width": 36.7,
      "height": 415.0,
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
          36.7,
          130.0
        ],
        [
          36.7,
          375.0
        ],
        [
          18.7,
          415.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000020",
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
      "id": "t0000085",
      "type": "text",
      "x": 1600.0,
      "y": 535.5,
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
      "text": "Converse",
      "originalText": "Converse",
      "rawText": "Converse",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000084",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "t0000086",
      "type": "text",
      "x": 40,
      "y": 895,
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
      "id": "n0000087",
      "type": "rectangle",
      "x": 40,
      "y": 919,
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
      "x": 50,
      "y": 929,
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
      "text": "Implemented (Scaffold)",
      "originalText": "Implemented (Scaffold)",
      "rawText": "Implemented (Scaffold)",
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
      "x": 231,
      "y": 919,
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
      "x": 241,
      "y": 929,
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
      "text": "Planned / Teardown",
      "originalText": "Planned / Teardown",
      "rawText": "Planned / Teardown",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000089",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000091",
      "type": "rectangle",
      "x": 422,
      "y": 919,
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
      "index": "a0091",
      "roundness": {
        "type": 3
      },
      "seed": 1091,
      "version": 1,
      "versionNonce": 2091,
      "isDeleted": false,
      "boundElements": [
        {
          "id": "t0000092",
          "type": "text"
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000092",
      "type": "text",
      "x": 432,
      "y": 929,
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
      "text": "Recommended",
      "originalText": "Recommended",
      "rawText": "Recommended",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000091",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "n0000093",
      "type": "rectangle",
      "x": 613,
      "y": 919,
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
      "x": 623,
      "y": 929,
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
      "text": "Optional Ephemeral",
      "originalText": "Optional Ephemeral",
      "rawText": "Optional Ephemeral",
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
      "x": 804,
      "y": 919,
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
      "x": 814,
      "y": 929,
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
      "text": "External Dataset",
      "originalText": "External Dataset",
      "rawText": "External Dataset",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000095",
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
