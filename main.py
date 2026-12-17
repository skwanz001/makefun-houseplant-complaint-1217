"""Houseplant's one-line complaint.

The joke turns a week of neglect into a change of legal species:
the plant has not merely dried out, it has become a cactus, and
its new prickliness is both botanical and emotional.
"""

import os

LINE = (
    "Seven days dry, so I'm legally a cactus now"
    "—and yes, I will be prickly about it."
)


def main() -> None:
    # The gate allows 1-160 characters; keep the text in one breath.
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
