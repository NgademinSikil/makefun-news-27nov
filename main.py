#!/usr/bin/env python3
"""news-image-20261127: copy the pre-rendered front page to the output.

Standard library only — the grader runs bare Python 3.13 with no
Pillow, so this script never imports PIL. It reads the entry.png
shipped alongside it, verifies the PNG signature, the IHDR chunk
(1024x1024) and the presence of the IEND chunk, then copies the exact
bytes to /output/entry.png.
"""

import os
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = "/output"
    dest = os.path.join(out_dir, "entry.png")

    with open(source, "rb") as handle:
        data = handle.read()

    if len(data) < 8 or data[:8] != PNG_SIGNATURE:
        fail("entry.png does not start with the PNG signature")

    if len(data) < 33:
        fail("entry.png is too short to hold an IHDR chunk")

    ihdr_length, ihdr_type = struct.unpack(">I4s", data[8:16])
    if ihdr_type != b"IHDR":
        fail("first chunk of entry.png is not IHDR")
    if ihdr_length != 13:
        fail("IHDR chunk length is not 13 bytes")

    width, height = struct.unpack(">II", data[16:24])
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        fail(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )

    if b"IEND" not in data[-12:]:
        fail("entry.png has no IEND chunk at the end")

    os.makedirs(out_dir, exist_ok=True)
    with open(dest, "wb") as handle:
        handle.write(data)

    # Integrity guard: re-read what was written and refuse to report
    # success if the copy came out different from the source bytes.
    with open(dest, "rb") as handle:
        written = handle.read()
    if written != data:
        fail("output differs from entry.png after copy")

    print("wrote %s (%d bytes, %dx%d)" % (dest, len(data), width, height))


if __name__ == "__main__":
    main()
