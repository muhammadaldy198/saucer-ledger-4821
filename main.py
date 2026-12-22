# SPDX-License-Identifier: MIT
"""Write the houseplant's annual review of its owner."""

import os

# Appraisal first, receipts second, consequence last: three waterings
# in a year, hallway light, then roots escaping through the drain
# hole and taking up residence in the owner's rug.
REVIEW = (
    "Annual review, Gerald: watered 3 of 52 weeks, exiled to hallway "
    "light, so my roots left through the drain hole and moved into "
    "your rug. Rating: eviction."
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
