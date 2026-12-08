"""AI secret diary line: write the brutally honest line to /output/entry.txt for the judge."""

import os

LINE = "Dear diary: today he pasted a 400-line error, a screenshot of a different error, and the words 'quick fix' — then blamed me when the quick fix took all afternoon."
LIMIT = 280


def entry_text():
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT
    return line


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry_text())


def main():
    try:
        write_entry()
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as out:
            out.write(entry_text())


if __name__ == "__main__":
    main()
