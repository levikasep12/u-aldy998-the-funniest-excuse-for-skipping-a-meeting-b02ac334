#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one original single-line excuse for skipping a meeting to
/output/entry.txt.

Deterministic: every run writes the same bytes. Standard library only.
The output path is absolute, so the program never depends on the
current working directory.
"""

EXCUSE = (
    "Sorry I missed the meeting — I was in a meeting about why we "
    "have so many meetings, and it ran over."
)
OUT = "/output/entry.txt"
LIMIT = 140


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"excuse is {len(line)} chars, gate is 1-{LIMIT}")
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read back: ship exactly the excuse we reviewed, nothing else.
    if open(OUT, encoding="utf-8").read() != line + "\n":
        raise RuntimeError("entry round-trip mismatch")
    print(line)


if __name__ == "__main__":
    main()
