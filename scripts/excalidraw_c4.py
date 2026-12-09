"""Clean-room C4 Excalidraw scene generator and geometry validator."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

DEFAULT_DIAGRAMS_DIR = Path("docs/architecture/c4/diagrams")
C4_FILENAMES: tuple[str, ...] = (
    "c4-context.excalidraw.md",
    "c4-container.excalidraw.md",
    "c4-components-data-processing.excalidraw.md",
    "c4-components-ai-agent.excalidraw.md",
    "c4-deployment.excalidraw.md",
)

_LZ_KEY_STR = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="


def compress_to_base64(uncompressed: str) -> str:
    """Pure-Python Pieroxy LZ-String compressToBase64 compatible with Obsidian Excalidraw."""
    if uncompressed is None:
        return ""
    if uncompressed == "":
        return "Q==="
    res = _lz_compress(uncompressed, 6, lambda idx: _LZ_KEY_STR[idx])
    mod = len(res) % 4
    if mod == 1:
        return res + "==="
    if mod == 2:
        return res + "=="
    if mod == 3:
        return res + "="
    return res


def _lz_compress(uncompressed: str, bits_per_char: int, get_char_from_int: Any) -> str:
    context_dictionary: dict[str, int] = {}
    context_dictionary_to_create: dict[str, bool] = {}
    context_c = ""
    context_wc = ""
    context_w = ""
    context_enlarge_in = 2
    context_dict_size = 3
    context_num_bits = 2
    context_data: list[str] = []
    context_data_val = 0
    context_data_position = 0

    def write_bit(bit: int) -> None:
        nonlocal context_data_val, context_data_position
        context_data_val = (context_data_val << 1) | bit
        if context_data_position == bits_per_char - 1:
            context_data_position = 0
            context_data.append(get_char_from_int(context_data_val))
            context_data_val = 0
        else:
            context_data_position += 1

    def write_bits(num_bits: int, value: int) -> None:
        v = value
        for _ in range(num_bits):
            write_bit(v & 1)
            v >>= 1

    def write_char_code(code: int) -> None:
        if code < 256:
            write_bits(context_num_bits, 0)
            write_bits(8, code)
        else:
            write_bits(context_num_bits, 1)
            write_bits(16, code)

    def flush_w() -> None:
        nonlocal context_enlarge_in, context_dict_size, context_num_bits
        if context_w in context_dictionary_to_create:
            write_char_code(ord(context_w[0]))
            context_enlarge_in -= 1
            if context_enlarge_in == 0:
                context_enlarge_in = 2**context_num_bits
                context_num_bits += 1
            del context_dictionary_to_create[context_w]
        else:
            write_bits(context_num_bits, context_dictionary[context_w])
        context_enlarge_in -= 1
        if context_enlarge_in == 0:
            context_enlarge_in = 2**context_num_bits
            context_num_bits += 1

    for ch in uncompressed:
        context_c = ch
        if context_c not in context_dictionary:
            context_dictionary[context_c] = context_dict_size
            context_dict_size += 1
            context_dictionary_to_create[context_c] = True

        context_wc = context_w + context_c
        if context_wc in context_dictionary:
            context_w = context_wc
        else:
            flush_w()
            context_dictionary[context_wc] = context_dict_size
            context_dict_size += 1
            context_w = context_c

    if context_w != "":
        flush_w()

    write_bits(context_num_bits, 2)
    while True:
        context_data_val <<= 1
        if context_data_position == bits_per_char - 1:
            context_data.append(get_char_from_int(context_data_val))
            break
        context_data_position += 1

    return "".join(context_data)


def decompress_from_base64(input_str: str) -> str:
    """Pure-Python Pieroxy LZ-String decompressFromBase64."""
    if not input_str:
        return ""
    cleaned = "".join(input_str.split())
    rev = {c: i for i, c in enumerate(_LZ_KEY_STR)}
    dictionary: list[Any] = [0, 1, 2]
    enlarge_in = 4
    dict_size = 4
    num_bits = 3
    result: list[str] = []
    data_val = rev[cleaned[0]]
    data_position = 32
    data_index = 1

    def read_bits(n_bits: int) -> int:
        nonlocal data_val, data_position, data_index
        bits = 0
        maxpower = 2**n_bits
        power = 1
        while power != maxpower:
            resb = data_val & data_position
            data_position >>= 1
            if data_position == 0:
                data_position = 32
                data_val = rev[cleaned[data_index]]
                data_index += 1
            bits |= (1 if resb > 0 else 0) * power
            power <<= 1
        return bits

    next_val = read_bits(2)
    if next_val == 0:
        c = chr(read_bits(8))
    elif next_val == 1:
        c = chr(read_bits(16))
    elif next_val == 2:
        return ""
    else:
        raise ValueError("Invalid LZ-String header")

    dictionary.append(c)
    w = c
    result.append(c)

    while data_index <= len(cleaned):
        c_code = read_bits(num_bits)
        if c_code == 0:
            dictionary.append(chr(read_bits(8)))
            c_code = dict_size
            dict_size += 1
            enlarge_in -= 1
        elif c_code == 1:
            dictionary.append(chr(read_bits(16)))
            c_code = dict_size
            dict_size += 1
            enlarge_in -= 1
        elif c_code == 2:
            return "".join(result)

        if enlarge_in == 0:
            enlarge_in = 2**num_bits
            num_bits += 1

        if c_code < len(dictionary):
            entry = str(dictionary[c_code])
        elif c_code == dict_size:
            entry = w + w[0]
        else:
            raise ValueError("Corrupt LZ-String payload")

        result.append(entry)
        dictionary.append(w + entry[0])
        dict_size += 1
        enlarge_in -= 1
        w = entry

        if enlarge_in == 0:
            enlarge_in = 2**num_bits
            num_bits += 1

    return "".join(result)


def extract_excalidraw_scene(markdown_path: Path) -> dict[str, Any]:
    """Parse an Obsidian `.excalidraw.md` file into its Excalidraw JSON dict."""
    text = markdown_path.read_text(encoding="utf-8")
    compressed_match = re.search(r"```compressed-json\s*(.*?)\s*```", text, re.DOTALL)
    if compressed_match:
        decoded = decompress_from_base64(compressed_match.group(1))
        return json.loads(decoded)

    json_match = re.search(r"```json\s*(.*?)\s*```", text, re.DOTALL)
    if json_match:
        return json.loads(json_match.group(1))

    raise ValueError(f"No compressed-json or json Excalidraw block found in {markdown_path}")


def _measure_text_box(text: str, font_size: int) -> tuple[float, float]:
    lines = text.splitlines() or [""]
    max_chars = max(len(line) for line in lines)
    width = max(40.0, max_chars * font_size * 0.56)
    height = max(font_size * 1.25, len(lines) * font_size * 1.25)
    return width, height


@dataclass
class _NodeSpec:
    node_id: str
    title: str
    subtitle: str
    x: float
    y: float
    min_width: float = 220.0
    min_height: float = 90.0
    fill: str = "#e7f5ff"
    stroke: str = "#1971c2"
    stroke_style: str = "solid"
    font_size: int = 14
    group: str | None = None


@dataclass
class _BoundarySpec:
    boundary_id: str
    label: str
    members: tuple[str, ...]
    stroke: str = "#495057"
    fill: str = "transparent"
    padding: float = 28.0
    top_label_pad: float = 34.0


@dataclass
class _EdgeSpec:
    src: str
    dst: str
    label: str
    stroke: str = "#1e1e1e"
    dashed: bool = False
    corridor_y: float | None = None


def _build_scene_from_specs(
    title: str,
    nodes: list[_NodeSpec],
    boundaries: list[_BoundarySpec],
    edges: list[_EdgeSpec],
) -> tuple[dict[str, Any], list[tuple[str, str]]]:
    elements: list[dict[str, Any]] = []
    text_entries: list[tuple[str, str]] = []
    node_rects: dict[str, dict[str, Any]] = {}
    seed = 1000

    def next_seed() -> int:
        nonlocal seed
        seed += 17
        return seed

    # Title text element
    title_id = "title_001"
    tw, th = _measure_text_box(title, 20)
    elements.append(
        {
            "id": title_id,
            "type": "text",
            "x": 40.0,
            "y": 16.0,
            "width": tw,
            "height": th,
            "angle": 0,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 0,
            "opacity": 100,
            "groupIds": [],
            "roundness": None,
            "seed": next_seed(),
            "version": 1,
            "versionNonce": next_seed(),
            "isDeleted": False,
            "boundElements": None,
            "text": title,
            "fontSize": 20,
            "fontFamily": 1,
            "textAlign": "left",
            "verticalAlign": "top",
            "containerId": None,
            "originalText": title,
            "lineHeight": 1.25,
            "autoResize": True,
        }
    )
    text_entries.append((title_id, title))

    # Auto-fit nodes
    node_elements: list[dict[str, Any]] = []
    for node in nodes:
        full_text = f"{node.title}\n{node.subtitle}".strip()
        txt_w, txt_h = _measure_text_box(full_text, node.font_size)
        box_w = max(node.min_width, math.ceil(txt_w + 36.0))
        box_h = max(node.min_height, math.ceil(txt_h + 28.0))
        rect_id = f"rect_{node.node_id}"
        text_id = f"text_{node.node_id}"

        rect = {
            "id": rect_id,
            "type": "rectangle",
            "x": float(node.x),
            "y": float(node.y),
            "width": float(box_w),
            "height": float(box_h),
            "angle": 0,
            "strokeColor": node.stroke,
            "backgroundColor": node.fill,
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": node.stroke_style,
            "roughness": 0,
            "opacity": 100,
            "groupIds": [node.group] if node.group else [],
            "roundness": {"type": 3},
            "seed": next_seed(),
            "version": 1,
            "versionNonce": next_seed(),
            "isDeleted": False,
            "boundElements": [{"id": text_id, "type": "text"}],
        }
        node_rects[node.node_id] = rect
        node_elements.append(rect)

        txt_el = {
            "id": text_id,
            "type": "text",
            "x": float(node.x) + (box_w - txt_w) / 2.0,
            "y": float(node.y) + (box_h - txt_h) / 2.0,
            "width": float(txt_w),
            "height": float(txt_h),
            "angle": 0,
            "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": "solid",
            "roughness": 0,
            "opacity": 100,
            "groupIds": [node.group] if node.group else [],
            "roundness": None,
            "seed": next_seed(),
            "version": 1,
            "versionNonce": next_seed(),
            "isDeleted": False,
            "boundElements": None,
            "text": full_text,
            "fontSize": node.font_size,
            "fontFamily": 1,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": rect_id,
            "originalText": full_text,
            "lineHeight": 1.25,
            "autoResize": True,
        }
        node_elements.append(txt_el)
        text_entries.append((text_id, full_text))

    # Compute enclosing boundary rectangles behind nodes
    boundary_elements: list[dict[str, Any]] = []
    for bnd in boundaries:
        members = [node_rects[m] for m in bnd.members if m in node_rects]
        if not members:
            continue
        min_x = min(m["x"] for m in members) - bnd.padding
        min_y = min(m["y"] for m in members) - bnd.padding - bnd.top_label_pad
        max_x = max(m["x"] + m["width"] for m in members) + bnd.padding
        max_y = max(m["y"] + m["height"] for m in members) + bnd.padding
        b_rect_id = f"bnd_{bnd.boundary_id}"
        b_text_id = f"bnd_lbl_{bnd.boundary_id}"
        lw, lh = _measure_text_box(bnd.label, 14)

        boundary_elements.append(
            {
                "id": b_rect_id,
                "type": "rectangle",
                "x": float(min_x),
                "y": float(min_y),
                "width": float(max_x - min_x),
                "height": float(max_y - min_y),
                "angle": 0,
                "strokeColor": bnd.stroke,
                "backgroundColor": bnd.fill,
                "fillStyle": "solid",
                "strokeWidth": 2,
                "strokeStyle": "dashed",
                "roughness": 0,
                "opacity": 100,
                "groupIds": [],
                "roundness": {"type": 3},
                "seed": next_seed(),
                "version": 1,
                "versionNonce": next_seed(),
                "isDeleted": False,
                "boundElements": None,
            }
        )
        boundary_elements.append(
            {
                "id": b_text_id,
                "type": "text",
                "x": float(min_x + 12.0),
                "y": float(min_y + 8.0),
                "width": float(lw),
                "height": float(lh),
                "angle": 0,
                "strokeColor": bnd.stroke,
                "backgroundColor": "transparent",
                "fillStyle": "solid",
                "strokeWidth": 1,
                "strokeStyle": "solid",
                "roughness": 0,
                "opacity": 100,
                "groupIds": [],
                "roundness": None,
                "seed": next_seed(),
                "version": 1,
                "versionNonce": next_seed(),
                "isDeleted": False,
                "boundElements": None,
                "text": bnd.label,
                "fontSize": 14,
                "fontFamily": 1,
                "textAlign": "left",
                "verticalAlign": "top",
                "containerId": None,
                "originalText": bnd.label,
                "lineHeight": 1.25,
                "autoResize": True,
            }
        )
        text_entries.append((b_text_id, bnd.label))

    # Build multi-point non-crossing arrows
    edge_elements: list[dict[str, Any]] = []
    for idx, edge in enumerate(edges):
        src_r = node_rects[edge.src]
        dst_r = node_rects[edge.dst]
        sx = src_r["x"] + src_r["width"] / 2.0
        sy = src_r["y"] + src_r["height"] / 2.0
        dx = dst_r["x"] + dst_r["width"] / 2.0
        dy = dst_r["y"] + dst_r["height"] / 2.0

        # Anchor on box perimeter
        if abs(dx - sx) >= abs(dy - sy):
            if dx >= sx:
                p0x, p0y = src_r["x"] + src_r["width"], sy
                p1x, p1y = dst_r["x"], dy
            else:
                p0x, p0y = src_r["x"], sy
                p1x, p1y = dst_r["x"] + dst_r["width"], dy
        else:
            if dy >= sy:
                p0x, p0y = sx, src_r["y"] + src_r["height"]
                p1x, p1y = dx, dst_r["y"]
            else:
                p0x, p0y = sx, src_r["y"]
                p1x, p1y = dx, dst_r["y"] + dst_r["height"]

        rel_dx = p1x - p0x
        rel_dy = p1y - p0y
        if edge.corridor_y is not None:
            mid_y = edge.corridor_y - p0y
            points = [[0.0, 0.0], [0.0, mid_y], [rel_dx, mid_y], [rel_dx, rel_dy]]
        elif abs(rel_dx) > 40.0 and abs(rel_dy) > 40.0:
            points = [[0.0, 0.0], [rel_dx / 2.0, 0.0], [rel_dx / 2.0, rel_dy], [rel_dx, rel_dy]]
        else:
            points = [[0.0, 0.0], [rel_dx, rel_dy]]

        arrow_id = f"arrow_{idx:03d}"
        lbl_id = f"arrow_lbl_{idx:03d}"
        src_r["boundElements"].append({"id": arrow_id, "type": "arrow"})
        dst_r["boundElements"].append({"id": arrow_id, "type": "arrow"})

        xs = [pt[0] for pt in points]
        ys = [pt[1] for pt in points]
        arrow_el = {
            "id": arrow_id,
            "type": "arrow",
            "x": float(p0x),
            "y": float(p0y),
            "width": float(max(xs) - min(xs)) or 1.0,
            "height": float(max(ys) - min(ys)) or 1.0,
            "angle": 0,
            "strokeColor": edge.stroke,
            "backgroundColor": "transparent",
            "fillStyle": "solid",
            "strokeWidth": 2,
            "strokeStyle": "dashed" if edge.dashed else "solid",
            "roughness": 0,
            "opacity": 100,
            "groupIds": [],
            "roundness": {"type": 2},
            "seed": next_seed(),
            "version": 1,
            "versionNonce": next_seed(),
            "isDeleted": False,
            "boundElements": [{"id": lbl_id, "type": "text"}] if edge.label else None,
            "points": points,
            "lastCommittedPoint": None,
            "startBinding": {"elementId": src_r["id"], "focus": 0.0, "gap": 4},
            "endBinding": {"elementId": dst_r["id"], "focus": 0.0, "gap": 4},
            "startArrowhead": None,
            "endArrowhead": "arrow",
        }
        edge_elements.append(arrow_el)

        if edge.label:
            lw, lh = _measure_text_box(edge.label, 11)
            mid_pt = points[len(points) // 2]
            lbl_x = p0x + (points[0][0] + points[-1][0]) / 2.0 - lw / 2.0
            lbl_y = p0y + mid_pt[1] / 2.0 - lh / 2.0
            edge_elements.append(
                {
                    "id": lbl_id,
                    "type": "text",
                    "x": float(lbl_x),
                    "y": float(lbl_y),
                    "width": float(lw),
                    "height": float(lh),
                    "angle": 0,
                    "strokeColor": edge.stroke,
                    "backgroundColor": "transparent",
                    "fillStyle": "solid",
                    "strokeWidth": 1,
                    "strokeStyle": "solid",
                    "roughness": 0,
                    "opacity": 100,
                    "groupIds": [],
                    "roundness": None,
                    "seed": next_seed(),
                    "version": 1,
                    "versionNonce": next_seed(),
                    "isDeleted": False,
                    "boundElements": None,
                    "text": edge.label,
                    "fontSize": 11,
                    "fontFamily": 1,
                    "textAlign": "center",
                    "verticalAlign": "middle",
                    "containerId": arrow_id,
                    "originalText": edge.label,
                    "lineHeight": 1.25,
                    "autoResize": True,
                }
            )
            text_entries.append((lbl_id, edge.label))

    elements.extend(boundary_elements)
    elements.extend(node_elements)
    elements.extend(edge_elements)

    scene = {
        "type": "excalidraw",
        "version": 2,
        "source": "aws-capstone-project/tools/excalidraw_c4.py",
        "elements": elements,
        "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff"},
        "files": {},
    }
    return scene, text_entries


def _wrap_excalidraw_markdown(scene: dict[str, Any], text_entries: list[tuple[str, str]]) -> str:
    compressed = compress_to_base64(json.dumps(scene, separators=(",", ":")))
    wrapped_b64 = "\n\n".join(
        compressed[i : i + 256] for i in range(0, len(compressed), 256)
    )
    text_lines = "\n\n".join(
        f"{txt.replace(chr(10), ' ')} ^{tid}" for tid, txt in text_entries
    )
    return (
        "---\n"
        "excalidraw-plugin: parsed\n"
        "tags:\n"
        "  - excalidraw\n"
        "  - c4-architecture\n"
        "---\n"
        "==⚠ Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==\n\n"
        "# Excalidraw Data\n\n"
        "## Text Elements\n"
        f"{text_lines}\n\n"
        "%%\n"
        "## Drawing\n"
        "```compressed-json\n"
        f"{wrapped_b64}\n"
        "```\n"
        "%%\n"
    )


def _c4_context_scene() -> tuple[dict[str, Any], list[tuple[str, str]]]:
    nodes = [
        _NodeSpec(
            "operator",
            "Project Operator [Person]",
            "Runs Kaggle training, S1/S8 runs,\nas_of diagnosis & $0 teardown",
            60,
            110,
            fill="#fff3bf",
            stroke="#e67700",
        ),
        _NodeSpec(
            "system",
            "Manufacturing Defect & Causal System",
            "Links parts to ResNet18 scores, 10 Hz M1\nsensors, batches & typed evidence",
            440,
            110,
            fill="#d0ebff",
            stroke="#1971c2",
        ),
        _NodeSpec(
            "kaggle",
            "Kaggle GPU Notebook [External]",
            "300x300 Casting (6,633 / 715)\nZero AWS creds",
            60,
            340,
            fill="#f1f3f5",
            stroke="#495057",
        ),
        _NodeSpec(
            "aws",
            "AWS Cloud (us-east-1) [External]",
            "S3, SageMaker Batch Transform, Kinesis,\nGlue/Athena (1 GB), DDB, $40 Budget",
            440,
            340,
            fill="#f1f3f5",
            stroke="#495057",
        ),
        _NodeSpec(
            "bedrock",
            "Amazon Bedrock [External]",
            "Claude Haiku 4.5 / Sonnet 4.6\nConverse toolConfig only",
            860,
            340,
            fill="#f1f3f5",
            stroke="#495057",
        ),
    ]
    boundaries = [
        _BoundarySpec("sys_bnd", "System Boundary (Zero Real PLC Contact)", ("system",)),
    ]
    edges = [
        _EdgeSpec("operator", "system", "CLI Demo / Viewer / as_of"),
        _EdgeSpec("operator", "kaggle", "Train ResNet18 [HTTPS]"),
        _EdgeSpec("kaggle", "system", "model.tar.gz + 715 images"),
        _EdgeSpec("system", "aws", "TLS / IAM (~/.aws)"),
        _EdgeSpec("system", "bedrock", "Converse API (no SQL/math)"),
    ]
    return _build_scene_from_specs(
        "C4 Level 1 — System Context (Simulation Only)", nodes, boundaries, edges
    )


def _c4_container_scene() -> tuple[dict[str, Any], list[tuple[str, str]]]:
    nodes = [
        _NodeSpec(
            "nb",
            "Kaggle ResNet18 Notebook",
            "8-way dihedral pHash + F1 threshold",
            60,
            110,
            fill="#f3f0ff",
            stroke="#6741d9",
        ),
        _NodeSpec(
            "sim",
            "Local Simulator & Oracle",
            "S1/S8 1,000 parts @ 10 Hz + Manifest",
            400,
            110,
            fill="#d0ebff",
            stroke="#1971c2",
        ),
        _NodeSpec(
            "consumer",
            "Python Consumer + Pandas",
            "REV-01 dedup + REV-03 10s watermark",
            400,
            270,
            fill="#d0ebff",
            stroke="#1971c2",
        ),
        _NodeSpec(
            "agent",
            "Bedrock Converse Agent + Scorer",
            "LogReg (clustered SE) + CUSUM + Verifier",
            400,
            430,
            fill="#d0ebff",
            stroke="#1971c2",
        ),
        _NodeSpec(
            "viewer",
            "Rich CLI Demo & Streamlit Viewer",
            "P0-P8 walkthrough + D-16 dashboard",
            60,
            430,
            fill="#e6fcf5",
            stroke="#0ca678",
        ),
        _NodeSpec(
            "s3",
            "Amazon S3 (7 Prefixes)",
            "models/, images/, lake/, quarantine/, docs/",
            820,
            110,
            fill="#fff4e6",
            stroke="#d9480f",
        ),
        _NodeSpec(
            "kin",
            "Kinesis Data Stream (1 Shard)",
            "PutRecords ~750 rec/s",
            820,
            270,
            fill="#fff4e6",
            stroke="#d9480f",
        ),
        _NodeSpec(
            "ath",
            "Glue + Athena (1 GB Cap) & DDB",
            "Partition Projection + SNAP#/REQ# PROPOSED",
            820,
            430,
            fill="#fff4e6",
            stroke="#d9480f",
        ),
    ]
    boundaries = [
        _BoundarySpec("kaggle_b", "Kaggle (Zero AWS Creds)", ("nb",)),
        _BoundarySpec("local_b", "Local Workstation (uv Python 3.12)", ("sim", "consumer", "agent", "viewer")),
        _BoundarySpec("aws_b", "AWS us-east-1", ("s3", "kin", "ath")),
    ]
    edges = [
        _EdgeSpec("nb", "s3", "CLI upload", corridor_y=70.0),
        _EdgeSpec("sim", "kin", "PutRecords"),
        _EdgeSpec("kin", "consumer", "GetRecords"),
        _EdgeSpec("consumer", "s3", "Snappy Parquet"),
        _EdgeSpec("s3", "ath", "Partition Projection"),
        _EdgeSpec("ath", "agent", "as_of Tools"),
        _EdgeSpec("agent", "viewer", "Reports & KPIs"),
    ]
    return _build_scene_from_specs(
        "C4 Level 2 — Container & Trust Boundaries", nodes, boundaries, edges
    )


def _c4_components_data_scene() -> tuple[dict[str, Any], list[tuple[str, str]]]:
    nodes = [
        _NodeSpec("cache", "715 Prediction Cache", "453 def / 262 ok sampling", 60, 110),
        _NodeSpec("gen", "M1 + CAM1 Simulator", "10 Hz sensors + 0.5s idle", 360, 110),
        _NodeSpec("oracle", "Clean-Manifest Oracle", "Pre-fault JSONL (OBJ-2)", 680, 110),
        _NodeSpec("faults", "Fault Injector", "1% dupe, 1% late, 0.5% drop", 360, 270),
        _NodeSpec("prod", "Kinesis Producer", "<=500/call, ~750 rec/s", 680, 270),
        _NodeSpec("dedup", "REV-01 Deduplicator", "Keep earliest ingest_ts", 60, 440),
        _NodeSpec("join", "M1 Window Joiner", "ts_enter <= event_ts < ts_exit", 360, 440),
        _NodeSpec("wm", "REV-03 Option A Buffer", "10s watermark + quarantine/", 680, 440),
        _NodeSpec("parq", "Snappy Parquet Writer", "1 file/run_id (no run_id col)", 980, 440),
    ]
    boundaries = [
        _BoundarySpec("sim_b", "Simulator & Producer", ("cache", "gen", "oracle", "faults", "prod")),
        _BoundarySpec("cons_b", "Consumer & Pandas Join", ("dedup", "join", "wm", "parq")),
    ]
    edges = [
        _EdgeSpec("cache", "gen", "image_key + score"),
        _EdgeSpec("gen", "oracle", "pre-fault manifest"),
        _EdgeSpec("gen", "faults", "clean stream"),
        _EdgeSpec("faults", "prod", "chronological ingest_ts"),
        _EdgeSpec("prod", "dedup", "Kinesis / JSONL"),
        _EdgeSpec("dedup", "join", "deduped events"),
        _EdgeSpec("join", "wm", "attributed windows"),
        _EdgeSpec("wm", "parq", "lake/ & quarantine/"),
    ]
    return _build_scene_from_specs(
        "C4 Level 3a — Component: Data Processing", nodes, boundaries, edges
    )


def _c4_components_agent_scene() -> tuple[dict[str, Any], list[tuple[str, str]]]:
    nodes = [
        _NodeSpec("loop", "Bedrock Converse Loop", "Haiku 4.5 / Sonnet 4.6 + retry", 60, 110),
        _NodeSpec("guard", "Pydantic + as_of Guard", "6 typed tools (zero raw SQL)", 400, 110),
        _NodeSpec("scorer", "Deterministic Scorer", "Clustered LogReg + CUSUM", 760, 110),
        _NodeSpec("lake", "Athena / DuckDB Backend", "REV-02 as_of SQL + in-flight", 400, 290),
        _NodeSpec("ddb", "DynamoDB State Store", "SNAP# <= as_of & PROPOSED REQ#", 760, 290),
        _NodeSpec("ver", "Evidence & Claim Verifier", "evidence_id pool + typed claims", 400, 460),
        _NodeSpec("rpt", "Report Renderer", "Fixed JSON + Obsidian Markdown", 760, 460),
    ]
    boundaries = [
        _BoundarySpec("agent_b", "Guarded Causal AI Agent Boundary", ("loop", "guard", "scorer", "ver", "rpt")),
    ]
    edges = [
        _EdgeSpec("loop", "guard", "toolUse.input"),
        _EdgeSpec("guard", "lake", "parameterized as_of"),
        _EdgeSpec("guard", "ddb", "SK <= SNAP#<as_of>"),
        _EdgeSpec("guard", "scorer", "completed parts df"),
        _EdgeSpec("scorer", "loop", "ranked factors + CIs"),
        _EdgeSpec("loop", "ver", "draft claims"),
        _EdgeSpec("ver", "rpt", "verified output"),
    ]
    return _build_scene_from_specs(
        "C4 Level 3b — Component: AI Agent", nodes, boundaries, edges
    )


def _c4_deployment_scene() -> tuple[dict[str, Any], list[tuple[str, str]]]:
    nodes = [
        _NodeSpec("ws", "Local Linux Workstation", "uv Python 3.12 + ~/.aws profile", 60, 110),
        _NodeSpec("kg", "Kaggle GPU Worker", "PyTorch ResNet18 training", 60, 290),
        _NodeSpec("s3d", "S3 + Glue + Athena + DDB", "Persistent / serverless ($0 idle)", 440, 110),
        _NodeSpec("bed", "Amazon Bedrock + Budgets", "Pay-per-token + $40 monthly cap", 820, 110),
        _NodeSpec("eph", "Ephemeral Compute (Teardown)", "Batch Transform ml.m5.large + Kinesis", 440, 290),
        _NodeSpec("aud", "check_running_resources.py", "Verifies active_billable_count == 0", 820, 290),
    ]
    boundaries = [
        _BoundarySpec("aws_p", "AWS us-east-1 Persistent/Serverless", ("s3d", "bed")),
        _BoundarySpec("aws_e", "AWS us-east-1 Ephemeral / Audited", ("eph", "aud")),
    ]
    edges = [
        _EdgeSpec("kg", "s3d", "manual artifact export"),
        _EdgeSpec("ws", "s3d", "boto3 / Athena / DDB"),
        _EdgeSpec("ws", "eph", "PutRecords / Transform"),
        _EdgeSpec("ws", "bed", "Converse API"),
        _EdgeSpec("eph", "aud", "--teardown gate"),
    ]
    return _build_scene_from_specs(
        "C4 Deployment View — Local, Kaggle & AWS us-east-1", nodes, boundaries, edges
    )


_SCENE_BUILDERS = {
    "c4-context.excalidraw.md": _c4_context_scene,
    "c4-container.excalidraw.md": _c4_container_scene,
    "c4-components-data-processing.excalidraw.md": _c4_components_data_scene,
    "c4-components-ai-agent.excalidraw.md": _c4_components_agent_scene,
    "c4-deployment.excalidraw.md": _c4_deployment_scene,
}


def generate_c4_diagrams(output_dir: Path = DEFAULT_DIAGRAMS_DIR) -> list[Path]:
    """Generate all 5 C4 `.excalidraw.md` diagrams cleanly into `output_dir`."""
    output_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for filename, builder in _SCENE_BUILDERS.items():
        scene, text_entries = builder()
        content = _wrap_excalidraw_markdown(scene, text_entries)
        out_path = output_dir / filename
        out_path.write_text(content, encoding="utf-8")
        written.append(out_path)
    return written


def verify_c4_diagrams(diagrams_dir: Path = DEFAULT_DIAGRAMS_DIR) -> dict[str, Any]:
    """Verify all 5 C4 `.excalidraw.md` scenes without mutating any files."""
    results: list[dict[str, Any]] = []
    all_valid = True

    for filename in C4_FILENAMES:
        path = diagrams_dir / filename
        issues: list[str] = []
        element_count = 0

        if not path.exists():
            all_valid = False
            results.append(
                {
                    "file": str(path),
                    "valid": False,
                    "element_count": 0,
                    "issues": ["File missing"],
                }
            )
            continue

        try:
            scene = extract_excalidraw_scene(path)
            if scene.get("type") != "excalidraw":
                issues.append(f"Unexpected scene type: {scene.get('type')}")
            elements = [e for e in scene.get("elements", []) if not e.get("isDeleted", False)]
            element_count = len(elements)
            if element_count == 0:
                issues.append("Scene has zero active elements")

            by_id: dict[str, dict[str, Any]] = {}
            for el in elements:
                eid = el.get("id")
                if not eid:
                    issues.append("Element missing id")
                elif eid in by_id:
                    issues.append(f"Duplicate element id: {eid}")
                else:
                    by_id[eid] = el

            for el in elements:
                if el.get("type") == "text":
                    cid = el.get("containerId")
                    if cid and cid in by_id:
                        box = by_id[cid]
                        if box.get("type") == "rectangle":
                            if float(el.get("width", 0.0)) > float(box.get("width", 0.0)) + 2.0:
                                issues.append(
                                    f"Text '{el.get('id')}' width exceeds rectangle '{cid}'"
                                )
                            if float(el.get("height", 0.0)) > float(box.get("height", 0.0)) + 2.0:
                                issues.append(
                                    f"Text '{el.get('id')}' height exceeds rectangle '{cid}'"
                                )
        except Exception as exc:
            issues.append(str(exc))

        valid = len(issues) == 0
        if not valid:
            all_valid = False
        results.append(
            {
                "file": str(path),
                "valid": valid,
                "element_count": element_count,
                "issues": issues,
            }
        )

    return {
        "diagrams_dir": str(diagrams_dir),
        "all_valid": all_valid,
        "diagrams": results,
    }


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="excalidraw_c4",
        description="Generate or validate the 5 C4 .excalidraw.md architecture diagrams.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_DIAGRAMS_DIR,
        help="Directory containing C4 .excalidraw.md diagrams.",
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="Validate existing C4 diagrams without modifying files.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    if args.verify_only:
        report = verify_c4_diagrams(args.output_dir)
        print(json.dumps(report, indent=2))
        return 0 if report["all_valid"] else 1

    generate_c4_diagrams(args.output_dir)
    report = verify_c4_diagrams(args.output_dir)
    print(json.dumps(report, indent=2))
    return 0 if report["all_valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
