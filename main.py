"""Write one polite, funny note left after an accidental production deletion.

The single line stays within the 200-character entry limit.
"""

from pathlib import Path

MESSAGE = (
    "Please accept my sincerest apologies: production is deleted, "
    "the backups have joined it, and I have thoughtfully left this note "
    "so the silence would not worry you."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
