"""Generate native Obsidian Excalidraw (.excalidraw.md) C4 architecture diagrams."""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

EXCALIDRAW_SOURCE = (
    "https://github.com/zsviczian/obsidian-excalidraw-plugin/releases/tag/2.29.2"
)

# C4 status & element palette (high contrast, clean light-canvas readability)
PALETTE: dict[str, dict[str, str]] = {
    "person": {"bg": "#08427B", "stroke": "#052E56", "text": "#FFFFFF"},
    "system": {"bg": "#1168BD", "stroke": "#0B4884", "text": "#FFFFFF"},
    "planned": {"bg": "#438DD5", "stroke": "#1A365D", "text": "#FFFFFF"},
    "recommended": {"bg": "#2B6CB0", "stroke": "#00B5D8", "text": "#FFFFFF"},
    "implemented": {"bg": "#2F855A", "stroke": "#1C4532", "text": "#FFFFFF"},
    "optional": {"bg": "#FEFCBF", "stroke": "#D69E2E", "text": "#744210"},
    "external": {"bg": "#718096", "stroke": "#4A5568", "text": "#FFFFFF"},
    "component": {"bg": "#85BBF0", "stroke": "#1A365D", "text": "#0F172A"},
    "component_rec": {"bg": "#63B3ED", "stroke": "#0987A0", "text": "#0F172A"},
    "boundary": {"bg": "transparent", "stroke": "#2B6CB0", "text": "#1A365D"},
    "boundary_aws": {"bg": "transparent", "stroke": "#DD6B20", "text": "#9C4221"},
    "boundary_ext": {"bg": "transparent", "stroke": "#718096", "text": "#2D3748"},
    "boundary_sub": {"bg": "#F8FAFC", "stroke": "#64748B", "text": "#334155"},
}


