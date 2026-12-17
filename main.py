#!/usr/bin/env python3
"""Write the Funniest 2030 Prediction one-liner for the make.fun harness.

The joke: 2030 video calls translate and subtitle themselves, yet every
family call still opens with the same mute-button ritual. The line is
validated against the 160-character single-line gate before it is written,
so a bad edit fails loudly here instead of at judging time.
"""

import os
import sys

LINE = (
    "In 2030, Grandma's video call will auto-translate, add live "
    "subtitles, and still begin: 'Can you hear me? I think you're on mute.'"
)
MAX_CHARS = 160


def gate_problems(text):
    """List every reason `text` would miss the one-line gate."""
    found = []
    if not text.strip():
        found.append("the line is blank")
    if len(text) > MAX_CHARS:
        found.append(f"{len(text)} characters, over the {MAX_CHARS} limit")
    if text != text.strip():
        found.append("leading or trailing whitespace")
    if any(mark in text for mark in "\n\r\t"):
        found.append("the entry must stay on exactly one line")
    if "  " in text:
        found.append("a double space sneaked in")
    if "2030" not in text:
        found.append("the prediction never names 2030")
    return found


def output_path():
    """Harness mount when present, else an output folder by the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    problems = gate_problems(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} of {MAX_CHARS} characters to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
