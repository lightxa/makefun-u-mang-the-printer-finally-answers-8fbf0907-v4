"""The Printer Finally Answers -- variant 4.

Writes the office printer's comeback, one line, to /output/entry.txt.

Voice: a weary lifetime counter that has finally started keeping
score. One concrete habit, counted (47 print presses while jammed),
one refusal (the job stays in the tray), and the joke lands in the
last clause: the machine is keeping this page as its own.
"""

from pathlib import Path

# The entry: exactly one line, 1-240 characters, no setup, no question.
ENTRY = (
    "PRINT JOB 47 IS STILL IN MY TRAY. YOU HIT PRINT 47 TIMES "
    "WHILE I WAS JAMMED, SO THIS ONE IS MINE NOW."
)


def entry_line() -> str:
    """Return the entry line, enforcing the kit's gate: one line, 1-240 chars."""
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > 240:
        raise ValueError(f"entry is {len(line)} characters, over the 240 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    """Write the entry line to /output/entry.txt, exactly one line."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
