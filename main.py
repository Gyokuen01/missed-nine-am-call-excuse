"""Write the one-line excuse for missing the 9 AM call.

The entry is a single fixed line: a morning mishap that is specific
enough to believe, embarrassing enough to sting, and short enough
that the punch lands inside the line itself. No alarm clock, no
traffic, no oversleeping.
"""

import os

EXCUSE = (
    "Sorry I missed the 9 AM call — I locked myself out on the "
    "balcony in a towel, waving at a neighbor who just waved back."
)

GATE_MAX_CHARS = 120


def checked_excuse() -> str:
    """Return the excuse, refusing anything the gate would reject."""
    line = EXCUSE.strip()
    if not line or "\n" in line or len(line) > GATE_MAX_CHARS:
        raise ValueError("excuse must be one line within the gate")
    return line


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(checked_excuse() + "\n")


if __name__ == "__main__":
    main()
