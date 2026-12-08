"""Convert PDF, DOC, and DOCX files into Obsidian-ready Markdown notes."""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import tempfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".doc"}


def slugify_name(name: str) -> str:
    """Normalize a filename stem or directory name into clean lowercase kebab-case."""
    cleaned = name.strip()
    if cleaned.lower().endswith(".pptx"):
        cleaned = cleaned[:-5]
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", cleaned).strip("-").lower()
    return cleaned or "document"


def build_frontmatter(title: str, source_path: Path, source_format: str) -> str:
    """Build Obsidian YAML frontmatter for a converted reference document."""
    safe_title = title.replace('"', '\\"')
    converted_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return (
        "---\n"
        f'title: "{safe_title}"\n'
        f'source_file: "{source_path.name}"\n'
        f'source_format: "{source_format}"\n'
        f'converted_at: "{converted_at}"\n'
        "tags:\n"
        "  - reference\n"
        "  - depi-capstone\n"
        "---\n\n"
    )


def _run_command(cmd: list[str]) -> str:
    """Run an external converter command and return stdout."""
    proc = subprocess.run(cmd, check=True, capture_output=True, text=True)
    return proc.stdout


def convert_pdf(src: Path) -> str:
    """Convert a PDF file to Markdown using pymupdf4llm with pdftotext fallback."""
    import pymupdf4llm  # type: ignore[import-not-found]

    md_text = pymupdf4llm.to_markdown(str(src), write_images=False)
    stripped_len = len(re.sub(r"\s+", "", md_text))
    if stripped_len >= 80:
        return md_text.strip() + "\n"

    # Fallback to pdftotext -layout for unusual encodings
    if shutil.which("pdftotext"):
        fallback = _run_command(["pdftotext", "-layout", str(src), "-"]).strip()
        if len(re.sub(r"\s+", "", fallback)) > stripped_len:
            return (
                "> [!note] Extracted via `pdftotext -layout` fallback\n\n"
                + fallback
                + "\n"
            )

    warning = (
        "> [!warning] Low Embedded Text Detected\n"
        "> This PDF appears to be image-based or slide-rendered with minimal "
        "embedded text. Inspect the original file if visual slide details are needed.\n\n"
    )
    return warning + (md_text.strip() or "_No extractable text found._") + "\n"


def convert_docx(src: Path) -> str:
    """Convert a DOCX file to GitHub-Flavored Markdown via pandoc."""
    if not shutil.which("pandoc"):
        raise RuntimeError("pandoc is required to convert .docx files")
    return _run_command(
        ["pandoc", "-f", "docx", "-t", "gfm", "--wrap=none", str(src)]
    ).strip() + "\n"


def convert_doc(src: Path) -> str:
    """Convert a legacy binary .doc file via LibreOffice headless -> pandoc."""
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        raise RuntimeError("libreoffice/soffice is required to convert .doc files")
    with tempfile.TemporaryDirectory() as tmpdir:
        _run_command(
            [soffice, "--headless", "--convert-to", "docx", "--outdir", tmpdir, str(src)]
        )
        converted_docx = Path(tmpdir) / f"{src.stem}.docx"
        if not converted_docx.exists():
            raise RuntimeError(f"LibreOffice did not produce {converted_docx}")
        return convert_docx(converted_docx)


def convert_file(
    src: Path,
    out_dir: Path,
    overwrite: bool = False,
    disambiguate_ext: bool = False,
) -> Path:
    """Convert a single PDF/DOC/DOCX file into an Obsidian-ready Markdown file."""
    ext = src.suffix.lower()
    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported extension '{ext}' for {src}")

    slug = slugify_name(src.stem)
    if disambiguate_ext:
        slug = f"{slug}-{ext.lstrip('.')}"
    dest = out_dir / f"{slug}.md"

    if dest.exists() and not overwrite:
        return dest

    out_dir.mkdir(parents=True, exist_ok=True)
    if ext == ".pdf":
        body = convert_pdf(src)
    elif ext == ".docx":
        body = convert_docx(src)
    else:
        body = convert_doc(src)

    title = src.stem.strip()
    if title.lower().endswith(".pptx"):
        title = title[:-5].strip()
    if disambiguate_ext:
        title = f"{title} ({ext.lstrip('.').upper()})"

    content = build_frontmatter(title, src, ext.lstrip(".")) + body
    dest.write_text(content, encoding="utf-8")
    return dest


def convert_path(
    input_path: Path,
    out_dir: Path,
    overwrite: bool = False,
) -> list[Path]:
    """Convert a single file or recursively convert supported files in a directory."""
    if input_path.is_file():
        return [convert_file(input_path, out_dir, overwrite=overwrite)]

    if not input_path.is_dir():
        raise FileNotFoundError(f"Input path does not exist: {input_path}")

    sources = sorted(
        p
        for p in input_path.rglob("*")
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS
    )
    # Detect same-directory, same-slug collisions (e.g., Proposal Template.docx vs .pdf)
    slug_counts = Counter(
        (p.parent.relative_to(input_path), slugify_name(p.stem)) for p in sources
    )

    outputs: list[Path] = []
    for src in sources:
        rel_parent = src.parent.relative_to(input_path)
        slug_parts = [slugify_name(part) for part in rel_parent.parts]
        target_dir = out_dir.joinpath(*slug_parts) if slug_parts else out_dir
        needs_ext = slug_counts[(rel_parent, slugify_name(src.stem))] > 1
        outputs.append(
            convert_file(
                src,
                target_dir,
                overwrite=overwrite,
                disambiguate_ext=needs_ext,
            )
        )
    return outputs


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for converting PDF/DOC/DOCX documents to Obsidian Markdown."""
    parser = argparse.ArgumentParser(
        prog="doc2md",
        description="Convert PDF, DOC, and DOCX files into Obsidian-ready Markdown.",
    )
    parser.add_argument("input_path", type=Path, help="Source file or directory")
    parser.add_argument(
        "-o",
        "--output-dir",
        type=Path,
        default=Path("docs/references"),
        help="Destination directory (default: docs/references)",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing Markdown files",
    )
    args = parser.parse_args(argv)
    written = convert_path(args.input_path, args.output_dir, overwrite=args.overwrite)
    for path in written:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
