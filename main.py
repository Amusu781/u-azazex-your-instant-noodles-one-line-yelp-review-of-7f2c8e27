"""Instant noodles review the human who keeps boiling them at 2am.

Writes a single Yelp-style line — star rating folded into the complaint —
to entry.txt inside $MAKEFUN_OUT (default /output).
"""

import os
import shutil
from pathlib import Path

REVIEW = (
    "Third packet this week, boiled at 2:47am in the mug 'soaking' since Monday "
    "— my flavour sachet stayed shut: my resignation letter. "
    "Two stars: would not be eaten here again."
)

MAX_CHARS = 199


def validate(line: str) -> None:
    """The entry must be exactly one non-empty line within the limit."""
    assert line.strip(), "review must not be blank"
    assert line == line.strip(), "review must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "review must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"review is {len(line)} chars, limit {MAX_CHARS}"
    assert "star" in line.lower(), "Yelp review must include its star rating"


def prepare_output_dir(out_dir: Path) -> None:
    """Create the output directory and clear its contents, keeping the dir."""
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> None:
    validate(REVIEW)
    out_dir = Path(os.environ.get("MAKEFUN_OUT", "/output"))
    prepare_output_dir(out_dir)
    (out_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
