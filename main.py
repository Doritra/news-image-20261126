"""Entry point for the Thursday 26 November 2026 news image.

The finished front page ships in this repository as entry.png: one
1024 by 1024 picture with 38 stories from 26 November 2026, led by
the tankers that hit sea mines near the Strait of Hormuz, Russia's
overnight raid on Ukraine, and De Cos being chosen to lead the ECB.
This program only places that file where the grader expects it. It
reads nothing else, reaches no network, and writes the same bytes
on every run.

Local check:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SIZE_LIMIT = 1_048_576


def check_image(blob: bytes) -> None:
    """Refuse to hand the grader a broken or oversized file."""
    if not blob.startswith(PNG_MAGIC):
        raise SystemExit("entry.png is not a PNG file")
    if len(blob) > SIZE_LIMIT:
        raise SystemExit("entry.png exceeds the 1 MiB limit")


def main() -> None:
    # Revision 2: validate the shipped image before copying it, so a
    # corrupt or oversized entry fails loudly here, not at the gate.
    source = Path(__file__).resolve().parent / "entry.png"
    check_image(source.read_bytes())
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")
    written = out_dir / "entry.png"
    # Revision 3: report the byte count so a local run is auditable.
    print(f"wrote {written} ({written.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
