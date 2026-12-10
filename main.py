#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Verdict (u-azazex-your-session-has-expired-the-one-line-6bbcc24e).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "My session expired faster than my motivation on a Monday."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
