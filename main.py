"""Entry for the make.fun one-line elevator excuse competition.

Writes exactly one line of English (160 characters or fewer), in the
elevator's own first-person voice, to /output/entry.txt. Standard
library only, no network, fully deterministic.
"""

import os

LINE = (
    "I stopped between 6 and 7 because the man from 612 has stabbed my "
    "Close button 4,118 times like it owes him money, and today I collected."
)


def _write(directory: str) -> None:
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, exactly one line.
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise ValueError(f"line must be 1-160 chars on one line, got {len(LINE)}")
    try:
        _write("/output")
    except OSError:
        # Local fallback when /output is not writable (grader provides it).
        _write("output")


if __name__ == "__main__":
    main()
