#!/usr/bin/env python3
"""Write one short make.fun bounty entry, with no trailing newline."""

import os
import sys
from pathlib import Path

TEXT = "Force-pushed main Friday to delete the commit that said 'don't force-push main on Friday.' The message was good. I read it too late."


def output_dir() -> str:
    primary = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if primary:
        return primary
    fallback = os.environ.get("OUTPUT_DIR")
    if fallback:
        return fallback
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
