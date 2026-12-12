"""Write the dog's one-line Yelp review to the competition output file.

The joke is built from one lived-in contrast: the owner is tender with
the robot vacuum, careless about the actual dog underfoot, and then
redeems himself at bedtime. Rating first, complaint second, soft
landing last -- the shape of a real review.
"""

import os
from pathlib import Path

# Drafts considered and dropped:
# - a cancelled walk in the rain (too stock, every dog says it)
# - confiscated slipper buried in the sofa (funny, but no redemption)
# The Roomba apology won because it could only be this household.
REVIEW = (
    "★★★★☆ He apologises to the Roomba when he bumps it, yet steps "
    "over me like laundry; still, he saves me the pizza crust and sleeps "
    "diagonally so I get the pillow. Would live here again."
)
MAX_CHARS = 199


def main() -> None:
    assert "\n" not in REVIEW
    assert 1 <= len(REVIEW) <= MAX_CHARS, len(REVIEW)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)
    print(f"({len(REVIEW)} characters)")


if __name__ == "__main__":
    main()
