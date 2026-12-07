#!/usr/bin/env python3
"""Write the one-line cat-name entry to the output directory."""

import os
from pathlib import Path

LINE = (
    "My cat is called WiFi because he only connects in one exact chair, "
    "usually at 3 a.m., and drops out when guests arrive."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write to a sibling temp file first, then rename, so a reader never
    # sees a half-written entry.
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_text(LINE + "\n", encoding="utf-8")
    os.replace(tmp, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
