"""Unit tests for doc2md conversion utilities."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from aws_capstone_project.tools.doc2md import (
    build_frontmatter,
    convert_path,
    slugify_name,
)


class TestDoc2Md(unittest.TestCase):
    def test_slugify_name(self) -> None:
        self.assertEqual(
            slugify_name("R5- Project Documentation .pdf"[:-4]),
            "r5-project-documentation",
        )
        self.assertEqual(
            slugify_name("Computer-Vision-System-for-Sign-Language-Processing.pptx"),
            "computer-vision-system-for-sign-language-processing",
        )

    def test_build_frontmatter(self) -> None:
        fm = build_frontmatter("Test Doc", Path("Test Doc.pdf"), "pdf")
        self.assertIn('title: "Test Doc"', fm)
        self.assertIn('source_file: "Test Doc.pdf"', fm)
        self.assertIn('source_format: "pdf"', fm)
        self.assertIn("- reference", fm)

    def test_convert_path_disambiguates_same_stem(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src_dir = root / "src"
            out_dir = root / "out"
            src_dir.mkdir()
            (src_dir / "Proposal Template.docx").write_bytes(b"fake-docx")
            (src_dir / "Proposal Template.pdf").write_bytes(b"fake-pdf")

            with (
                patch(
                    "aws_capstone_project.tools.doc2md.convert_docx",
                    return_value="# DOCX Body\n",
                ),
                patch(
                    "aws_capstone_project.tools.doc2md.convert_pdf",
                    return_value="# PDF Body\n",
                ),
            ):
                results = convert_path(src_dir, out_dir, overwrite=True)

            names = sorted(p.name for p in results)
            self.assertEqual(
                names,
                ["proposal-template-docx.md", "proposal-template-pdf.md"],
            )


if __name__ == "__main__":
    unittest.main()
