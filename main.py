"""The Fluff on His Nose Says He Did It; His Face Says He Was Framed.

Copies the bundled 1024x1024 entry.png to /output/entry.png after
checking the PNG magic, dimensions, and 1 MiB size gate.
"""

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576


def check_png(path: Path) -> int:
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    assert data[12:16] == b"IHDR", "PNG is missing its IHDR chunk"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (1024, 1024), f"expected 1024x1024, got {width}x{height}"
    assert len(data) <= MAX_BYTES, f"entry.png is {len(data)} bytes, over 1 MiB"
    return len(data)


def main() -> None:
    size = check_png(SOURCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    assert check_png(dest) == size
    assert dest.read_bytes() == SOURCE.read_bytes(), "copied image differs from source"
    print(f"gate PASS: wrote {dest} (1024x1024 PNG, {size} bytes, byte-identical)")


if __name__ == "__main__":
    main()
