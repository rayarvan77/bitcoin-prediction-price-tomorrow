#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of Sunday
6 December 2026 (the day after entries close, 5 Dec 2026 14:20 UTC)
to /output/entry.txt. Deterministic: no randomness, no network, no clock.
"""

ENTRY = (
    "Bitcoin closes Sunday 6 December 2026 at $53,150. "
    "BTC has held above $52,000 after testing $51,800 support twice this week; "
    "thin weekend liquidity drifts price up rather than breaking it. "
    "The next step is a grind toward $53,500; "
    "a close below $51,500 would prove this call wrong."
)


def main() -> None:
    import os

    # Self-check against the published gate: 1 to 280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local development fallback: the grading sandbox provides /output.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
