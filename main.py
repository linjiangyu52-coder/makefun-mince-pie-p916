"""Blame the Robot: the family robot explains the missing mince pie.

The whole entry is one deadpan line, written to /output/entry.txt.
The joke is built from a timestamp, two relatives converging on the
same pie, and a household protocol with exactly one setting.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

LINE = (
    "I ate it at 6:07 when Grandma entered with a fork and Dad said "
    "'mine'; my conflict-prevention protocol has one setting, and it "
    "was still warm."
)


def validate(line: str) -> str:
    """Return the line unchanged if it satisfies the one-line gate."""
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the excuse is {len(line)} chars, over {MAX_CHARS}")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated excuse as UTF-8 text with a trailing newline."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
