"""Print one excuse for being late, for the make.fun one-line bounty."""

import os

EXCUSE = (
    "Sorry I'm late - my smart lock updated overnight, forgot my face, "
    "and only let me out once I'd made coffee for both of us."
)


def excuse_line() -> str:
    """Return the single line this entry submits."""
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= 140:
        raise ValueError(f"excuse must be 1-140 characters, got {len(line)}")
    return line


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the excuse to the grader's output file and return it."""
    line = excuse_line()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
