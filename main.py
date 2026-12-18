#!/usr/bin/env python3
"""Write a one-line complaint from an unwatered houseplant."""

import os

# Stage one: a longer draft that spells out the situation in full.
DRAFT = (
    "It has been seven days since you last gave me any water, and while "
    "I personally forgive you for neglecting me, my leaves have now "
    "decided to form a union."
)

# Stage two: revision. Cut every explanatory clause -- the day count alone
# implies the drought, so the watering and neglect details go. What remains
# is three flat beats: the date, a personal pardon, and the leaves' refusal,
# with the contrast word opening the last beat so the union lands as the twist.
ENTRY = "Day seven. I forgive you. My leaves, however, have unionized."


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text
    assert len(text) <= 160, len(text)

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


if __name__ == "__main__":
    main()
