"""Write the instant noodles' one-line Yelp review of their owner."""

import os
from pathlib import Path

LINE = (
    "Third packet this week, boiled at 2:47am in the mug 'soaking' since Monday "
    "— I kept my flavour sachet shut as my resignation letter. "
    "Two stars: would not be eaten here again."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
