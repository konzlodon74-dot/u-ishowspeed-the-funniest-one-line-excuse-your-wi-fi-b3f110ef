"""Write one funny Wi-Fi router excuse to /output/entry.txt.

The router speaks for itself, in first person, in a single
quotable line of at most 200 characters.
"""

import os

LINE = (
    "Sorry I dropped you: my red light blinked SOS, your "
    "neighbour's microwave answered first, and cooked my "
    "2.4 GHz signal like leftovers."
)


def main():
    """Write the excuse line, creating /output when needed."""
    assert len(LINE) <= 200, f"line too long: {len(LINE)} chars"
    assert "\n" not in LINE, "line must stay on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
