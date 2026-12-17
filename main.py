#!/usr/bin/env python3
"""Emit the Funniest 2030 Prediction line for the make.fun harness.

One wholesome, believable slice of ordinary 2030 life: the call
technology improves and Grandma's opening line does not.
Checked against the 160-character, one-line gate before writing.
"""

import os
import sys

TEXT = (
    "In 2030, Grandma's video call will auto-translate, add live "
    "subtitles, and still begin: 'Can you hear me? I think you're on mute.'"
)
LIMIT = 160


def validate(text):
    """Return every way the line could fail the gate."""
    problems = []
    if not text.strip():
        problems.append("blank entry")
    if len(text) > LIMIT:
        problems.append(f"{len(text)} characters exceeds {LIMIT}")
    if text.strip() != text:
        problems.append("leading or trailing whitespace")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("entry must be exactly one line")
    if "  " in text:
        problems.append("double space inside the line")
    if "2030" not in text:
        problems.append("prediction never names 2030")
    return problems


def destination():
    """Harness output when mounted, otherwise a folder beside the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    issues = validate(TEXT)
    if issues:
        for issue in issues:
            print(f"invalid entry: {issue}", file=sys.stderr)
        return 1
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"wrote {len(TEXT)} characters to {path}")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
