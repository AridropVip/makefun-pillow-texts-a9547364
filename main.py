"""Entry: the text your pillow sends you at midnight."""

import os

TEXT = (
    "It's midnight and you've flipped me four times; pick a side, "
    "this relationship needs some commitment."
)


def validate(line: str) -> str:
    """Enforce the form: one line, 140 characters, ending with a period."""
    if "\n" in line.strip():
        raise ValueError("pillow text must be a single line")
    if not line.strip():
        raise ValueError("pillow text must not be empty")
    if len(line) > 140:
        raise ValueError("pillow text must fit in 140 characters")
    if not line.endswith("."):
        raise ValueError("pillow text must finish with a period")
    return line


def main() -> None:
    line = validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
