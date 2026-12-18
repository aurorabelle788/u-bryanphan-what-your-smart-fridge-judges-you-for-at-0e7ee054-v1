"""What Your Smart Fridge Judges You For at 2 AM entry.

Writes exactly one short sentence to /output/entry.txt: the message a
smart fridge drops in the family group chat after the fourth 2 AM door
opening. Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Fourth time tonight he's opened me at 2 AM, eaten one grape, "
    "nodded like a sommelier, and left. Even the leftovers feel led on."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, "line must be 1-180 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    LINE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
