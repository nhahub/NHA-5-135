---
excalidraw-plugin: parsed
tags:
  - excalidraw
  - c4-architecture
---
==⚠ Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==

# Excalidraw Data

## Text Elements
C4 Level 3a — Component Diagram: Python Data Processing Simulator, Ingestion & Pandas Join (Simulator Manifest = Independent OBJ-2 Oracle) ^t0000001

S3: Cached 715 Scores [External Store] ^t0000003

Container: Simulator & Kinesis Producer [Python 3.12] ^t0000005

Event Generator [PLANNED / REC] 1,000 parts (S1/S8), M1/CAM1, 10 Hz sensors, maintenance ^t0000007

Event Schema Validator [RECOMMENDED] Enforces run_id, event_type, event_ts, ingest_ts (REV-01) ^t0000009

Fault Injector [PLANNED] ~1% dupes, ~1% late, ~0.5% missing readings ^t0000011

Kinesis Producer [PLANNED / REC] PutRecords <=500/call Throttled ~750 rec/s ^t0000013

Simulator Ground-Truth Manifest [RECOMMENDED • OBJ-2 Oracle] Clean pre-fault linkage truth (Pandas is NOT the oracle) ^t0000015

Amazon DynamoDB [External Store] Timestamped SK snapshots ^t0000017

Kinesis Data Streams [External Stream] 1 Shard (station_id key) ^t0000019

Container: Python Consumer & Pandas Processor [Python 3.12 + pandas] ^t0000021

Kinesis Consumer [RECOMMENDED] GetRecords / local replay ^t0000023

Event Deduplicator [RECOMMENDED] Earliest ingest_ts by REV-01 per-type keys ^t0000025

Part-to-Station Attribution [RECOMMENDED] M1 [ts_enter, ts_exit), (run_id, part_id) inspection ^t0000027

Sensor Window Aggregator [RECOMMENDED] mean, max, std(ddof=1), count, expected_count ^t0000029

Pandas Join Processor [RECOMMENDED] Part-level join Zero imputation (null) ^t0000031

Data Quality Validator [RECOMMENDED] Overlaps, partial windows, REV-03 completeness ^t0000033

Quarantine Handler [PLANNED / REC] Dupes, late, overlaps, unmatched + reason codes ^t0000035

Parquet Writer [RECOMMENDED] Immutable Snappy Parquet (1 file per run_id) ^t0000037

Amazon S3: lake/ & quarantine/ [External Store] Append-only Parquet Lakehouse ^t0000039

715 scores ^t0000041

Clean events ^t0000043

Pre-fault oracle ^t0000045

Valid stream ^t0000047

Faulted stream ^t0000049

SK snapshots ^t0000051

PutRecords ^t0000053

GetRecords ^t0000055

Events ^t0000057

Unique ^t0000059

M1 windows ^t0000061

Channel stats ^t0000063

Part records ^t0000065

Dupes ^t0000067

Overlaps/unmatched ^t0000069

Late >ts_exit ^t0000071

Quality flags ^t0000073

Valid rows ^t0000075

Fault rows ^t0000077

PutObject ^t0000079

OBJ-2 clean evaluation ^t0000081

Legend ^t0000082

Planned Component ^t0000084

Recommended Component ^t0000086

