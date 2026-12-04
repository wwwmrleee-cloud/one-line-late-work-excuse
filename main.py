#!/usr/bin/env python3
"""Write the contest entry: one line, an excuse for being late to work.

The sealed gate accepts UTF-8 text of 1 to 120 characters, not only
white space, so the program checks its own line against that gate
before writing it out. The text is fixed: the program is a courier,
not a generator.
"""

ENTRY = "My cat walked across my keyboard and approved my own holiday request \u2014 HR needs me to undo it in person."

MAX_CHARS = 120


def check_entry(text):
    """Return True only if the line passes the contest gate."""
    if not text or not text.strip():
        return False
    if len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def write_entry(text, path="/output/entry.txt"):
    """Write one line to the output path, exactly as given."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    if not check_entry(ENTRY):
        raise SystemExit("entry fails the contest gate")
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
