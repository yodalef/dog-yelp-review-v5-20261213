"""Emit the household review from floor level."""

import os
from pathlib import Path


REVIEW = (
    "★★★★☆ I tap the brass bell by the back door for the garden; "
    "at 7:10 he also leaps up when the blue kettle whistles. "
    "Four stars: training worked, just on the wrong animal."
)
CHARACTER_CEILING = 199
# The kettle, unfortunately, has learned the household routine too.


def main() -> None:
    if not REVIEW.strip():
        raise ValueError("The review cannot be blank.")
    if len(REVIEW) > CHARACTER_CEILING:
        raise ValueError(f"The review has {len(REVIEW)} characters; the ceiling is {CHARACTER_CEILING}.")

    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(REVIEW, encoding="utf-8")
    print(len(REVIEW))


if __name__ == "__main__":
    main()
