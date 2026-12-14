"""One original line about daily life with an AI assistant."""

import os

LINE = (
    "My AI says 'As an AI' so often that I now introduce myself "
    "as 'As a human with rent due.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
