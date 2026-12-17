#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the finished 1024x1024 picture to /output/entry.png.
The picture (entry.png in this repo, JPEG-encoded as the gate allows
PNG or JPEG, well under the 1 MiB limit) shows a tiny flour-dusted
kitchen robot proudly hoisting a hilariously lopsided sourdough loaf.
Pure stdlib: no dependencies needed in the grading sandbox.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))


def main() -> None:
    data = SRC.read_bytes()
    assert len(data) <= 1_048_576, "image exceeds 1 MiB gate"
    assert data[:2] == b"\xff\xd8" or data[:8] == b"\x89PNG\r\n\x1a\n", "not PNG/JPEG"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
