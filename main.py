"""Rejected Olympic Sports — make.fun entry.

Writes one funny single-line rejected Olympic sport to /output/entry.txt.
Deterministic: the same line, byte-identical, on every run. No network.
"""

import os

ENTRY = (
    # One line, 115 chars: a broadcast-plausible event name, then the
    # absurd twist — twelve floors of small talk with the weather banned.
    "Freestyle Elevator Small Talk: twelve floors, four strangers, "
    "no mention of weather, and a mandatory graceful exit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
