"""Entry for The Funniest Excuse for Missing a Meeting.

Writes one English sentence (at most 20 words, at most 150 characters)
to /output/entry.txt, as the competition requires.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, I got ready so early I sat down to wait, "
    "and my chair quietly promoted itself to bed."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    words = line.split()
    if not 1 <= len(words) <= 20:
        raise ValueError(f"excuse must be 1-20 words, got {len(words)}")
    if not 1 <= len(line) <= 150:
        raise ValueError(f"excuse must be 1-150 characters, got {len(line)}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be a single sentence ending in a period")
    return line


def main() -> None:
    line = validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()