"""Bathroom-mirror note entry: writes one line to /output/entry.txt."""

import os

LINE = (
    "Reminder: you're gorgeous, the laundry is judging you, and I hid "
    "the good snacks behind the oats. Love you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "gorgeous" in LINE and "laundry is judging you" in LINE
    assert "good snacks behind the oats" in LINE and "Love you" in LINE
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.startswith("Reminder:") and LINE.endswith("Love you.")
    assert LINE.count("!") == 0 and len(LINE.split()) >= 15
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
