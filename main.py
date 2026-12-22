# SPDX-License-Identifier: MIT
"""Write the houseplant's annual review of its owner."""

import os

# Appraisal first, receipts second, consequence last: nineteen dry
# days in hallway light, then the plant calls the fire department
# itself and strangers do the owner's job in four minutes.
REVIEW = (
    "Annual review, Gerald: 19 dry days, hallway light, so I called "
    "the fire department myself; they watered me in 4 minutes and "
    "asked about you. Rating: outsourced."
)


def publish(text):
    """Check the one-line contract, then write the judged file."""
    if not 1 <= len(text) <= 200:
        raise ValueError("review must be 1-200 characters")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("review must be exactly one clean line")
    if not text.startswith("Annual review") or "Rating:" not in text:
        raise ValueError("review must read as a workplace appraisal")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(text + "\n")


if __name__ == "__main__":
    publish(REVIEW)
