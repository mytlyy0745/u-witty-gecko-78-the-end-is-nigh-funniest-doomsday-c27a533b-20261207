#!/usr/bin/env python3
"""The End Is Nigh entry: write one line predicting the day the world ends, with a reason.

Deterministic: every run writes the exact same bytes to /output/entry.txt.
"""

import os

ENTRY = "The world ends on December 31, 2029, when every AI agent files its expense report and the universe runs out of budget."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
