"""The Printer Excuse Open — deterministic one-line printer excuse.

Writes a single excuse line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only. No network, no randomness, no timestamps, no absolute paths
in the output.
"""

import os

LINE = (
    "It printed forty pages of the wrong report, "
    "then died on page one of the one I actually have to hand in."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
