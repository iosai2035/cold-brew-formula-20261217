#!/usr/bin/env python3
"""Verify the cold brew entry against the competition contract."""

import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def read_output() -> str:
    for candidate in ("/output/entry.txt", os.path.join(HERE, "output", "entry.txt")):
        if os.path.exists(candidate):
            with open(candidate, encoding="utf-8") as fh:
                return fh.read()
    raise AssertionError("no entry.txt found in /output or ./output")


def main() -> int:
    proc = subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                          check=True, cwd=HERE, capture_output=True, text=True)
    raw = read_output()
    line = raw.strip()
    # What main.py prints must be exactly what it wrote.
    assert proc.stdout.strip() == line, "stdout and entry.txt disagree"
    assert raw.endswith("\n"), "entry should end with a newline"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, f"length {len(line)} outside 1-180"
    assert line.strip(), "entry must not be only whitespace"

    # Completeness: exact grams, grind cue, steep time, dilution, secret.
    coffee = re.search(r"(\d+)g coffee", line)
    water = re.search(r"(\d+)g cold water", line)
    assert coffee and water, "exact coffee and water grams required"
    assert "raw-sugar grind" in line, "grind cue missing"
    assert re.search(r"steep \d+h", line), "steep hours missing"
    assert "Dilute 1:1" in line, "dilution ratio missing"
    assert "Paper-filter" in line and "never squeeze" in line, "secret missing"

    # Ratio math: stated 1:5 must match the gram weights.
    assert "1:5" in line, "explicit concentrate ratio missing"
    assert int(water.group(1)) / int(coffee.group(1)) == 5, "ratio math wrong"

    # Ordered steps a beginner can follow top to bottom, nothing vague:
    # weigh -> stir/cover -> steep cold -> filter gently -> dilute.
    steps = ["100g coffee", "500g cold water", "Stir", "cover",
             "steep 16h in fridge", "Paper-filter", "never squeeze",
             "Dilute 1:1"]
    positions = [line.index(step) for step in steps]
    assert positions == sorted(positions), f"steps out of order: {steps}"

    print(f"PASS ({len(line)} chars): {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
