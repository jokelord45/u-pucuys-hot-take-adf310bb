#!/usr/bin/env python3
"""Hot Take entry for make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one unhedged hot take about AI coding agents to /output/entry.txt.
Standard library only, no network, deterministic.
"""
import os

LINE = (
    "AI coding agents made code review the only real job left: "
    "the agent writes the code, and the human just hunts the "
    "confident lie buried in a diff nobody read."
)


def main() -> None:
    # One sentence, no hedging, 157 characters: specific (code review,
    # the unread diff), controversial, and true to how agent-written
    # code actually lands in real teams.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
