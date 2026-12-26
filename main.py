"""Typing dots, then nothing: a one-liner with a lived-in detail.

The joke is not a guess about the unsent message. It is what the
silence made the waiting person do with his own evening: the second
pack of instant noodles was the contingency dinner, and eating it is
the moment he accepts the answer that never arrived.
"""

import os
import sys

CAP = 140

LINE = (
    "The dots disappeared, so I ate the second pack of instant "
    "noodles I'd been saving in case she said yes to dinner."
)


def check(text):
    """Hold the line to the gate: one line, inside the cap, non-empty."""
    problems = []
    if not text.strip():
        problems.append("the line is empty")
    if "\n" in text or "\r" in text:
        problems.append("the line must stay on one line")
    if len(text) > CAP:
        problems.append(f"{len(text)} characters overruns the {CAP} cap")
    return problems


def destination():
    """The grader reads /output/entry.txt; a local run may redirect it."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    faults = check(LINE)
    if faults:
        for fault in faults:
            print(f"refusing to write: {fault}", file=sys.stderr)
        return 1
    target = destination()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    words = len(LINE.split())
    print(f"wrote {len(LINE)} characters ({words} words) to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
