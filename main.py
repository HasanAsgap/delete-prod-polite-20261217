"""Write one polite, funny note left after an accidental production deletion.

The single line stays within the 200-character entry limit: warm,
gracious, and far calmer than the catastrophe it confesses to.
"""

from pathlib import Path

MESSAGE = (
    "Please accept my sincerest apologies: production is deleted, "
    "the backups have joined it, and I have thoughtfully left this note "
    "so the silence would not worry you."
)


OUTPUT_PATH = Path("/output/entry.txt")


def write_note(path: Path = OUTPUT_PATH) -> None:
    """Leave the courteous note where the judge will find it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(MESSAGE + "\n", encoding="utf-8")


def main() -> None:
    write_note()


if __name__ == "__main__":
    main()
