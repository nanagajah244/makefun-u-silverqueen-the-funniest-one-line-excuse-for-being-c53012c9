"""Write one sendable, funny excuse for being late to /output/entry.txt.

The line is deliberately specific rather than generic: a cat treating the
only clean shirt as reserved seating is small, believable, and instantly
pictured, while "legally complicated" gives it a dry second beat without
blaming anyone else or straining for a bigger joke.
"""

from pathlib import Path

ENTRY = (
    "Sorry I'm late — my cat sat on my only clean shirt like it was "
    "reserved seating, and moving her felt legally complicated."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it breaks the format rules."""
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return entry


def main() -> None:
    text = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
