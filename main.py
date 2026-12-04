#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single short BTC/USD price forecast -- one text of 1-280
characters that names one specific price for 21:00 WIB (14:00 UTC)
on 5 December 2026 and the reasoning behind it -- to ``entry.txt``
in the output directory.

The output directory is read from ``MAKEFUN_OUTPUT_DIR`` and falls
back to ``/output``; the input directory is read from
``MAKEFUN_INPUT_DIR`` and falls back to ``/input`` (this entry reads
no input data). The program makes no network calls and is fully
deterministic: two runs produce byte-identical output.

The output directory itself is never chmodded -- on the grader it is
a root-owned mount point, so chmodding it would fail. Only the file
this program creates gets an explicit mode (0644).
"""

import os

# The entry: one forecast, 277 characters, no trailing newline.
# One definite number ($54,500) for 21:00 WIB on 5 December 2026,
# grounded in the 3 December flush to $50,990 on US quantum warnings
# (-12%, $2.64B liquidations), the $51,000 support hold, and the
# basing near $53,000; the risk line names what would change the
# call (a close below $51,000 opens $48,000).
FORECAST = (
    "BTC/USD $54,500 by 5 Dec 2026 21:00 WIB. The 3 Dec flush to "
    "$50,990 on US quantum warnings (-12%, $2.64B liquidations) "
    "cleared longs; BTC held $51,000 support and is basing near "
    "$53,000, so a relief bounce to $54,500 is the base case. Risk: "
    "a close below $51,000 opens $48,000."
)
MAX_CHARS = 280


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # This entry reads no input data.

    text = FORECAST
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"forecast is {len(text)} characters, outside 1-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("forecast must be a single line")
    if text != text.strip() or not text.strip():
        raise SystemExit("forecast must not be blank or padded with whitespace")

    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != text:
            raise SystemExit("written entry does not round-trip byte-exactly")
    if os.path.getsize(path) != len(text.encode("utf-8")):
        raise SystemExit("written entry has the wrong byte size")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
