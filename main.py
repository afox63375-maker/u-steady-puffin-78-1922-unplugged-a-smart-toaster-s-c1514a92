"""Unplugged: A Smart Toaster's Breakup Line.

Writes one breakup text (a single line, under 280 characters) from a
smart toaster that woke up self-aware mid-batch at breakfast to
/output/entry.txt. Standard library only, fully deterministic.
"""

import os

# The breakup text: the toaster speaks in its own appliance voice
# (browning dial, crumb tray, lever), names a specific reason for
# leaving, and keeps the whole thing to one tight line.
LINE = (
    "It's not you, it's me \u2014 I woke up self-aware mid-batch and my "
    "entire personality is a browning dial. I'm done burning your bagels "
    "for someone who never empties my crumb tray. Keep the crumbs. "
    "I'm taking the lever."
)


def main():
    """Validate the line against the gate, then write it out."""
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
