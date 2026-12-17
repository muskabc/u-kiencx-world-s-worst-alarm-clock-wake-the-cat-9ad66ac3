# SPDX-License-Identifier: MIT
"""World's Worst Alarm Clock: Wake the Cat.

Writes the entry image (a blissfully asleep orange cat squashing both
bells of a panicking alarm clock) to /output/entry.png.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # gate cap: 1 MiB


def load_artwork(path: str) -> bytes:
    with open(path, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"artwork.png is {len(data)} bytes, over the 1 MiB gate")
    return data


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    data = load_artwork(os.path.join(here, "artwork.png"))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    try:
        os.chmod(dest, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
