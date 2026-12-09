"""Offline tests for doc2md CLI/conversion and excalidraw_c4 C4 verification."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from aws_capstone_project.tools.doc2md import convert_file, main as doc2md_main

REPO_ROOT = Path(__file__).resolve().parents[1]
C4_FILENAMES = (
    "c4-context.excalidraw.md",
    "c4-container.excalidraw.md",
    "c4-components-data-processing.excalidraw.md",
    "c4-components-ai-agent.excalidraw.md",
    "c4-deployment.excalidraw.md",
)


def test_c4_excalidraw_diagrams_present_and_nonempty() -> None:
    diagrams_dir = REPO_ROOT / "docs" / "architecture" / "c4" / "diagrams"
    for fname in C4_FILENAMES:
        p = diagrams_dir / fname
        assert p.is_file(), f"Missing C4 diagram: {p}"
        txt = p.read_text(encoding="utf-8")
        assert "excalidraw-plugin: parsed" in txt
        assert "compressed-json" in txt


def test_doc2md_pdf_mock_and_missing_group_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake_pdf = tmp_path / "sample_spec.pdf"
    fake_pdf.write_bytes(b"%PDF-1.4\n%fake\n")

    # 1) When pymupdf4llm is unavailable, raise clear RuntimeError / exit 1
    monkeypatch.setitem(sys.modules, "pymupdf4llm", None)
    assert doc2md_main([str(fake_pdf), "-o", str(tmp_path / "out")]) == 1

    # 2) When pymupdf4llm is available, convert_file writes YAML frontmatter + markdown
    monkeypatch.setitem(
        sys.modules,
        "pymupdf4llm",
        SimpleNamespace(to_markdown=lambda path: "# Converted Title\n\nBody text.\n"),
    )
    out_dir = tmp_path / "md_out"
    rc = doc2md_main([str(fake_pdf), "-o", str(out_dir)])
    assert rc == 0
    out_md = out_dir / "sample_spec.md"
    assert out_md.is_file()
    content = out_md.read_text(encoding="utf-8")
    assert 'source_file: "sample_spec.pdf"' in content
    assert 'source_format: "pdf"' in content
    assert "# Converted Title" in content

    # Overwrite protection
    with pytest.raises(FileExistsError):
        convert_file(fake_pdf, output_dir=out_dir, overwrite=False)


def test_doc2md_docx_conversion_with_pandoc_if_available(tmp_path: Path) -> None:
    pandoc_bin = shutil.which("pandoc")
    if not pandoc_bin:
        pytest.skip("pandoc not available on PATH")

    src_md = tmp_path / "source.md"
    src_md.write_text("# Equipment Note\n\nSpindle nominal temp 65 C.\n", encoding="utf-8")
    docx_path = tmp_path / "equipment_note.docx"
    subprocess.run([pandoc_bin, str(src_md), "-o", str(docx_path)], check=True)

    out_dir = tmp_path / "converted"
    rc = doc2md_main([str(docx_path), "-o", str(out_dir)])
    assert rc == 0
    converted_md = out_dir / "equipment_note.md"
    assert converted_md.is_file()
    txt = converted_md.read_text(encoding="utf-8")
    assert 'source_format: "docx"' in txt
    assert "Equipment Note" in txt
