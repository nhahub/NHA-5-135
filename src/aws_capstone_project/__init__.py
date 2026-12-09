"""DEPI AWS Capstone — Linking Manufacturing Defects to Operating Conditions and Causal Evidence."""

from __future__ import annotations

import argparse
import importlib
import sys
from collections.abc import Sequence

__version__ = "0.1.0"

_SUBCOMMANDS: dict[str, tuple[str, str]] = {
    "bootstrap": (
        "aws_capstone_project.ops.p0_bootstrap",
        "Provision/dry-run P0 AWS infrastructure (S3, DDB, Glue, Athena, Budget, IAM).",
    ),
    "check-bedrock": (
        "aws_capstone_project.ops.p0_check_bedrock",
        "Verify Bedrock inference profiles and converse() availability.",
    ),
    "check-resources": (
        "aws_capstone_project.ops.check_running_resources",
        "Audit and optionally tear down active/billable AWS resources.",
    ),
    "deploy-ecs": (
        "aws_capstone_project.ops.deploy_ecs",
        "Build, push to ECR, and deploy the ECS Fargate + ALB Factorio viewer.",
    ),
    "batch-transform": (
        "aws_capstone_project.ml.batch_transform",
        "Upload model/test images and run SageMaker Batch Transform (ml.m5.large).",
    ),
    "eval": (
        "aws_capstone_project.eval.runner",
        "Execute 10-seed OBJ-4 evaluation and OBJ-5 metamorphic as_of suite.",
    ),
    "demo": (
        "aws_capstone_project.cli_demo",
        "Run single-command Rich CLI demo stepping through P0-P8 & OBJ-1..OBJ-6.",
    ),
    "viewer": (
        "aws_capstone_project.viewer.cli",
        "Launch the interactive Streamlit live production & system dashboard.",
    ),
    "doc2md": (
        "aws_capstone_project.tools.doc2md",
        "Convert PDF/DOC/DOCX documents into Obsidian-ready Markdown.",
    ),
}


def _build_parser() -> argparse.ArgumentParser:
    epilog_lines = ["Available subcommands:"]
    for name, (_, desc) in _SUBCOMMANDS.items():
        epilog_lines.append(f"  {name:<16} {desc}")
    parser = argparse.ArgumentParser(
        prog="aws-capstone-project",
        description=(
            "DEPI AWS Capstone CLI router for P0-P8 ops, ML, simulation, evaluation, "
            "demo, and documentation tools."
        ),
        epilog="\n".join(epilog_lines),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_argument(
        "command",
        nargs="?",
        choices=list(_SUBCOMMANDS.keys()),
        help="Subcommand to invoke.",
    )
    parser.add_argument(
        "args",
        nargs=argparse.REMAINDER,
        help="Arguments forwarded to the subcommand.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    raw_args = list(sys.argv[1:] if argv is None else argv)
    if not raw_args or raw_args[0] in {"-h", "--help"}:
        _build_parser().print_help()
        return 0
    if raw_args[0] == "--version":
        print(f"aws-capstone-project {__version__}")
        return 0

    cmd = raw_args[0]
    if cmd not in _SUBCOMMANDS:
        _build_parser().print_usage(sys.stderr)
        print(
            f"aws-capstone-project: error: unknown subcommand '{cmd}'. "
            f"Choose from: {', '.join(_SUBCOMMANDS)}",
            file=sys.stderr,
        )
        return 2

    module_path, _ = _SUBCOMMANDS[cmd]
    sub_args = raw_args[1:]
    try:
        module = importlib.import_module(module_path)
    except ModuleNotFoundError as exc:
        print(
            f"Subcommand '{cmd}' requires '{module_path}', which is not available yet ({exc}).",
            file=sys.stderr,
        )
        return 1

    entry = getattr(module, "main", None)
    if entry is None:
        print(f"Module '{module_path}' does not expose a main(argv) entrypoint.", file=sys.stderr)
        return 1

    result = entry(sub_args)
    return int(result) if isinstance(result, int) else 0


__all__ = ["__version__", "main"]
