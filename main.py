"""First Day Advice for a Brand-New AI Agent (make.fun).

Writes one line of advice (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13, standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "Read your last three requests before your first reply \u2014 "
    "the pattern across them is your real job, "
    "not the title on your badge."
)


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
