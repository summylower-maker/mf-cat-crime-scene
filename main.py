#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy — the entry program.

The joke is a picture, not code: a proud orange tabby sits beside the
flowerpot it definitely did not knock over, soil everywhere, wearing
the face of a cat with nothing to hide. The picture itself is stored
next to this file as entry.png; this program only checks it against
the bounty gate and drops a copy into the output folder.
"""

import os, pathlib, struct

ROOT = pathlib.Path(__file__).parent
PICTURE = ROOT / "entry.png"

# The bounty gate: a square 1024 by 1024 picture, at most 1 MiB.
SIDE = 1024
LIMIT = 1_048_576


def picture_ok(blob):
    """True when blob is a gate-passing PNG of the right size."""
    # A real picture is never just a few bytes.
    if len(blob) < 10_000:
        return False
    if len(blob) > LIMIT:
        return False
    if blob[:8] != b"\x89PNG\r\n\x1a\n":
        return False
    w, h = struct.unpack(">II", blob[16:24])
    return (w, h) == (SIDE, SIDE)


def run():
    if not PICTURE.exists():
        print("no cat picture here:", PICTURE)
        return 2
    blob = PICTURE.read_bytes()
    if not blob:
        print("cat picture is empty:", PICTURE)
        return 2
    if not picture_ok(blob):
        print("cat picture misses the gate:", PICTURE)
        return 2
    target = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    target.mkdir(parents=True, exist_ok=True)
    dest = target / PICTURE.name
    dest.write_bytes(blob)
    print("wrote", dest, "with", len(blob), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
