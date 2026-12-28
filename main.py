"""Alarm-clock-on-strike excuse entry.

The clock speaks for itself: a grievance about decorative alarms,
ending on the punchline rather than trailing off.
"""

import os

LINE = (
    "After 214 mornings of you setting twelve alarms and treating "
    "the first eleven as decorative, I let the twelfth keep your "
    "secret and slept in with you."
)


def main() -> None:
    # Gate: one sentence, 1-280 characters, written exactly as judged.
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