External AWS Store ^t0000088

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
      "text": "C4 Level 3a \u2014 Component Diagram: Python Data Processing\nSimulator, Ingestion & Pandas Join (Simulator Manifest = Independent OBJ-2 Oracle)",
      "originalText": "C4 Level 3a \u2014 Component Diagram: Python Data Processing\nSimulator, Ingestion & Pandas Join (Simulator Manifest = Independent OBJ-2 Oracle)",
      "rawText": "C4 Level 3a \u2014 Component Diagram: Python Data Processing\nSimulator, Ingestion & Pandas Join (Simulator Manifest = Independent OBJ-2 Oracle)",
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
      "y": 125,
      "width": 210,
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
      "index": "a0002",
      "roundness": null,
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
      "y": 135,
      "width": 190,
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
      "text": "S3: Cached 715 Scores\n[External Store]",
      "originalText": "S3: Cached 715 Scores\n[External Store]",
      "rawText": "S3: Cached 715 Scores\n[External Store]",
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
      "x": 280,
      "y": 90,
      "width": 1140,
      "height": 275,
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
      "x": 294,
      "y": 98,
      "width": 415.5,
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
      "text": "Container: Simulator & Kinesis Producer [Python 3.12]",
      "originalText": "Container: Simulator & Kinesis Producer [Python 3.12]",
      "rawText": "Container: Simulator & Kinesis Producer [Python 3.12]",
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
      "x": 300,
      "y": 135,
      "width": 240,
      "height": 100,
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
          "id": "a0000040",
          "type": "arrow"
        },
        {
          "id": "a0000042",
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
      "id": "t0000007",
      "type": "text",
      "x": 310,
      "y": 145,
      "width": 220,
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
      "text": "Event Generator\n[PLANNED / REC]\n1,000 parts (S1/S8), M1/CAM1,\n10 Hz sensors, maintenance",
      "originalText": "Event Generator\n[PLANNED / REC]\n1,000 parts (S1/S8), M1/CAM1,\n10 Hz sensors, maintenance",
      "rawText": "Event Generator\n[PLANNED / REC]\n1,000 parts (S1/S8), M1/CAM1,\n10 Hz sensors, maintenance",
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
      "x": 580,
      "y": 135,
      "width": 240,
      "height": 100,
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
      "id": "t0000009",
      "type": "text",
      "x": 590,
      "y": 145,
      "width": 220,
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
      "text": "Event Schema Validator\n[RECOMMENDED]\nEnforces run_id, event_type,\nevent_ts, ingest_ts (REV-01)",
      "originalText": "Event Schema Validator\n[RECOMMENDED]\nEnforces run_id, event_type,\nevent_ts, ingest_ts (REV-01)",
      "rawText": "Event Schema Validator\n[RECOMMENDED]\nEnforces run_id, event_type,\nevent_ts, ingest_ts (REV-01)",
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
      "x": 860,
      "y": 135,
      "width": 230,
      "height": 100,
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
      "id": "t0000011",
      "type": "text",
      "x": 870,
      "y": 145,
      "width": 210,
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
      "text": "Fault Injector\n[PLANNED]\n~1% dupes, ~1% late,\n~0.5% missing readings",
      "originalText": "Fault Injector\n[PLANNED]\n~1% dupes, ~1% late,\n~0.5% missing readings",
      "rawText": "Fault Injector\n[PLANNED]\n~1% dupes, ~1% late,\n~0.5% missing readings",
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
      "x": 1130,
      "y": 135,
      "width": 260,
      "height": 100,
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
          "id": "a0000048",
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
      "id": "t0000013",
      "type": "text",
      "x": 1140,
      "y": 145,
      "width": 240,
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
      "text": "Kinesis Producer\n[PLANNED / REC]\nPutRecords <=500/call\nThrottled ~750 rec/s",
      "originalText": "Kinesis Producer\n[PLANNED / REC]\nPutRecords <=500/call\nThrottled ~750 rec/s",
      "rawText": "Kinesis Producer\n[PLANNED / REC]\nPutRecords <=500/call\nThrottled ~750 rec/s",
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
      "x": 560,
      "y": 255,
      "width": 280,
      "height": 95,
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
      "roundness": null,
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
          "id": "a0000080",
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
      "x": 570,
      "y": 265,
      "width": 260,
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
      "text": "Simulator Ground-Truth Manifest\n[RECOMMENDED \u2022 OBJ-2 Oracle]\nClean pre-fault linkage truth\n(Pandas is NOT the oracle)",
      "originalText": "Simulator Ground-Truth Manifest\n[RECOMMENDED \u2022 OBJ-2 Oracle]\nClean pre-fault linkage truth\n(Pandas is NOT the oracle)",
      "rawText": "Simulator Ground-Truth Manifest\n[RECOMMENDED \u2022 OBJ-2 Oracle]\nClean pre-fault linkage truth\n(Pandas is NOT the oracle)",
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
      "x": 300,
      "y": 400,
      "width": 240,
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
      "index": "a0016",
      "roundness": null,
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
        }
      ],
      "updated": 1733600000000,
      "link": null,
      "locked": false
    },
    {
      "id": "t0000017",
      "type": "text",
      "x": 310,
      "y": 410,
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
      "text": "Amazon DynamoDB\n[External Store]\nTimestamped SK snapshots",
      "originalText": "Amazon DynamoDB\n[External Store]\nTimestamped SK snapshots",
      "rawText": "Amazon DynamoDB\n[External Store]\nTimestamped SK snapshots",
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
      "x": 1130,
      "y": 400,
      "width": 260,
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
        },
        {
          "id": "a0000054",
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
      "x": 1140,
      "y": 410,
      "width": 240,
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
      "text": "Kinesis Data Streams\n[External Stream]\n1 Shard (station_id key)",
      "originalText": "Kinesis Data Streams\n[External Stream]\n1 Shard (station_id key)",
      "rawText": "Kinesis Data Streams\n[External Stream]\n1 Shard (station_id key)",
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
      "y": 515,
      "width": 1450,
      "height": 335,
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
      "y": 523,
      "width": 533.1,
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
      "text": "Container: Python Consumer & Pandas Processor [Python 3.12 + pandas]",
      "originalText": "Container: Python Consumer & Pandas Processor [Python 3.12 + pandas]",
      "rawText": "Container: Python Consumer & Pandas Processor [Python 3.12 + pandas]",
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
      "y": 565,
      "width": 207,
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
      "id": "t0000023",
      "type": "text",
      "x": 70,
      "y": 575,
      "width": 187,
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
      "text": "Kinesis Consumer\n[RECOMMENDED]\nGetRecords / local replay",
      "originalText": "Kinesis Consumer\n[RECOMMENDED]\nGetRecords / local replay",
      "rawText": "Kinesis Consumer\n[RECOMMENDED]\nGetRecords / local replay",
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
      "x": 295,
      "y": 565,
      "width": 215,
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
          "id": "t0000025",
          "type": "text"
        },
        {
          "id": "a0000056",
          "type": "arrow"
        },
        {
          "id": "a0000058",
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
      "id": "t0000025",
      "type": "text",
      "x": 305,
      "y": 575,
      "width": 195,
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
      "text": "Event Deduplicator\n[RECOMMENDED]\nEarliest ingest_ts by\nREV-01 per-type keys",
      "originalText": "Event Deduplicator\n[RECOMMENDED]\nEarliest ingest_ts by\nREV-01 per-type keys",
      "rawText": "Event Deduplicator\n[RECOMMENDED]\nEarliest ingest_ts by\nREV-01 per-type keys",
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
      "x": 540,
      "y": 565,
      "width": 228,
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
          "id": "a0000058",
          "type": "arrow"
        },
        {
          "id": "a0000060",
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
      "id": "t0000027",
      "type": "text",
      "x": 550,
      "y": 575,
      "width": 208,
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
      "text": "Part-to-Station Attribution\n[RECOMMENDED]\nM1 [ts_enter, ts_exit),\n(run_id, part_id) inspection",
      "originalText": "Part-to-Station Attribution\n[RECOMMENDED]\nM1 [ts_enter, ts_exit),\n(run_id, part_id) inspection",
      "rawText": "Part-to-Station Attribution\n[RECOMMENDED]\nM1 [ts_enter, ts_exit),\n(run_id, part_id) inspection",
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
      "x": 795,
      "y": 565,
      "width": 215,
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
          "id": "a0000060",
          "type": "arrow"
        },
        {
          "id": "a0000062",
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
      "id": "t0000029",
      "type": "text",
      "x": 805,
      "y": 575,
      "width": 195,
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
      "text": "Sensor Window Aggregator\n[RECOMMENDED]\nmean, max, std(ddof=1),\ncount, expected_count",
      "originalText": "Sensor Window Aggregator\n[RECOMMENDED]\nmean, max, std(ddof=1),\ncount, expected_count",
      "rawText": "Sensor Window Aggregator\n[RECOMMENDED]\nmean, max, std(ddof=1),\ncount, expected_count",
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
      "x": 1040,
      "y": 565,
      "width": 200,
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
          "id": "a0000062",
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
      "id": "t0000031",
      "type": "text",
      "x": 1050,
      "y": 575,
      "width": 180,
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
      "text": "Pandas Join Processor\n[RECOMMENDED]\nPart-level join\nZero imputation (null)",
      "originalText": "Pandas Join Processor\n[RECOMMENDED]\nPart-level join\nZero imputation (null)",
      "rawText": "Pandas Join Processor\n[RECOMMENDED]\nPart-level join\nZero imputation (null)",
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
      "x": 1270,
      "y": 565,
      "width": 214,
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
          "id": "a0000064",
          "type": "arrow"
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
      "id": "t0000033",
      "type": "text",
      "x": 1280,
      "y": 575,
      "width": 194,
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
      "text": "Data Quality Validator\n[RECOMMENDED]\nOverlaps, partial windows,\nREV-03 completeness",
      "originalText": "Data Quality Validator\n[RECOMMENDED]\nOverlaps, partial windows,\nREV-03 completeness",
      "rawText": "Data Quality Validator\n[RECOMMENDED]\nOverlaps, partial windows,\nREV-03 completeness",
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
      "x": 540,
      "y": 720,
      "width": 240,
      "height": 100,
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
      "index": "a0034",
      "roundness": {
        "type": 3
      },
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
          "id": "a0000066",
          "type": "arrow"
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
      "id": "t0000035",
      "type": "text",
      "x": 550,
      "y": 730,
      "width": 220,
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
      "text": "Quarantine Handler\n[PLANNED / REC]\nDupes, late, overlaps,\nunmatched + reason codes",
      "originalText": "Quarantine Handler\n[PLANNED / REC]\nDupes, late, overlaps,\nunmatched + reason codes",
      "rawText": "Quarantine Handler\n[PLANNED / REC]\nDupes, late, overlaps,\nunmatched + reason codes",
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
      "x": 1200,
      "y": 720,
      "width": 275,
      "height": 100,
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
      "x": 1210,
      "y": 730,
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
      "text": "Parquet Writer\n[RECOMMENDED]\nImmutable Snappy Parquet\n(1 file per run_id)",
      "originalText": "Parquet Writer\n[RECOMMENDED]\nImmutable Snappy Parquet\n(1 file per run_id)",
      "rawText": "Parquet Writer\n[RECOMMENDED]\nImmutable Snappy Parquet\n(1 file per run_id)",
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
      "x": 1200,
      "y": 880,
      "width": 275,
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
          "id": "a0000078",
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
      "x": 1210,
      "y": 890,
      "width": 255,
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
      "text": "Amazon S3: lake/ & quarantine/\n[External Store]\nAppend-only Parquet Lakehouse",
      "originalText": "Amazon S3: lake/ & quarantine/\n[External Store]\nAppend-only Parquet Lakehouse",
      "rawText": "Amazon S3: lake/ & quarantine/\n[External Store]\nAppend-only Parquet Lakehouse",
      "fontSize": 13,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000038",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "a0000040",
      "type": "arrow",
      "x": 250.0,
      "y": 174.2,
      "width": 50.0,
      "height": 3.2,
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
          50.0,
          3.2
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
      "x": 205.0,
      "y": 163.8,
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
      "text": "715 scores",
      "originalText": "715 scores",
      "rawText": "715 scores",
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
      "x": 540.0,
      "y": 185.0,
      "width": 40.0,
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
          40.0,
          0.0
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
      "id": "t0000043",
      "type": "text",
      "x": 490.0,
      "y": 173.0,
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
      "text": "Clean events",
      "originalText": "Clean events",
      "rawText": "Clean events",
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
      "x": 700.0,
      "y": 235.0,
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
          0.0,
          20.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000008",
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
      "x": 630.0,
      "y": 233.0,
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
      "text": "Pre-fault oracle",
      "originalText": "Pre-fault oracle",
      "rawText": "Pre-fault oracle",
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
      "x": 820.0,
      "y": 185.0,
      "width": 40.0,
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
          40.0,
          0.0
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
      "id": "t0000047",
      "type": "text",
      "x": 770.0,
      "y": 173.0,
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
      "text": "Valid stream",
      "originalText": "Valid stream",
      "rawText": "Valid stream",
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
      "x": 1090.0,
      "y": 185.0,
      "width": 40.0,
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
          40.0,
          0.0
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
      "id": "t0000049",
      "type": "text",
      "x": 1040.0,
      "y": 173.0,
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
      "text": "Faulted stream",
      "originalText": "Faulted stream",
      "rawText": "Faulted stream",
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
      "x": 420.0,
      "y": 235.0,
      "width": 1.0,
      "height": 165.0,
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
          0.0,
          165.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000006",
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
      "x": 350.0,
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
      "text": "SK snapshots",
      "originalText": "SK snapshots",
      "rawText": "SK snapshots",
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
      "x": 1260.0,
      "y": 235.0,
      "width": 1.0,
      "height": 165.0,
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
          0.0,
          165.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000012",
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
      "x": 1190.0,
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
      "text": "PutRecords",
      "originalText": "PutRecords",
      "rawText": "PutRecords",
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
      "x": 1167.1,
      "y": 485.0,
      "width": 1007.1,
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
          -37.1,
          17.0
        ],
        [
          -1007.1,
          17.0
        ],
        [
          -1005.1,
          80.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000018",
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
      "id": "t0000055",
      "type": "text",
      "x": 575.0,
      "y": 490.0,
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
      "text": "GetRecords",
      "originalText": "GetRecords",
      "rawText": "GetRecords",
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
      "x": 267.0,
      "y": 612.5,
      "width": 28.0,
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
          28.0,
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
        "elementId": "n0000024",
        "focus": 0,
        "gap": 4
      },
      "startArrowhead": null,
      "endArrowhead": "arrow"
    },
    {
      "id": "t0000057",
      "type": "text",
      "x": 211.0,
      "y": 600.5,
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
      "text": "Events",
      "originalText": "Events",
      "rawText": "Events",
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
      "x": 510.0,
      "y": 612.5,
      "width": 30.0,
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
          30.0,
          0.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000024",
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
      "id": "t0000059",
      "type": "text",
      "x": 455.0,
      "y": 600.5,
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
      "text": "Unique",
      "originalText": "Unique",
      "rawText": "Unique",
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
      "x": 768.0,
      "y": 612.5,
      "width": 27.0,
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
          27.0,
          0.0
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
      "id": "t0000061",
      "type": "text",
      "x": 711.5,
      "y": 600.5,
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
      "text": "M1 windows",
      "originalText": "M1 windows",
      "rawText": "M1 windows",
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
      "x": 1010.0,
      "y": 612.5,
      "width": 30.0,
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
          30.0,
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
      "id": "t0000063",
      "type": "text",
      "x": 955.0,
      "y": 600.5,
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
      "text": "Channel stats",
      "originalText": "Channel stats",
      "rawText": "Channel stats",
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
      "x": 1240.0,
      "y": 612.5,
      "width": 30.0,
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
          30.0,
          0.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000030",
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
      "id": "t0000065",
      "type": "text",
      "x": 1185.0,
      "y": 600.5,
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
      "text": "Part records",
      "originalText": "Part records",
      "rawText": "Part records",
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
      "x": 480.2,
      "y": 660.0,
      "width": 98.1,
      "height": 60.0,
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
          98.1,
          60.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000024",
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
      "id": "t0000067",
      "type": "text",
      "x": 459.2,
      "y": 678.0,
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
      "text": "Dupes",
      "originalText": "Dupes",
      "rawText": "Dupes",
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
      "x": 655.8,
      "y": 660.0,
      "width": 2.3,
      "height": 60.0,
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
          2.3,
          60.0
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
      "id": "t0000069",
      "type": "text",
      "x": 587.0,
      "y": 678.0,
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
      "text": "Overlaps/unmatched",
      "originalText": "Overlaps/unmatched",
      "rawText": "Overlaps/unmatched",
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
      "x": 829.4,
      "y": 660.0,
      "width": 92.4,
      "height": 60.0,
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
          -92.4,
          60.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000028",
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
      "x": 713.2,
      "y": 678.0,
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
      "text": "Late >ts_exit",
      "originalText": "Late >ts_exit",
      "rawText": "Late >ts_exit",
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
      "x": 1314.5,
      "y": 660.0,
      "width": 585.7,
      "height": 60.0,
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
          -39.5,
          30.0
        ],
        [
          -544.5,
          30.0
        ],
        [
          -585.7,
          60.0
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
      "id": "t0000073",
      "type": "text",
      "x": 952.5,
      "y": 678.0,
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
      "text": "Quality flags",
      "originalText": "Quality flags",
      "rawText": "Quality flags",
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
      "x": 1365.1,
      "y": 660.0,
      "width": 15.0,
      "height": 60.0,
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
          -15.0,
          60.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000032",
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
      "x": 1287.6,
      "y": 678.0,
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
      "text": "Valid rows",
      "originalText": "Valid rows",
      "rawText": "Valid rows",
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
      "x": 780.0,
      "y": 770.0,
      "width": 420.0,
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
          420.0,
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
      "id": "t0000077",
      "type": "text",
      "x": 920.0,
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
      "text": "Fault rows",
      "originalText": "Fault rows",
      "rawText": "Fault rows",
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
      "x": 1337.5,
      "y": 820.0,
      "width": 1.0,
      "height": 60.0,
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
          60.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000036",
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
      "id": "t0000079",
      "type": "text",
      "x": 1267.5,
      "y": 838.0,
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
      "text": "PutObject",
      "originalText": "PutObject",
      "rawText": "PutObject",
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
      "x": 1475.0,
      "y": 770.0,
      "width": 810.0,
      "height": 420.0,
      "angle": 0,
      "strokeColor": "#0987A0",
      "backgroundColor": "transparent",
      "fillStyle": "solid",
      "strokeWidth": 2,
      "strokeStyle": "dashed",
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
          35.0,
          0.0
        ],
        [
          35.0,
          -388.0
        ],
        [
          -775.0,
          -388.0
        ],
        [
          -775.0,
          -420.0
        ]
      ],
      "lastCommittedPoint": null,
      "startBinding": {
        "elementId": "n0000036",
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
      "id": "t0000081",
      "type": "text",
      "x": 1035.0,
      "y": 370.0,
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
      "text": "OBJ-2 clean evaluation",
      "originalText": "OBJ-2 clean evaluation",
      "rawText": "OBJ-2 clean evaluation",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "a0000080",
      "lineHeight": 1.25,
      "autoResize": true
    },
    {
      "id": "t0000082",
      "type": "text",
      "x": 40,
      "y": 890,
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
      "id": "n0000083",
      "type": "rectangle",
      "x": 40,
      "y": 914,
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
      "x": 50,
      "y": 924,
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
      "text": "Planned Component",
      "originalText": "Planned Component",
      "rawText": "Planned Component",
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
      "x": 231,
      "y": 914,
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
      "x": 241,
      "y": 924,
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
      "text": "Recommended Component",
      "originalText": "Recommended Component",
      "rawText": "Recommended Component",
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
      "x": 422,
      "y": 914,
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
      "x": 432,
      "y": 924,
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
      "text": "External AWS Store",
      "originalText": "External AWS Store",
      "rawText": "External AWS Store",
      "fontSize": 11,
      "fontFamily": 2,
      "textAlign": "center",
      "verticalAlign": "middle",
      "containerId": "n0000087",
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
