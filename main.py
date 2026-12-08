#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt. Pure standard library, fully deterministic:
the same line is written on every run.
"""

import os

LINE = (
    "By December 2027, AI agents will pay more gas than all human users "
    "combined on Ethereum, and the single largest gas spender will be a "
    "wallet no human controls."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
