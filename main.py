#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy entry.

Renders one wordless comic illustration: a proud orange tabby sits
beside an overturned flowerpot, soil spilled everywhere, wearing the
look of a cat that did absolutely nothing.

The finished picture is stored next to this file as entry.png
(1024 x 1024, under 1 MiB). Running the program copies it, unchanged,
into the output directory: $MAKEFUN_OUTPUT_DIR when set, otherwise
./output/entry.png.
"""

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"

# Competition gate (RULES.txt): one square picture, 1024x1024, at most 1 MiB.
GATE_SIDE = 1024
GATE_MAX_BYTES = 1_048_576


def _check_png(path: Path) -> str | None:
    """Return an error string if path is not a gate-passing PNG, else None."""
    size = path.stat().st_size
    if size > GATE_MAX_BYTES:
        return f"picture is {size} bytes, over the 1 MiB gate"
    with path.open("rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        return "picture is not a PNG file"
    width, height = struct.unpack(">II", header[16:24])
    if width != GATE_SIDE or height != GATE_SIDE:
        return f"picture is {width}x{height}, the gate wants 1024x1024"
    return None


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing cat picture: {SOURCE}", flush=True)
        return 2
    if SOURCE.stat().st_size == 0:
        print(f"cat picture is empty: {SOURCE}", flush=True)
        return 2
    problem = _check_png(SOURCE)
    if problem is not None:
        print(f"cat picture fails the gate: {problem}", flush=True)
        return 2
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
