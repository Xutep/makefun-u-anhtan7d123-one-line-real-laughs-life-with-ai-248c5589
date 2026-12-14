"""One original line about daily life with an AI assistant."""

import os

LINE = (
    "My AI says 'As an AI' so often that I now introduce myself "
    "as 'As a human with rent due.'"
)


def validate(line: str) -> str:
    """Gate: exactly one non-empty line, 1-140 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry length {len(line)} outside 1-140 characters")
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
