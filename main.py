"""Laugh Track entry: one line about crypto and trading life.

Writes the joke to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: the same bytes on every run. Standard library only.
"""

import os

JOKE = (
    "I set a stop-loss to protect my money. "
    "It triggered so fast the exchange emailed me "
    "a condolence card and a referral code."
)


def main() -> None:
    # The gate requires 1-200 characters of non-whitespace text.
    assert 1 <= len(JOKE) <= 200, "joke must be under 200 characters"
    assert "\n" not in JOKE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