@dataclass
class SceneBuilder:
    """Builds a schema-valid Obsidian Excalidraw v2.29.2 scene with 8-char IDs."""

    title: str
    elements: list[dict[str, Any]] = field(default_factory=list)
    text_entries: list[tuple[str, str]] = field(default_factory=list)
    boxes: dict[str, dict[str, Any]] = field(default_factory=dict)
    _counter: int = 0

    def _next_id(self, prefix: str = "e") -> str:
        self._counter += 1
        return f"{prefix}{self._counter:07d}"  # exact 8 characters

    def _base_element(
        self,
        elem_id: str,
        elem_type: str,
        x: float,
        y: float,
        w: float,
        h: float,
        stroke: str = "#1e1e1e",
        bg: str = "transparent",
        stroke_style: str = "solid",
        stroke_width: int = 2,
        roundness: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        return {
            "id": elem_id,
            "type": elem_type,
            "x": round(x, 1),
            "y": round(y, 1),
            "width": round(w, 1),
            "height": round(h, 1),
            "angle": 0,
            "strokeColor": stroke,
            "backgroundColor": bg,
            "fillStyle": "solid",
            "strokeWidth": stroke_width,
            "strokeStyle": stroke_style,
            "roughness": 0,
            "opacity": 100,
            "groupIds": [],
            "frameId": None,
            "index": f"a{self._counter:04d}",
            "roundness": roundness,
            "seed": 1000 + self._counter,
            "version": 1,
            "versionNonce": 2000 + self._counter,
            "isDeleted": False,
            "boundElements": [],
            "updated": 1733600000000,
            "link": None,
            "locked": False,
        }

    def add_title(self, subtitle: str, x: float = 40, y: float = 16) -> None:
        self.add_text(
            f"{self.title}\n{subtitle}",
            x=x,
            y=y,
            font_size=22,
            color="#0F172A",
            align="left",
        )

    def add_text(
        self,
        text: str,
        x: float,
        y: float,
        font_size: int = 14,
        color: str = "#0F172A",
        align: str = "center",
        container_id: str | None = None,
        max_width: float | None = None,
    ) -> str:
        tid = self._next_id("t")
        lines = text.splitlines() or [text]
        longest = max(len(line) for line in lines)
        est_w = max_width if max_width else max(40.0, longest * font_size * 0.56)
        est_h = max(20.0, len(lines) * font_size * 1.3)
        elem: dict[str, Any] = {
            **self._base_element(tid, "text", x, y, est_w, est_h, stroke=color),
            "text": text,
            "originalText": text,
            "rawText": text,
            "fontSize": font_size,
            "fontFamily": 2,
            "textAlign": align,
            "verticalAlign": "middle" if container_id else "top",
            "containerId": container_id,
            "lineHeight": 1.25,
            "autoResize": True,
        }
        self.elements.append(elem)
        self.text_entries.append((tid, text))
        return tid

    def add_boundary(
        self,
        key: str,
        label: str,
        x: float,
        y: float,
        w: float,
        h: float,
        style: str = "boundary",
        dashed: bool = True,
    ) -> str:
        colors = PALETTE[style]
        bid = self._next_id("b")
        rect = self._base_element(
            bid,
            "rectangle",
            x,
            y,
            w,
            h,
            stroke=colors["stroke"],
            bg=colors["bg"],
            stroke_style="dashed" if dashed else "solid",
            stroke_width=2,
            roundness={"type": 3},
        )
        self.elements.append(rect)
        self.boxes[key] = rect
        self.add_text(
            label,
            x=x + 14,
            y=y + 8,
            font_size=14,
            color=colors["text"],
            align="left",
        )
        return bid

    def add_box(
        self,
        key: str,
        label: str,
        x: float,
        y: float,
        w: float,
        h: float,
        style: str = "recommended",
        dashed: bool = False,
        font_size: int = 13,
        is_db: bool = False,
    ) -> str:
        lines = label.splitlines() or [label]
        min_w = max(len(line) for line in lines) * font_size * 0.56 + 24
        min_h = len(lines) * font_size * 1.28 + 20
        box_w = max(w, math.ceil(min_w))
        box_h = max(h, math.ceil(min_h))

        colors = PALETTE[style]
        bid = self._next_id("n")
        rect = self._base_element(
            bid,
            "rectangle",
            x,
            y,
            box_w,
            box_h,
            stroke=colors["stroke"],
            bg=colors["bg"],
            stroke_style="dashed" if (dashed or style == "optional") else "solid",
            stroke_width=3 if "rec" in style or style == "implemented" else 2,
            roundness={"type": 3} if not is_db else None,
        )
        self.elements.append(rect)
        self.boxes[key] = rect

        tid = self.add_text(
            label,
            x=x + 10,
            y=y + 10,
            font_size=font_size,
            color=colors["text"],
            align="center",
            container_id=bid,
            max_width=box_w - 20,
        )
        rect["boundElements"].append({"id": tid, "type": "text"})
        return bid

    def add_arrow(
        self,
        src_key: str,
        dst_key: str,
        label: str = "",
        dashed: bool = False,
        color: str = "#475569",
        waypoints: list[tuple[float, float]] | None = None,
        label_offset: tuple[float, float] = (0.0, 0.0),
    ) -> str:
        src = self.boxes[src_key]
        dst = self.boxes[dst_key]
        sx = src["x"] + src["width"] / 2
        sy = src["y"] + src["height"] / 2
        dx_c = dst["x"] + dst["width"] / 2
        dy_c = dst["y"] + dst["height"] / 2

        if waypoints:
            first_wx, first_wy = waypoints[0]
            last_wx, last_wy = waypoints[-1]
            start_x, start_y = _edge_point(src, first_wx - sx, first_wy - sy)
            end_x, end_y = _edge_point(dst, last_wx - dx_c, last_wy - dy_c)
            abs_pts = [(start_x, start_y), *waypoints, (end_x, end_y)]
        else:
            start_x, start_y = _edge_point(src, dx_c - sx, dy_c - sy)
            end_x, end_y = _edge_point(dst, sx - dx_c, sy - dy_c)
            abs_pts = [(start_x, start_y), (end_x, end_y)]

        rel_pts = [[round(px - start_x, 1), round(py - start_y, 1)] for px, py in abs_pts]
        xs = [p[0] for p in rel_pts]
        ys = [p[1] for p in rel_pts]

        aid = self._next_id("a")
        arrow: dict[str, Any] = {
            **self._base_element(
                aid,
                "arrow",
                start_x,
                start_y,
                max(1.0, max(xs) - min(xs)),
                max(1.0, max(ys) - min(ys)),
                stroke=color,
                stroke_style="dashed" if dashed else "solid",
                stroke_width=2,
                roundness={"type": 2},
            ),
            "points": rel_pts,
            "lastCommittedPoint": None,
            "startBinding": {"elementId": src["id"], "focus": 0, "gap": 4},
            "endBinding": {"elementId": dst["id"], "focus": 0, "gap": 4},
            "startArrowhead": None,
            "endArrowhead": "arrow",
        }
        self.elements.append(arrow)
        src["boundElements"].append({"id": aid, "type": "arrow"})
        dst["boundElements"].append({"id": aid, "type": "arrow"})

        if label:
            # Anchor label at midpoint of longest segment
            best_i = max(
                range(len(abs_pts) - 1),
                key=lambda idx: math.hypot(
                    abs_pts[idx + 1][0] - abs_pts[idx][0],
                    abs_pts[idx + 1][1] - abs_pts[idx][1],
                ),
            )
            mx = (abs_pts[best_i][0] + abs_pts[best_i + 1][0]) / 2 - 70 + label_offset[0]
            my = (abs_pts[best_i][1] + abs_pts[best_i + 1][1]) / 2 - 12 + label_offset[1]
            tid = self.add_text(
                label,
                x=mx,
                y=my,
                font_size=11,
                color="#975A16" if dashed else "#334155",
                align="center",
                container_id=aid,
                max_width=140,
            )
            arrow["boundElements"].append({"id": tid, "type": "text"})
        return aid

    def add_legend(self, x: float, y: float, items: list[tuple[str, str]]) -> None:
        self.add_text("Legend", x=x, y=y, font_size=13, color="#0F172A", align="left")
        cx = x
        for i, (style, label) in enumerate(items):
            key = f"_leg_{i}"
            self.add_box(key, label, x=cx, y=y + 24, w=175, h=38, style=style, font_size=11)
            cx += self.boxes[key]["width"] + 16

    def render_markdown(self, extra_tags: list[str] | None = None) -> str:
        tags = ["excalidraw", "c4-architecture"] + (extra_tags or [])
        tag_yaml = "\n".join(f"  - {t}" for t in tags)
        text_section = "\n\n".join(
            f"{txt.replace(chr(10), ' ')} ^{tid}" for tid, txt in self.text_entries
        )
        scene = {
            "type": "excalidraw",
            "version": 2,
            "source": EXCALIDRAW_SOURCE,
            "elements": self.elements,
            "appState": {
                "gridSize": None,
                "viewBackgroundColor": "#ffffff",
            },
            "files": {},
        }
        json_blob = json.dumps(scene, indent=2)
        return (
            "---\n"
            "excalidraw-plugin: parsed\n"
            "tags:\n"
            f"{tag_yaml}\n"
            "---\n"
            "==⚠ Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==\n\n"
            "# Excalidraw Data\n\n"
            "## Text Elements\n"
            f"{text_section}\n\n"
            "%%\n"
            "## Drawing\n"
            "```json\n"
            f"{json_blob}\n"
            "```\n"
            "%%\n"
        )


def _edge_point(box: dict[str, Any], vx: float, vy: float) -> tuple[float, float]:
    """Compute intersection of ray from box center (vx, vy) with box rectangle."""
    cx = box["x"] + box["width"] / 2
    cy = box["y"] + box["height"] / 2
    hw = box["width"] / 2
    hh = box["height"] / 2
    if math.isclose(vx, 0.0) and math.isclose(vy, 0.0):
        return cx, cy
    tx = hw / abs(vx) if not math.isclose(vx, 0.0) else float("inf")
    ty = hh / abs(vy) if not math.isclose(vy, 0.0) else float("inf")
    t = min(tx, ty)
    return cx + vx * t, cy + vy * t


def build_c4_context() -> SceneBuilder:
    s = SceneBuilder("C4 Level 1 — System Context")
    s.add_title("Manufacturing Defect and Causal Evidence System (Simulation Only)")

    s.add_box(
        "op",
        "Project Operator / Developer\n[Person]\nRuns Kaggle training, S1/S8 runs,\nas_of investigations & teardown",
        x=480,
        y=90,
        w=320,
        h=110,
        style="person",
    )
    s.add_boundary(
        "b_sys",
        "System Boundary — Built & Operated Solution (Zero Real-Machine / PLC Contact)",
        x=320,
        y=245,
        w=640,
        h=205,
        style="boundary",
    )
    s.add_box(
        "sys",
        "Manufacturing Defect & Causal Evidence System\n[PLANNED / RECOMMENDED]\nLinks parts to cached ResNet18 scores, 10 Hz M1 sensors,\nbatches & maintenance; ranks causes with typed claims.\n(Repo: uv Python 3.12 scaffold + doc tools)",
        x=355,
        y=290,
        w=570,
        h=135,
        style="recommended",
    )
    s.add_box(
        "kaggle",
        "Kaggle Dataset & Notebook Env\n[EXTERNAL / PLANNED]\n300x300 Casting Dataset (6,633 / 715)\nFree GPU (Colab backup). Zero AWS creds.",
        x=40,
        y=520,
        w=360,
        h=125,
        style="external",
    )
    s.add_box(
        "aws",
        "AWS Cloud Environment (us-east-1)\n[EXTERNAL / PLANNED / RECOMMENDED]\nS3, SageMaker Batch Transform, Kinesis,\nGlue/Athena (1 GB), DynamoDB, IAM, $40 Budget",
        x=450,
        y=520,
        w=380,
        h=125,
        style="external",
    )
    s.add_box(
        "bedrock",
        "Amazon Bedrock Foundation Models\n[EXTERNAL / RECOMMENDED]\nAnthropic Claude 4.5/4.6 via Converse API\nTool selection & narrative only (zero SQL/math)",
        x=880,
        y=520,
        w=380,
        h=125,
        style="external",
    )

    s.add_arrow("op", "sys", "Runs S1/S8, as_of queries & teardown\n[Local CLI]")
    s.add_arrow(
        "op",
        "kaggle",
        "Trains ResNet18 & downloads artifacts\n[HTTPS, Zero AWS Creds]",
        waypoints=[(210, 145), (210, 465)],
    )
    s.add_arrow("sys", "kaggle", "Consumes model.tar.gz & 715 images\n[Manual Transfer]")
    s.add_arrow("sys", "aws", "Batch Transform, Kinesis, Parquet, SQL\n[TLS / IAM]")
    s.add_arrow("sys", "bedrock", "Converse toolConfig & evidence\n[TLS / IAM]")

    s.add_legend(
        40,
        695,
        [
            ("person", "Person"),
            ("recommended", "Planned / Recommended"),
            ("external", "External System"),
        ],
    )
    return s


def build_c4_container() -> SceneBuilder:
    s = SceneBuilder("C4 Level 2 — Container Diagram")
    s.add_title("Applications, Processing Runtimes, AWS Data Stores & Trust Boundaries")

    s.add_box(
        "op",
        "Project Operator / Developer\n[Person]",
        x=660,
        y=80,
        w=260,
        h=80,
        style="person",
    )

    s.add_boundary(
        "b_kag",
        "Kaggle Training Env [Zero AWS Creds]",
        x=40,
        y=200,
        w=330,
        h=285,
        style="boundary_ext",
    )
    s.add_box(
        "nb",
        "Model Training Notebook\n[PLANNED / RECOMMENDED]\nKaggle GPU (Colab Optional)\nDihedral pHash + ResNet18\n-> model.tar.gz + metadata.json",
        x=60,
        y=240,
        w=290,
        h=125,
        style="recommended",
    )
    s.add_box(
        "ds",
        "Casting Product Dataset\n[EXTERNAL • CC BY-NC-ND 4.0]\n6,633 train / 715 test (300x300)",
        x=60,
        y=385,
        w=290,
        h=85,
        style="external",
        is_db=True,
    )

    s.add_boundary(
        "b_ws",
        "Workstation [Linux, Python 3.12 uv .venv, AWS CLI/SSO]",
        x=400,
        y=200,
        w=1340,
        h=245,
        style="boundary",
    )
    s.add_box(
        "ops",
        "Ops & Governance CLI\n[IMPLEMENTED scaffold + tools]\n[PLANNED P0 / teardown]\nuv .venv, S3 uploads, p0_bootstrap",
        x=420,
        y=255,
        w=285,
        h=155,
        style="implemented",
    )
    s.add_box(
        "sim",
        "Simulator & Kinesis Producer\n[PLANNED / RECOMMENDED]\n1,000 parts/run (S1/S8), M1/CAM1,\n10 Hz sensors, faults, manifest,\nPutRecords (~750 rec/s)",
        x=745,
        y=255,
        w=285,
        h=155,
        style="recommended",
    )
    s.add_box(
        "cons",
        "Python Consumer & Pandas\n[RECOMMENDED Baseline]\nDedupe, M1 window join, quarantine,\nSnappy Parquet writer (no imputation)",
        x=1070,
        y=255,
        w=310,
        h=155,
        style="recommended",
    )
    s.add_box(
        "agent",
        "Local Investigation & AI Agent\n[PLANNED / RECOMMENDED]\nBedrock Converse loop, Pydantic,\nas_of guards, LogReg+CUSUM, Verifier",
        x=1420,
        y=255,
        w=300,
        h=155,
        style="recommended",
    )

    s.add_boundary(
        "b_aws",
        "AWS Account — us-east-1 [IAM Least-Privilege & Private Storage Boundary]",
        x=40,
        y=535,
        w=1700,
        h=375,
        style="boundary_aws",
    )
    s.add_box(
        "sm",
        "SageMaker Batch Transform\n[RECOMMENDED • Ephemeral]\nml.m5.large scores 715 images once\nAuto-terminates ($0 idle)",
        x=60,
        y=585,
        w=295,
        h=120,
        style="recommended",
    )
    s.add_box(
        "s3",
        "Amazon S3 Bucket\n[PLANNED • Private SSE-S3]\nraw/, images/, models/, lake/,\nquarantine/, docs/, athena-results/",
        x=410,
        y=585,
        w=305,
        h=125,
        style="planned",
        is_db=True,
    )
    s.add_box(
        "kin",
        "Kinesis Data Streams\n[PLANNED • 1 Shard]\npartition key: station_id\n~750 rec/s (<1,000 cap)",
        x=755,
        y=585,
        w=270,
        h=120,
        style="planned",
    )
    s.add_box(
        "flink",
        "Managed Apache Flink\n[OPTIONAL • 60-min Spike]\nPyFlink 3.11 + JVM JARs (2 KPUs)\nMutually exclusive w/ Consumer",
        x=755,
        y=750,
        w=270,
        h=120,
        style="optional",
        dashed=True,
    )
    s.add_box(
        "ddb",
        "Amazon DynamoDB\n[PLANNED / RECOMMENDED]\nTimestamped snapshots (SK<=as_of)\nPROPOSED-only evidence requests",
        x=1070,
        y=585,
        w=290,
        h=120,
        style="recommended",
        is_db=True,
    )
    s.add_box(
        "athena",
        "Amazon Athena Workgroup\n[PLANNED / RECOMMENDED]\nEnforceWorkGroupConfiguration=true\n1 GB scan cutoff, as_of SQL",
        x=1070,
        y=750,
        w=290,
        h=120,
        style="recommended",
    )
    s.add_box(
        "glue",
        "AWS Glue Data Catalog\n[PLANNED / RECOMMENDED]\nAthena DDL + Partition Projection\n(run_id, no Crawlers)",
        x=1420,
        y=750,
        w=300,
        h=120,
        style="recommended",
        is_db=True,
    )
    s.add_box(
        "bedrock",
        "Amazon Bedrock Runtime\n[RECOMMENDED]\nConverse API (us.anthropic.claude-*)\nAgentCore excluded from baseline",
        x=1420,
        y=585,
        w=300,
        h=120,
        style="recommended",
    )

    s.add_arrow("nb", "ds", "Reads images")
    s.add_arrow("op", "nb", "Trains & downloads", waypoints=[(205, 130)])
    s.add_arrow("op", "ops", "P0 & staging")
    s.add_arrow("op", "sim", "Runs S1/S8")
    s.add_arrow("op", "agent", "as_of query", waypoints=[(1570, 130)])
    s.add_arrow("ops", "s3", "Uploads artifacts")
    s.add_arrow("ops", "sm", "Triggers 1x job", waypoints=[(386, 495), (205, 508)])
    s.add_arrow("sm", "s3", "715 scores")
    s.add_arrow("s3", "sim", "Cached scores")
    s.add_arrow("sim", "kin", "PutRecords ~750/s")
    s.add_arrow("sim", "ddb", "SK snapshots", waypoints=[(960, 480), (1180, 480)])
    s.add_arrow("kin", "cons", "GetRecords")
    s.add_arrow("cons", "s3", "Parquet lake/quarantine", waypoints=[(1140, 462), (620, 462)])
    s.add_arrow("kin", "flink", "OPTIONAL ALT", dashed=True, color="#B7791F")
    s.add_arrow(
        "flink",
        "s3",
        "OPTIONAL Parquet",
        dashed=True,
        color="#B7791F",
        waypoints=[(620, 810)],
    )
    s.add_arrow("athena", "glue", "Schemas")
    s.add_arrow("athena", "s3", "Scans Parquet", waypoints=[(1045, 885), (560, 885)])
    s.add_arrow("agent", "athena", "Parameterized SQL", waypoints=[(1390, 515), (1390, 775)])
    s.add_arrow("agent", "ddb", "SK<=as_of / PROPOSED")
    s.add_arrow("agent", "s3", "docs/ manual", waypoints=[(1470, 500), (650, 500)])
    s.add_arrow("agent", "bedrock", "Converse API")

    s.add_legend(
        40,
        935,
        [
            ("implemented", "Implemented (Scaffold)"),
            ("planned", "Planned (Proposal)"),
            ("recommended", "Recommended (Review)"),
            ("optional", "Optional (60-min Alt)"),
            ("external", "External Dataset"),
        ],
    )
    return s


def build_c4_components_data() -> SceneBuilder:
    s = SceneBuilder("C4 Level 3a — Component Diagram: Python Data Processing")
    s.add_title("Simulator, Ingestion & Pandas Join (Simulator Manifest = Independent OBJ-2 Oracle)")

    s.add_box(
        "s3_cache",
        "S3: Cached 715 Scores\n[External Store]",
        x=40,
        y=125,
        w=210,
        h=85,
        style="external",
        is_db=True,
    )

    s.add_boundary(
        "b_sim",
        "Container: Simulator & Kinesis Producer [Python 3.12]",
        x=280,
        y=90,
        w=1140,
        h=275,
        style="boundary",
    )
    s.add_box(
        "ev_gen",
        "Event Generator\n[PLANNED / REC]\n1,000 parts (S1/S8), M1/CAM1,\n10 Hz sensors, maintenance",
        x=300,
        y=135,
        w=240,
        h=100,
        style="component_rec",
    )
    s.add_box(
        "sch_val",
        "Event Schema Validator\n[RECOMMENDED]\nEnforces run_id, event_type,\nevent_ts, ingest_ts (REV-01)",
        x=580,
        y=135,
        w=240,
        h=100,
        style="component_rec",
    )
    s.add_box(
        "fault_inj",
        "Fault Injector\n[PLANNED]\n~1% dupes, ~1% late,\n~0.5% missing readings",
        x=860,
        y=135,
        w=230,
        h=100,
        style="component",
    )
    s.add_box(
        "kin_prod",
        "Kinesis Producer\n[PLANNED / REC]\nPutRecords <=500/call\nThrottled ~750 rec/s",
        x=1130,
        y=135,
        w=260,
        h=100,
        style="component_rec",
    )
    s.add_box(
        "manifest",
        "Simulator Ground-Truth Manifest\n[RECOMMENDED • OBJ-2 Oracle]\nClean pre-fault linkage truth\n(Pandas is NOT the oracle)",
        x=560,
        y=255,
        w=280,
        h=95,
        style="recommended",
        is_db=True,
    )

    s.add_box(
        "ddb",
        "Amazon DynamoDB\n[External Store]\nTimestamped SK snapshots",
        x=300,
        y=400,
        w=240,
        h=85,
        style="external",
        is_db=True,
    )
    s.add_box(
        "kinesis",
        "Kinesis Data Streams\n[External Stream]\n1 Shard (station_id key)",
        x=1130,
        y=400,
        w=260,
        h=85,
        style="external",
    )

    s.add_boundary(
        "b_cons",
        "Container: Python Consumer & Pandas Processor [Python 3.12 + pandas]",
        x=40,
        y=515,
        w=1450,
        h=335,
        style="boundary",
    )
    s.add_box(
        "kin_cons",
        "Kinesis Consumer\n[RECOMMENDED]\nGetRecords / local replay",
        x=60,
        y=565,
        w=205,
        h=95,
        style="component_rec",
    )
    s.add_box(
        "dedup",
        "Event Deduplicator\n[RECOMMENDED]\nEarliest ingest_ts by\nREV-01 per-type keys",
        x=295,
        y=565,
        w=215,
        h=95,
        style="component_rec",
    )
    s.add_box(
        "attr",
        "Part-to-Station Attribution\n[RECOMMENDED]\nM1 [ts_enter, ts_exit),\n(run_id, part_id) inspection",
        x=540,
        y=565,
        w=225,
        h=95,
        style="component_rec",
    )
    s.add_box(
        "win_agg",
        "Sensor Window Aggregator\n[RECOMMENDED]\nmean, max, std(ddof=1),\ncount, expected_count",
        x=795,
        y=565,
        w=215,
        h=95,
        style="component_rec",
    )
    s.add_box(
        "p_join",
        "Pandas Join Processor\n[RECOMMENDED]\nPart-level join\nZero imputation (null)",
        x=1040,
        y=565,
        w=200,
        h=95,
        style="component_rec",
    )
    s.add_box(
        "dq_val",
        "Data Quality Validator\n[RECOMMENDED]\nOverlaps, partial windows,\nREV-03 completeness",
        x=1270,
        y=565,
        w=205,
        h=95,
        style="component_rec",
    )
    s.add_box(
        "quar",
        "Quarantine Handler\n[PLANNED / REC]\nDupes, late, overlaps,\nunmatched + reason codes",
        x=540,
        y=720,
        w=240,
        h=100,
        style="component_rec",
    )
    s.add_box(
        "parq",
        "Parquet Writer\n[RECOMMENDED]\nImmutable Snappy Parquet\n(1 file per run_id)",
        x=1200,
        y=720,
        w=275,
        h=100,
        style="component_rec",
    )
    s.add_box(
        "s3_lake",
        "Amazon S3: lake/ & quarantine/\n[External Store]\nAppend-only Parquet Lakehouse",
        x=1200,
        y=880,
        w=275,
        h=85,
        style="external",
        is_db=True,
    )

    s.add_arrow("s3_cache", "ev_gen", "715 scores")
    s.add_arrow("ev_gen", "sch_val", "Clean events")
    s.add_arrow("sch_val", "manifest", "Pre-fault oracle")
    s.add_arrow("sch_val", "fault_inj", "Valid stream")
    s.add_arrow("fault_inj", "kin_prod", "Faulted stream")
    s.add_arrow("ev_gen", "ddb", "SK snapshots")
    s.add_arrow("kin_prod", "kinesis", "PutRecords")
    s.add_arrow(
        "kinesis",
        "kin_cons",
        "GetRecords",
        waypoints=[(1130, 502), (160, 502)],
    )
    s.add_arrow("kin_cons", "dedup", "Events")
    s.add_arrow("dedup", "attr", "Unique")
    s.add_arrow("attr", "win_agg", "M1 windows")
    s.add_arrow("win_agg", "p_join", "Channel stats")
    s.add_arrow("p_join", "dq_val", "Part records")
    s.add_arrow("dedup", "quar", "Dupes")
    s.add_arrow("attr", "quar", "Overlaps/unmatched")
    s.add_arrow("win_agg", "quar", "Late >ts_exit")
    s.add_arrow("dq_val", "quar", "Quality flags", waypoints=[(1275, 690), (770, 690)])
    s.add_arrow("dq_val", "parq", "Valid rows")
    s.add_arrow("quar", "parq", "Fault rows")
    s.add_arrow("parq", "s3_lake", "PutObject")
    s.add_arrow(
        "parq",
        "manifest",
        "OBJ-2 clean evaluation",
        dashed=True,
        color="#0987A0",
        waypoints=[(1510, 770), (1510, 382), (700, 382)],
    )

    s.add_legend(
        40,
        890,
        [
            ("component", "Planned Component"),
            ("component_rec", "Recommended Component"),
            ("external", "External AWS Store"),
        ],
    )
    return s


def build_c4_components_agent() -> SceneBuilder:
    s = SceneBuilder("C4 Level 3b — Component Diagram: Local Investigation & AI Agent")
    s.add_title("Strict Separation: LLM Orchestration vs. Guarded as_of Data & Deterministic Scorer")

    s.add_box(
        "op",
        "Project Operator\n[Person]\nSubmits (run_id, as_of)",
        x=40,
        y=145,
        w=195,
        h=90,
        style="person",
    )

    s.add_boundary(
        "b_app",
        "Container: Local Investigation & AI Agent App [Python 3.12]",
        x=265,
        y=95,
        w=1105,
        h=840,
        style="boundary",
    )

    # Layer 4 (Verification & Reporting on Left)
    s.add_boundary(
        "b_l4",
        "4. Verification & Reporting Layer",
        x=285,
        y=130,
        w=295,
        h=375,
        style="boundary_sub",
    )
    s.add_box(
        "ev_ver",
        "Evidence ID Verifier\n[RECOMMENDED]\nCross-checks IDs vs. tool pool",
        x=305,
        y=170,
        w=255,
        h=85,
        style="component_rec",
    )
    s.add_box(
        "cl_val",
        "Typed Claim Validator\n[RECOMMENDED]\nOBSERVED/INFERRED/HYPOTHESIS\nBlocks causal proof claims",
        x=305,
        y=280,
        w=255,
        h=95,
        style="component_rec",
    )
    s.add_box(
        "rep_gen",
        "Report Generator\n[PLANNED]\nFixed-section JSON + MD",
        x=305,
        y=400,
        w=255,
        h=85,
        style="component",
    )

    # Layer 1 (LLM Orchestration on Top-Right)
    s.add_boundary(
        "b_l1",
        "1. LLM Orchestration & Tool Guard Layer (Zero SQL / Math)",
        x=615,
        y=130,
        w=735,
        h=245,
        style="boundary_sub",
    )
    s.add_box(
        "orch",
        "Agent Orchestration Loop\n[PLANNED / REC]\nDrives Converse turns & verification",
        x=820,
        y=168,
        w=290,
        h=85,
        style="component_rec",
    )
    s.add_box(
        "reg",
        "Tool Registry\n[PLANNED]\n6 parameterized tools",
        x=635,
        y=275,
        w=185,
        h=85,
        style="component",
    )
    s.add_box(
        "val",
        "Server-Side Input Validation\n[RECOMMENDED • Pydantic]\nChecks toolUse.input",
        x=845,
        y=275,
        w=225,
        h=85,
        style="component_rec",
    )
    s.add_box(
        "adapter",
        "Bedrock Converse Adapter\n[RECOMMENDED]\nboto3 converse() (no AgentCore)",
        x=1095,
        y=275,
        w=235,
        h=85,
        style="component_rec",
    )

    # Layer 2 (Guarded Data Access below Layer 1)
    s.add_boundary(
        "b_l2",
        "2. Guarded Data Access & as_of Temporal Layer",
        x=615,
        y=400,
        w=735,
        h=255,
        style="boundary_sub",
    )
    s.add_box(
        "asof",
        "as_of Filtering Layer\n[RECOMMENDED]\nevent_ts<=as_of, ingest_ts<=as_of,\nts_enter<=as_of (null ts_exit>as_of), SK<=as_of",
        x=685,
        y=435,
        w=520,
        h=85,
        style="component_rec",
    )
    s.add_box(
        "ev_ret",
        "Evidence Retrieval\n[PLANNED]\ndocs/ lookup + evidence_ids",
        x=635,
        y=545,
        w=215,
        h=90,
        style="component",
    )
    s.add_box(
        "ath_t",
        "Athena Query Tools\n[PLANNED / REC]\nParameterized SQL templates",
        x=870,
        y=545,
        w=220,
        h=90,
        style="component_rec",
    )
    s.add_box(
        "ddb_if",
        "DynamoDB Request Interface\n[PLANNED / REC]\nSK<=as_of & status='PROPOSED'",
        x=1110,
        y=545,
        w=220,
        h=90,
        style="component_rec",
    )

    # Layer 3 (Deterministic Statistical & Ranking Engine at Bottom)
    s.add_boundary(
        "b_l3",
        "3. Deterministic Statistical & Ranking Engine (Zero LLM Math)",
        x=285,
        y=675,
        w=1065,
        h=240,
        style="boundary_sub",
    )
    s.add_box(
        "logreg",
        "Deterministic LogReg Scorer\n[RECOMMENDED • statsmodels]\nimage_key-clustered SEs, 95% CI,\nBonferroni k=3, N>=200 guard",
        x=310,
        y=715,
        w=275,
        h=110,
        style="component_rec",
    )
    s.add_box(
        "cusum",
        "CUSUM Detector\n[RECOMMENDED • numpy]\nFrozen (p0, k, h) calibrated\non S8 dev seeds (<2% FPR)",
        x=640,
        y=715,
        w=265,
        h=110,
        style="component_rec",
    )
    s.add_box(
        "rank",
        "Hypothesis Ranking Engine\n[RECOMMENDED]\nRanks batch, sensors, distractor,\nfaults & normal variation",
        x=975,
        y=715,
        w=330,
        h=110,
        style="component_rec",
    )

    # External AWS Services on Right
    s.add_box(
        "bedrock",
        "Amazon Bedrock Runtime\n[External AWS]\nConverse API",
        x=1405,
        y=275,
        w=225,
        h=85,
        style="external",
    )
    s.add_box(
        "athena",
        "Amazon Athena\n[External AWS]\n1 GB scan limit",
        x=1405,
        y=420,
        w=225,
        h=85,
        style="external",
    )
    s.add_box(
        "ddb",
        "Amazon DynamoDB\n[External AWS]\nSnapshots & PROPOSED",
        x=1405,
        y=545,
        w=225,
        h=85,
        style="external",
        is_db=True,
    )
    s.add_box(
        "s3_docs",
        "Amazon S3: docs/\n[External AWS]\n1-2p synthetic manual",
        x=1405,
        y=670,
        w=225,
        h=85,
        style="external",
        is_db=True,
    )

    s.add_arrow("op", "orch", "Investigation", waypoints=[(135, 112), (965, 112)])
    s.add_arrow("orch", "reg", "Schemas")
    s.add_arrow("orch", "val", "toolUse.input")
    s.add_arrow("orch", "adapter", "toolConfig")
    s.add_arrow("adapter", "bedrock", "converse()")
    s.add_arrow("val", "asof", "Validated args")
    s.add_arrow("asof", "ev_ret", "Tag IDs")
    s.add_arrow("asof", "ath_t", "Clamped params")
    s.add_arrow("asof", "ddb_if", "SK<=as_of")
    s.add_arrow(
        "ath_t",
        "athena",
        "Parameterized SQL",
        waypoints=[(1080, 528), (1285, 528), (1285, 462)],
    )
    s.add_arrow("ddb_if", "ddb", "Query / PutItem")
    s.add_arrow(
        "ev_ret",
        "s3_docs",
        "GetObject",
        waypoints=[(745, 660), (1380, 660)],
    )
    s.add_arrow(
        "ev_ret",
        "logreg",
        "Part records",
        waypoints=[(610, 590), (610, 700), (447, 700)],
    )
    s.add_arrow("ev_ret", "cusum", "Defect series")
    s.add_arrow("logreg", "rank", "CIs & caveats", waypoints=[(447, 865), (1140, 865)])
    s.add_arrow("cusum", "rank", "Shift date")
    s.add_arrow(
        "rank",
        "orch",
        "Ranked claims",
        waypoints=[(1140, 665), (598, 665), (598, 258), (875, 258)],
    )
    s.add_arrow("orch", "ev_ver", "Draft + pool")
    s.add_arrow("ev_ver", "cl_val", "Checked IDs")
    s.add_arrow("cl_val", "rep_gen", "Typed claims")
    s.add_arrow("rep_gen", "op", "Evidence Report", waypoints=[(135, 442)])

    s.add_legend(
        40,
        960,
        [
            ("component", "Planned Component"),
            ("component_rec", "Recommended Component"),
            ("external", "External AWS Service"),
        ],
    )
    return s


def build_c4_deployment() -> SceneBuilder:
    s = SceneBuilder("C4 Deployment — Developer Laptop, Kaggle GPU & AWS (us-east-1)")
    s.add_title("Physical/Cloud Hosts, Ephemeral Jobs vs. Persistent Resources (Zero Invented VPC/Lambda/EC2)")

    # Kaggle Node (Side-by-side dataset and artifacts to eliminate crossing)
    s.add_boundary(
        "n_kag",
        "Kaggle Environment [Zero AWS Creds; Colab Optional]",
        x=40,
        y=95,
        w=395,
        h=305,
        style="boundary_ext",
        dashed=False,
    )
    s.add_box(
        "k_nb",
        "Kaggle GPU Notebook Session\n[EPHEMERAL SESSION]\nPyTorch + ResNet18 + Dihedral pHash",
        x=60,
        y=140,
        w=355,
        h=90,
        style="recommended",
    )
    s.add_box(
        "k_ds",
        "Casting Dataset\n[PERSISTENT EXT]\n300x300 (6,633 / 715)",
        x=60,
        y=265,
        w=165,
        h=110,
        style="external",
        is_db=True,
    )
    s.add_box(
        "k_art",
        "Exported Artifacts\n[EPHEMERAL]\nmodel.tar.gz, metrics",
        x=245,
        y=265,
        w=170,
        h=110,
        style="planned",
        is_db=True,
    )

    # Developer Laptop Node (5 aligned containers in one clean row)
    s.add_boundary(
        "n_lap",
        "Local Workstation — Linux (x86_64) [Python 3.12 uv .venv + AWS CLI/SSO]",
        x=465,
        y=95,
        w=1285,
        h=305,
        style="boundary",
        dashed=False,
    )
    s.add_box(
        "l_stg",
        "Local Staging & Manifests\n[Local Filesystem]\nmodel.tar.gz + Clean Oracle",
        x=485,
        y=165,
        w=225,
        h=130,
        style="recommended",
        is_db=True,
    )
    s.add_box(
        "l_ops",
        "Ops & Governance CLI\n[IMPLEMENTED scaffold]\n[PLANNED] p0_* & teardown\n[TOOL] doc2md",
        x=735,
        y=165,
        w=230,
        h=130,
        style="implemented",
    )
    s.add_box(
        "l_sim",
        "Local Simulator & Producer\n[PLANNED / REC]\nOn-demand S1/S8 + PutRecords",
        x=990,
        y=165,
        w=235,
        h=130,
        style="recommended",
    )
    s.add_box(
        "l_cons",
        "Python Consumer & Pandas\n[RECOMMENDED]\nOn-demand join + Parquet",
        x=1250,
        y=165,
        w=225,
        h=130,
        style="recommended",
    )
    s.add_box(
        "l_agent",
        "Local Bedrock Agent & Scorer\n[PLANNED / REC]\nConverse + LogReg/CUSUM",
        x=1500,
        y=165,
        w=230,
        h=130,
        style="recommended",
    )

    # AWS Account Node
    s.add_boundary(
        "n_aws",
        "AWS Account — us-east-1 [IAM Least-Privilege, Default VPC (No NAT GW), $40 Budget Alarm (8-24h Lag)]",
        x=40,
        y=455,
        w=1755,
        h=410,
        style="boundary_aws",
        dashed=False,
    )
    s.add_boundary(
        "n_eph",
        "Ephemeral Jobs & Teardown-Gated Streaming Resources",
        x=440,
        y=495,
        w=1170,
        h=135,
        style="boundary_sub",
    )
    s.add_box(
        "a_sm",
        "SageMaker Batch Transform\n[EPHEMERAL JOB]\nml.m5.large • Auto-terminates ($0 idle)",
        x=470,
        y=535,
        w=340,
        h=80,
        style="recommended",
    )
    s.add_box(
        "a_kin",
        "Amazon Kinesis Data Streams\n[TEARDOWN-GATED]\n1 Shard ($0.015/hr) • Delete on stop",
        x=880,
        y=535,
        w=330,
        h=80,
        style="planned",
    )
    s.add_box(
        "a_flk",
        "Managed Apache Flink\n[OPTIONAL EPHEMERAL]\n60-min spike ($0.22/hr) • Delete on stop",
        x=1255,
        y=535,
        w=335,
        h=80,
        style="optional",
        dashed=True,
    )

    s.add_boundary(
        "n_per",
        "Persistent, Metadata & Serverless Pay-Per-Use Resources",
        x=440,
        y=665,
        w=1335,
        h=175,
        style="boundary_sub",
    )
    s.add_box(
        "a_s3",
        "Amazon S3 Bucket\n[PERSISTENT • Private SSE-S3]\n7 prefixes, 7-day scratch lifecycle",
        x=460,
        y=710,
        w=260,
        h=105,
        style="planned",
        is_db=True,
    )
    s.add_box(
        "a_ath",
        "Amazon Athena Workgroup\n[SERVERLESS ON-DEMAND]\nEnforced 1 GB scan cutoff",
        x=745,
        y=710,
        w=240,
        h=105,
        style="recommended",
    )
    s.add_box(
        "a_glue",
        "AWS Glue Data Catalog\n[PERSISTENT METADATA]\nAthena DDL + Partition Proj.",
        x=1010,
        y=710,
        w=225,
        h=105,
        style="recommended",
        is_db=True,
    )
    s.add_box(
        "a_ddb",
        "Amazon DynamoDB Table\n[PERSISTENT SERVERLESS]\nOn-Demand • SK & PROPOSED",
        x=1260,
        y=710,
        w=220,
        h=105,
        style="recommended",
        is_db=True,
    )
    s.add_box(
        "a_bed",
        "Amazon Bedrock Runtime\n[MANAGED SERVERLESS API]\nConverse (us.anthropic.claude-*)",
        x=1500,
        y=710,
        w=215,
        h=105,
        style="recommended",
    )

    s.add_arrow("k_nb", "k_ds", "Reads")
    s.add_arrow("k_nb", "k_art", "Exports")
    s.add_arrow("k_art", "l_stg", "Manual download", waypoints=[(445, 320), (445, 230)])
    s.add_arrow("l_stg", "l_ops", "Staged")
    s.add_arrow("l_ops", "a_sm", "Starts 1x job", waypoints=[(775, 425), (640, 425)])
    s.add_arrow("l_ops", "a_s3", "Uploads", waypoints=[(735, 365), (415, 365), (415, 760)])
    s.add_arrow(
        "l_ops",
        "n_eph",
        "Teardown check",
        dashed=True,
        color="#B7791F",
        waypoints=[(845, 425)],
    )
    s.add_arrow("a_sm", "a_s3", "715 scores")
    s.add_arrow(
        "a_s3",
        "l_sim",
        "Cached scores",
        waypoints=[(640, 650), (835, 650), (835, 425), (1055, 425)],
    )
    s.add_arrow("l_sim", "l_stg", "Oracle manifest", waypoints=[(1095, 340), (595, 340)])
    s.add_arrow("l_sim", "a_kin", "PutRecords")
    s.add_arrow(
        "l_sim",
        "a_ddb",
        "SK snapshots",
        waypoints=[(1232, 425), (1232, 645), (1340, 645)],
    )
    s.add_arrow("a_kin", "l_cons", "GetRecords", waypoints=[(1165, 430), (1325, 430)])
    s.add_arrow(
        "l_cons",
        "a_s3",
        "Parquet",
        waypoints=[(1235, 425), (850, 425), (850, 640), (610, 640)],
    )
    s.add_arrow("a_kin", "a_flk", "OPTIONAL", dashed=True, color="#B7791F")
    s.add_arrow(
        "a_flk",
        "a_s3",
        "OPTIONAL",
        dashed=True,
        color="#B7791F",
        waypoints=[(1220, 648), (625, 648)],
    )
    s.add_arrow("a_glue", "a_ath", "Schemas")
    s.add_arrow("a_s3", "a_ath", "Parquet")
    s.add_arrow(
        "l_agent",
        "a_ath",
        "as_of SQL",
        waypoints=[(1625, 425), (1625, 655), (875, 655)],
    )
    s.add_arrow(
        "l_agent",
        "a_ddb",
        "PROPOSED",
        waypoints=[(1645, 425), (1645, 642), (1385, 642)],
    )
    s.add_arrow(
        "l_agent",
        "a_bed",
        "Converse",
        waypoints=[(1670, 425), (1670, 670)],
    )

    s.add_legend(
        40,
        895,
        [
            ("implemented", "Implemented (Scaffold)"),
            ("planned", "Planned / Teardown"),
            ("recommended", "Recommended"),
            ("optional", "Optional Ephemeral"),
            ("external", "External Dataset"),
        ],
    )
    return s


def generate_all(out_dir: Path) -> list[Path]:
    """Generate all 5 C4 .excalidraw.md diagrams in out_dir."""
    out_dir.mkdir(parents=True, exist_ok=True)
    builders = {
        "c4-context.excalidraw.md": build_c4_context,
        "c4-container.excalidraw.md": build_c4_container,
        "c4-components-data-processing.excalidraw.md": build_c4_components_data,
        "c4-components-ai-agent.excalidraw.md": build_c4_components_agent,
        "c4-deployment.excalidraw.md": build_c4_deployment,
    }
    written: list[Path] = []
    for filename, fn in builders.items():
        path = out_dir / filename
        path.write_text(fn().render_markdown(), encoding="utf-8")
        written.append(path)
    return written


def main() -> int:
    for path in generate_all(Path("docs/architecture/c4/diagrams")):
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
