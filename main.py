"""One-star review, written by the cat.

Writes the review to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The review is a single fixed text: a house cat's verdict on its owner's
work-from-home setup, kept inside the gate's 1-130 character limit.
"""

import os
from pathlib import Path

REVIEW = (
    "One star. He bought a $400 chair, then sat in my sunbeam. "
    "I typed his resignation twice. He blamed the keyboard."
)


def main() -> None:
    # The gate accepts 1-130 characters; refuse to write an invalid entry.
    if not 1 <= len(REVIEW) <= 130:
        raise SystemExit(f"review is {len(REVIEW)} chars, outside the 1-130 gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
