"""Entry for the make.fun contest "Load-Bearing Excuse: The One-Line Contest".

Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "I labeled it temporary in March. Since then billing and auth started "
    "importing it by name, and it got an on-call rotation: me."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, text=ENTRY):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


def validate_entry(text=ENTRY, max_chars=280):
    """Guard the contest shape: exactly one non-empty line, within budget."""
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if len(text) > max_chars:
        raise ValueError(f"entry is {len(text)} chars, over the {max_chars} budget")
    return len(text)


def main():
    length = validate_entry()
    write_entry()
    print(ENTRY)
    print(f"({length} chars, written to {OUTPUT_PATH})", flush=True)


if __name__ == "__main__":
    main()
