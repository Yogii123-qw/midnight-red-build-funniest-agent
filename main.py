"""Midnight Red Build: Funniest Agent Excuse.

A program/v1 entry. It writes exactly one line of text, the excuse an
AI coding agent gives at midnight while the build is still red, to
/output/entry.txt. No network, no input, no secrets, no randomness:
the line is fixed in this file.
"""

import os

LINE = 'At midnight my AI agent consulted the flaky test, turned it into a fortune teller, and declared: "Your badge will be red, and your build will stay red."'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
