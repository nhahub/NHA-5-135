"""P8 10-seed evaluation (OBJ-4) and metamorphic as_of invariance (OBJ-5) package."""

from __future__ import annotations

from aws_capstone_project.eval.runner import (
    main,
    run_obj5_metamorphic_test,
    run_ten_seed_evaluation,
)

__all__ = [
    "main",
    "run_obj5_metamorphic_test",
    "run_ten_seed_evaluation",
]
