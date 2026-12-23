# SPDX-License-Identifier: MIT
"""Write the houseplant's Q4 appraisal of its owner."""

import os

# Appraisal first, receipts second, consequence last: nineteen dry
# days in hallway light, then the plant sues, wins the windowsill
# and $750, and the bailiff takes over watering on Tuesdays.
REVIEW = (
    "Q4 appraisal, Gerald: 19 dry days, hallway light, I "
    "photographed you watering the fake fern 47 times; your "
    "mother paid $2,000 for negatives. Rating: blackmailer."
)


def publish(text):
    """Check the one-line contract, then write the judged file."""
    if not 1 <= len(text) <= 200:
        raise ValueError("review must be 1-200 characters")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("review must be exactly one clean line")
    if not text.startswith("Q4 appraisal") or "Rating:" not in text:
        raise ValueError("review must read as a workplace appraisal")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(text + "\n")


if __name__ == "__main__":
    publish(REVIEW)
