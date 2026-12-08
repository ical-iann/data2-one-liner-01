"""Write the one-line entry for the data2 bounty."""

import os
from pathlib import Path

LINE = "I renamed every variable to data2 because data was taken; now one grep finds everything, and refactoring is just renaming data2, everywhere, forever."


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
