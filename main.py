#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy — make.fun entry.

The gag, in reading order:
  1. A tall black cat sits statue-proud on a round rug, chin lifted,
     eyes half-lidded and looking innocently up and away.
  2. One front paw rests possessively on the overturned blue
     flowerpot, like a trophy it has never seen before.
  3. Soil, roots and a sprawled green plant spill across the rug,
     with small soil paw prints leading back to the cat.
  4. In the doorway, a tiny dog stares in horror — the only witness,
     whom the cat is completely ignoring.

No words anywhere: the denial is the joke.

This program is deliberately boring: offline, standard library only.
It copies the bundled entry.png to the output location the contest
gate expects and validates the file before declaring success.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576  # 1 MiB gate limit


def read_png_dimensions(path: Path) -> tuple[int, int]:
    """Return (width, height) from the PNG IHDR chunk."""
    with path.open("rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file (bad signature)")
    if header[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk where one is required")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def validate(path: Path) -> tuple[int, int, int]:
    """Validate the gate contract; return (width, height, size)."""
    if not path.is_file():
        raise FileNotFoundError(f"entry image missing: {path}")
    size = path.stat().st_size
    if size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the {MAX_BYTES} limit")
    width, height = read_png_dimensions(path)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return width, height, size


def check_identical(source: Path, destination: Path) -> None:
    """Confirm the output is byte-identical to the validated source.

    Size and dimension checks alone would not catch a truncated or
    corrupted copy that happened to keep a valid header, so compare
    the full byte streams in chunks before reporting success.
    """
    with source.open("rb") as a, destination.open("rb") as b:
        while True:
            chunk_a = a.read(65_536)
            chunk_b = b.read(65_536)
            if chunk_a != chunk_b:
                raise ValueError("output copy differs from source image")
            if not chunk_a:
                break


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination = output_dir / "entry.png"

    width, height, size = validate(source)
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)

    out_width, out_height, out_size = validate(destination)
    check_identical(source, destination)
    print(
        f"entry.png: {out_width}x{out_height}, {out_size} bytes "
        f"(source {width}x{height}, {size} bytes) -> {destination}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
