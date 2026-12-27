"""One Sentence: The Lie You Tell Yourself Every Morning entry.

Writes exactly one sentence to /output/entry.txt, deterministically,
with no inputs or assets.  The field leans on
five more minutes, bed by ten, the chair wardrobe and the weather
check, so this line skips the snooze button entirely and goes for a
lie with a receipt: the home coffee that was supposed to save money,
still warm in one hand while the expensive station coffee is bought
with the other.  The precise time makes it a remembered morning
rather than a slogan, and the twist lands in the final clause.
"""

import os

LINE = (
    "One coffee at home and I won't need the expensive one by the "
    "station, which I will buy at 7:48 while still holding the "
    "home one."
)  # 128 characters


def main() -> None:
    # Gate: UTF-8 text of 1 to 240 characters, not only white space.
    # Release revision leaves the entry sentence itself unchanged.
    assert 1 <= len(LINE) <= 240 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
