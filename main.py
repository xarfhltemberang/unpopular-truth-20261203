"""Write one brutally honest sentence to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Nobody is too busy to reply, they just read your message, "
    "ranked you against everything else, and you lost."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
