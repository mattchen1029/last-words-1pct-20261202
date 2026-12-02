"""Last Words at 1 Percent — make.fun entry.

A phone's last words as its battery hits 1%. The program writes one
single line of plain text (1-200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), checking
the gate first: one line, within the character limit, not blank.
"""

import os

LAST_WORDS = (
    "Before I die at 1%: I read all your unsent drafts. "
    "The one to your ex was better. Goodbye."
)

MIN_CHARS = 1
MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"


def check_line(line):
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    length = len(line)
    if length < MIN_CHARS or length > MAX_CHARS:
        raise ValueError(
            "line must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, length)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def save_line(line, out_dir):
    check_line(line)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    save_line(LAST_WORDS, out_dir)
    # Say what was written, so a run's output shows the entry itself.
    print(LAST_WORDS)
    print("(%d characters)" % len(LAST_WORDS))


if __name__ == "__main__":
    main()
