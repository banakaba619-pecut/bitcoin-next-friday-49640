# SPDX-License-Identifier: MIT
"""Bitcoin Next Friday: one exact number, one concrete reason.

Writes the single entry line to entry.txt inside MAKEFUN_OUTPUT_DIR,
falling back to /output. UTF-8, no trailing newline, deterministic.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "$49,640 Fri 18 Dec: 31,600 BTC options expire 08:00 UTC at "
    "$51,000 max pain, but a BoJ hike that morning caps the "
    "dealer-hedging pull below $50,000."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
