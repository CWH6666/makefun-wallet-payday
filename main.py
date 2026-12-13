#!/usr/bin/env python3
"""Write the wallet's one honest line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Payday was yesterday and I'm already down to ¥37.40 and a metro card — "
    "¥2,800 rent, ¥612 groceries, and that ¥399 hotpot you called 'self-care' "
    "cleaned me out, so stop patting me like I'll refill."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"LINE must be 1..200 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE, encoding="utf-8", newline="")

    written = output_path.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError("Round-trip check failed: entry.txt does not match LINE")

    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
