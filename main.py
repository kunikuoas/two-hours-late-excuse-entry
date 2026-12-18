"""Two Hours Late, One Perfect Excuse entry.

Writes one excuse text of at most 25 words (at most 180 characters)
to /output/entry.txt, falling back to ./entry.txt locally.
"""

import os

TEXT = (
    "Boss, I overslept so hard my dreams filed a timesheet. I'm awake, "
    "dressed, and bringing apology coffee in twenty minutes."
)


def main() -> None:
    # Gate: 1 to 180 characters, at most 25 words.
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert len(TEXT.split()) <= 25, len(TEXT.split())
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
