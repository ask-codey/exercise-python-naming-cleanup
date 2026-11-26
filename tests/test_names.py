"""Runs the naming check and the program, the way you would from the terminal.
You don't need to change this file."""

import subprocess
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent


def test_ruff_finds_no_problems_with_the_n_naming_rules_on():
    # pyproject.toml turns on Ruff's N rules, so this is the same check as `ruff check` in the terminal.
    result = subprocess.run([sys.executable, "-m", "ruff", "check", ".", "--output-format", "concise"],
                            cwd=PROJECT, capture_output=True, text=True, check=False)
    assert result.returncode == 0, "Ruff still reports these:\n" + result.stdout


def test_main_py_still_prints_the_mornings_orders():
    result = subprocess.run([sys.executable, "main.py"], cwd=PROJECT, capture_output=True, text=True, check=False)
    assert result.returncode == 0, "main.py stopped with an error. Its last lines:\n" + result.stderr[-600:]
    assert result.stdout.splitlines() == [
        "Maya's order: $21.06, paid: True",
        "Jordan's order: $8.10, paid: False",
        "Can't take that order: Only 5 Cranberry scone left",
    ]
