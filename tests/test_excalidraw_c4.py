"""Validation tests for generated Obsidian Excalidraw C4 diagrams."""

from __future__ import annotations

import json
import re
import tempfile
import unittest
from pathlib import Path

from aws_capstone_project.tools.excalidraw_c4 import generate_all


def _segment_intersects_rect(
    x1: float, y1: float, x2: float, y2: float, rect: dict[str, float]
) -> bool:
    """Return True if segment (x1,y1)->(x2,y2) passes inside rect interior."""
    rx1 = rect["x"] + 2.0
    ry1 = rect["y"] + 2.0
    rx2 = rect["x"] + rect["width"] - 2.0
    ry2 = rect["y"] + rect["height"] - 2.0
    if rx1 >= rx2 or ry1 >= ry2:
        return False
    steps = max(20, int(max(abs(x2 - x1), abs(y2 - y1)) / 8))
    for i in range(1, steps):
        t = i / steps
        px = x1 + (x2 - x1) * t
        py = y1 + (y2 - y1) * t
        if rx1 <= px <= rx2 and ry1 <= py <= ry2:
            return True
    return False


class TestExcalidrawC4(unittest.TestCase):
    def test_generated_scenes_match_schema_and_clean_geometry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            files = generate_all(Path(tmp))
            self.assertEqual(len(files), 5)

            for path in files:
                content = path.read_text(encoding="utf-8")
                self.assertIn("excalidraw-plugin: parsed", content)
                self.assertIn("# Excalidraw Data", content)
                self.assertIn("## Text Elements", content)
                self.assertIn("## Drawing", content)

                m = re.search(r"```json\n(.*?)\n```", content, re.DOTALL)
                self.assertIsNotNone(m, f"Missing JSON drawing block in {path.name}")
                scene = json.loads(m.group(1))
                self.assertEqual(scene["type"], "excalidraw")
                self.assertEqual(scene["version"], 2)

                elements = scene["elements"]
                by_id = {e["id"]: e for e in elements}

                for elem_id in by_id:
                    self.assertLessEqual(
                        len(elem_id), 8, f"ID {elem_id} exceeds 8 chars in {path.name}"
                    )

                te_start = content.index("## Text Elements")
                te_end = content.index("%%\n## Drawing")
                te_block = content[te_start:te_end]
                te_ids = set(re.findall(r"\^([A-Za-z0-9_-]{8})", te_block))

                text_elements = [e for e in elements if e["type"] == "text"]
                for te in text_elements:
                    self.assertIn(te["id"], te_ids)
                    if te["containerId"] is not None:
                        self.assertIn(te["containerId"], by_id)

                node_boxes = [
                    e
                    for e in elements
                    if e["type"] == "rectangle"
                    and any(b["type"] == "text" for b in e.get("boundElements", []))
                ]

                # 1. Zero node-to-node overlaps
                for i, a in enumerate(node_boxes):
                    for b in node_boxes[i + 1 :]:
                        overlaps = (
                            a["x"] < b["x"] + b["width"]
                            and a["x"] + a["width"] > b["x"]
                            and a["y"] < b["y"] + b["height"]
                            and a["y"] + a["height"] > b["y"]
                        )
                        self.assertFalse(
                            overlaps,
                            f"Boxes {a['id']} and {b['id']} overlap in {path.name}",
                        )

                # 2. Zero text overflows inside node boxes
                for nb in node_boxes:
                    for te in text_elements:
                        if te.get("containerId") == nb["id"]:
                            lines = te["text"].splitlines() or [te["text"]]
                            est_h = len(lines) * te["fontSize"] * 1.25 + 14
                            est_w = max(len(line) for line in lines) * te["fontSize"] * 0.54 + 14
                            self.assertGreaterEqual(
                                nb["height"],
                                est_h,
                                f"Box {nb['id']} too short ({nb['height']} < {est_h:.1f}) in {path.name}: {lines[0]!r}",
                            )
                            self.assertGreaterEqual(
                                nb["width"],
                                est_w,
                                f"Box {nb['id']} too narrow ({nb['width']} < {est_w:.1f}) in {path.name}: {lines[0]!r}",
                            )

                # 3. Zero arrow segments passing through unrelated node boxes
                for arrow in (e for e in elements if e["type"] == "arrow"):
                    sid = (
                        arrow["startBinding"]["elementId"]
                        if arrow.get("startBinding")
                        else None
                    )
                    eid = (
                        arrow["endBinding"]["elementId"]
                        if arrow.get("endBinding")
                        else None
                    )
                    if sid:
                        self.assertIn(sid, by_id)
                    if eid:
                        self.assertIn(eid, by_id)

                    pts = arrow["points"]
                    ax, ay = arrow["x"], arrow["y"]
                    for j in range(len(pts) - 1):
                        x1, y1 = ax + pts[j][0], ay + pts[j][1]
                        x2, y2 = ax + pts[j + 1][0], ay + pts[j + 1][1]
                        for nb in node_boxes:
                            if nb["id"] in (sid, eid):
                                continue
                            self.assertFalse(
                                _segment_intersects_rect(x1, y1, x2, y2, nb),
                                f"Arrow {arrow['id']} ({sid}->{eid}) passes through {nb['id']} in {path.name}",
                            )


                # 4. Zero node boxes extending outside enclosing boundaries
                bounds = [
                    e
                    for e in elements
                    if e["type"] == "rectangle"
                    and not any(b["type"] == "text" for b in e.get("boundElements", []))
                ]
                for nb in node_boxes:
                    for bd in bounds:
                        ix1 = max(nb["x"], bd["x"])
                        iy1 = max(nb["y"], bd["y"])
                        ix2 = min(nb["x"] + nb["width"], bd["x"] + bd["width"])
                        iy2 = min(nb["y"] + nb["height"], bd["y"] + bd["height"])
                        if ix1 < ix2 and iy1 < iy2:
                            inside = (
                                nb["x"] >= bd["x"]
                                and nb["y"] >= bd["y"] + 24
                                and nb["x"] + nb["width"] <= bd["x"] + bd["width"]
                                and nb["y"] + nb["height"] <= bd["y"] + bd["height"]
                            )
                            self.assertTrue(
                                inside,
                                f"Node {nb['id']} clips boundary {bd['id']} in {path.name}",
                            )


if __name__ == "__main__":
    unittest.main()
