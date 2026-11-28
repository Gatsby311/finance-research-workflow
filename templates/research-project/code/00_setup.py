"""Minimal reproducible project setup.

Copy this file into a project and extend it; it intentionally does not install
packages or access external data.
"""
from __future__ import annotations

import os
import random
from pathlib import Path

SEED = 42
PROJECT_ROOT = Path(__file__).resolve().parents[1]

random.seed(SEED)
os.environ["PYTHONHASHSEED"] = str(SEED)

for relative in (
    "data/raw",
    "data/clean",
    "results/tables",
    "results/figures",
    "results/diagnostics",
    "decisions",
):
    (PROJECT_ROOT / relative).mkdir(parents=True, exist_ok=True)

print(f"project_root={PROJECT_ROOT}")
print(f"seed={SEED}")
