#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

make.fun entry for competition
u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.

The program holds a compact one-shot prompt formula as constants — five
slots (role, types, constraints, example, output) — and renders one worked
example prompt through it, printing the formula as exactly one line.
Deterministic: no input, no network, no clock, no randomness, so every
run prints the same line. Writes the line to /output/entry.txt and
prints it. The formula is original work, written for this entry.
"""

import os
from pathlib import Path

# --- The formula: five slots, one shot. ---
ROLE = "senior TypeScript engineer who ships strict, dependency-free code"
TYPES = "exact interfaces, no any, discriminated unions for every state"
CONSTRAINTS = "pure functions only, exhaustive switches, tsc --strict clean"
EXAMPLE = (
    "one concrete pair first, e.g. 'INV-1,2026-12-01,42.50' -> "
    "{ id: 'INV-1', date: '2026-12-01', total: 42.5 }, then the real task"
)
OUTPUT = "a single .ts file that compiles first try, zero errors"

# Worked example the formula is demonstrated on.
TASK = "turn a CSV of invoices into typed, validated records"


def formula_line() -> str:
    """Render the formula with its worked example as exactly one line."""
    return (
        f"ROLE: {ROLE}; TYPES: {TYPES}; CONSTRAINTS: {CONSTRAINTS}; "
        f"EXAMPLE: {EXAMPLE}; OUTPUT: {OUTPUT} — task: {TASK}; "
        f"one prompt, one shot, typed or it did not happen."
    )


def main() -> None:
    line = formula_line()
    # Determinism self-check: rendering twice must give the same line.
    assert formula_line() == line, "formula rendering is not deterministic"
    assert line.count("\n") == 0, "the line must be exactly one line"
    assert len(line) > 40, "the line is suspiciously short"
    # All five formula slots must survive in the rendered line.
    for slot in ("ROLE:", "TYPES:", "CONSTRAINTS:", "EXAMPLE:", "OUTPUT:"):
        assert slot in line, f"missing formula slot {slot}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
