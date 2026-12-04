"""Seven-Day Desk-Break Plan — writes the entry text to entry.txt.

Stdlib only. Output dir: $MAKEFUN_OUTPUT_DIR, or /output by default.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "The Reset Ladder: one 5-minute desk break a day, each day keeps "
    "yesterday's moves and adds one new one, so by Day 7 you run the "
    "whole chain. Do it at the same time daily, slow and pain-free; "
    "stop any move that hurts.\n"
    "Day 1 (10:30) Neck: chin tucks 10x5s, slow ear-to-shoulder holds "
    "15s each side.\n"
    "Day 2 (10:30) Eyes: 20-20-20 rule, look 20 feet away 20s, then "
    "slow blinks 10x.\n"
    "Day 3 (after lunch) Posture: shoulder rolls 10x each way, squeeze "
    "shoulder blades 10x5s.\n"
    "Day 4 (10:30) Hands: wrist circles 10x each way, finger spreads "
    "10x3s, fist-open 10x.\n"
    "Day 5 (after lunch) Back: seated twist hold 20s each side, gentle "
    "chest opener 20s.\n"
    "Day 6 (15:00) Breath: box breathing 4-4-4-4 for 8 rounds, shoulders "
    "down.\n"
    "Day 7 (10:30) Full ladder: run Days 1-6 in order, 40s each, "
    "5 minutes total."
)


def main() -> None:
    # Competition limit: 1-1000 chars. Fail loudly instead of writing
    # an entry the judge would reject.
    if not 1 <= len(ENTRY_TEXT) <= 1000:
        raise ValueError(
            f"ENTRY_TEXT is {len(ENTRY_TEXT)} chars; must be 1-1000."
        )
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"Wrote {len(ENTRY_TEXT)} chars to {entry_path}")


if __name__ == "__main__":
    main()
