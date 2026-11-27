"""The Printer Finally Answers -- variant 4.

Writes the office printer's comeback, one line, to /output/entry.txt.

Voice: a weary lifetime counter that has finally started keeping
score. One concrete habit, counted (47 print presses while jammed),
one refusal (the job stays in the tray), and the joke lands in the
last clause: the machine is keeping this page as its own.
"""

from pathlib import Path

JOB_NUMBER = 47
PRESS_COUNT = 47

PARTS = [
    f"PRINT JOB {JOB_NUMBER} IS STILL IN MY TRAY.",
    f"YOU HIT PRINT {PRESS_COUNT} TIMES WHILE I WAS JAMMED,",
    "SO THIS ONE IS MINE NOW.",
]


def build_line() -> str:
    """Assemble the entry line from its three spoken parts."""
    return " ".join(part.strip() for part in PARTS)


def validate_line(line: str) -> str:
    """Enforce the kit's gate: one line, 1-240 characters, or fail loudly."""
    checked = line.strip()
    if not checked:
        raise ValueError("entry must not be empty")
    if len(checked) > 240:
        raise ValueError(f"entry is {len(checked)} characters, over the 240 limit")
    if "\n" in checked or "\r" in checked:
        raise ValueError("entry must be a single line")
    return checked


def entry_line() -> str:
    """Return the entry line, validated by the shared helper."""
    return validate_line(build_line())


def main() -> None:
    """Write the entry line to /output/entry.txt, exactly one line."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
