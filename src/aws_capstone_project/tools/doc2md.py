"""Convert .pdf, .doc, and .docx documents into Obsidian-compatible Markdown."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path

SUPPORTED_EXTENSIONS = {".pdf", ".doc", ".docx"}


def _build_frontmatter(*, title: str, source_file: str, source_format: str) -> str:
    converted_at = datetime.now(tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    safe_title = title.replace('"', '\\"')
    return (
        "---\n"
        f'title: "{safe_title}"\n'
        f'source_file: "{source_file}"\n'
        f'source_format: "{source_format}"\n'
        f'converted_at: "{converted_at}"\n'
        "---\n\n"
    )


def _convert_pdf(src: Path) -> str:
    try:
        import pymupdf4llm  # type: ignore[import-not-found]
    except ImportError as exc:
        raise RuntimeError(
            "PDF conversion requires the optional 'docs' dependency group. "
            "Run: uv run --group docs doc2md <path>"
        ) from exc
    return str(pymupdf4llm.to_markdown(str(src)))


def _convert_docx_with_pandoc(docx_path: Path) -> str:
    pandoc_bin = shutil.which("pandoc")
    if not pandoc_bin:
        raise RuntimeError("DOC/DOCX conversion requires 'pandoc' on PATH.")
    proc = subprocess.run(
        [pandoc_bin, str(docx_path), "-t", "gfm", "--wrap=none"],
        check=True,
        capture_output=True,
        text=True,
    )
    return proc.stdout


def _convert_doc(doc_path: Path) -> str:
    soffice_bin = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice_bin:
        raise RuntimeError(
            "Legacy .doc conversion requires 'soffice' (LibreOffice) and 'pandoc' on PATH."
        )
    with tempfile.TemporaryDirectory() as tmp_dir:
        subprocess.run(
            [
                soffice_bin,
                "--headless",
                "--convert-to",
                "docx",
                "--outdir",
                tmp_dir,
                str(doc_path),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        converted = Path(tmp_dir) / f"{doc_path.stem}.docx"
        if not converted.exists():
            raise RuntimeError(f"LibreOffice failed to produce {converted.name} from {doc_path}")
        return _convert_docx_with_pandoc(converted)


def convert_file(
    src: Path,
    *,
    output_dir: Path | None = None,
    overwrite: bool = False,
) -> Path:
    """Convert a single PDF/DOC/DOCX file to Markdown with YAML frontmatter."""
    if not src.exists() or not src.is_file():
        raise FileNotFoundError(f"Input file not found: {src}")

    ext = src.suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported extension '{ext}'. Supported: {sorted(SUPPORTED_EXTENSIONS)}")

    dest_dir = output_dir if output_dir is not None else src.parent
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"{src.stem}.md"

    if dest.exists() and not overwrite:
        raise FileExistsError(
            f"Target Markdown file already exists: {dest}. Pass --overwrite to replace."
        )

    if ext == ".pdf":
        body = _convert_pdf(src)
    elif ext == ".docx":
        body = _convert_docx_with_pandoc(src)
    else:
        body = _convert_doc(src)

    frontmatter = _build_frontmatter(
        title=src.stem.replace("_", " ").replace("-", " "),
        source_file=src.name,
        source_format=ext.lstrip("."),
    )
    dest.write_text(frontmatter + body.lstrip(), encoding="utf-8")
    return dest


def convert_path(
    input_path: Path,
    *,
    output_dir: Path | None = None,
    overwrite: bool = False,
) -> list[Path]:
    """Convert a file or all supported files inside a directory."""
    if not input_path.exists():
        raise FileNotFoundError(f"Input path does not exist: {input_path}")

    if input_path.is_file():
        return [convert_file(input_path, output_dir=output_dir, overwrite=overwrite)]

    targets = sorted(
        p
        for p in input_path.rglob("*")
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS
    )
    outputs: list[Path] = []
    for target in targets:
        rel_parent = target.parent.relative_to(input_path)
        target_out = (output_dir / rel_parent) if output_dir is not None else target.parent
        outputs.append(convert_file(target, output_dir=target_out, overwrite=overwrite))
    return outputs


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="doc2md",
        description="Convert .pdf, .doc, or .docx files into Obsidian-ready Markdown.",
    )
    parser.add_argument("input_path", type=Path, help="Input file or directory.")
    parser.add_argument(
        "-o",
        "--output-dir",
        type=Path,
        default=None,
        help="Destination directory for .md files (defaults to input directory).",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing .md output files.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        written = convert_path(
            args.input_path,
            output_dir=args.output_dir,
            overwrite=args.overwrite,
        )
    except Exception as exc:
        print(f"doc2md error: {exc}", file=sys.stderr)
        return 1

    for path in written:
        print(f"Converted -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
