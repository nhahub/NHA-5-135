"""Generate the 1-2 page maintenance & operations manual stored in S3 docs/."""

from __future__ import annotations

MAINTENANCE_MANUAL_SECTIONS: dict[str, str] = {
    "M1_MACHINING": (
        "Station M1 performs CNC finish machining on cast impellers (~2.0 s dwell, 0.5 s gap). "
        "Nominal limits: spindle_temp 58–66 C, feed_rate 115–125 mm/min, vibration 0.10–0.30 g."
    ),
    "MATERIAL_BATCHES": (
        "Incoming alloy lots (Batch_A, Batch_B) can differ in porosity and inclusion rates. "
        "Elevated defect rates with nominal M1 sensors point toward material batch shift, "
        "though confounding with parts_since_maintenance requires a controlled batch swap test."
    ),
    "ROUTINE_MAINTENANCE": (
        "Scheduled pre-run tool inspection and lubrication occurs before every production run. "
        "Routine maintenance is non-causal unless tool wear metrics cross alarm thresholds."
    ),
    "CAM1_INSPECTION": (
        "Station CAM1 captures 300x300 grayscale top-front impeller images scored as def_front or ok_front. "
        "Inspection scores are cached per image_key and joined strictly via part_id."
    ),
}


def render_manual_markdown() -> str:
    """Render the concise maintenance manual as Markdown for S3 docs/ upload."""
    lines = ["# Manufacturing Line M1 & CAM1 Maintenance Manual\n"]
    for section, body in MAINTENANCE_MANUAL_SECTIONS.items():
        lines.append(f"## {section}\n{body}\n")
    return "\n".join(lines)
