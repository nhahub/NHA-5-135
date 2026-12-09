"""CLI launcher for the interactive Streamlit dashboard."""

from __future__ import annotations

import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    app_path = Path(__file__).resolve().with_name("app.py")
    cmd = [sys.executable, "-m", "streamlit", "run", str(app_path)]
    if args:
        cmd.append("--")
        cmd.extend(args)
    return int(subprocess.call(cmd))
