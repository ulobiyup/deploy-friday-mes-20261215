"""One line about the real pain of deploying on a Friday.

Writes the line to /output/entry.txt (UTF-8, 81 of 140 characters)
and prints it to stdout. Standard library only, deterministic.
"""

import os

LINE = "Deploy on Friday and Monday arrives with a screenshot, a timestamp, and no alibi."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
