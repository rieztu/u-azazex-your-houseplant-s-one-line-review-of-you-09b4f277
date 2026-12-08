"""Houseplant's one-line review entry for make.fun.

The program writes a single line: a houseplant's honest review of its
owner as a caretaker, in the plant's own voice. No arguments, no network,
no dependencies beyond the standard library.
"""

import os
import tempfile
from pathlib import Path

# The review itself: the plant's voice, honest about watering, light
# and neglect, with the punchline landing on the owner's surprise.
ENTRY = (
    "Five stars for effort, one for follow-through: he waters me when "
    "I droop, parks me in a dark corner, then acts shocked when I drop a leaf."
)

LIMIT = 199


def check(entry):
    """Keep the entry to one line inside the 1-199 character gate."""
    assert 1 <= len(entry) <= LIMIT, (
        f"entry runs {len(entry)} chars, outside the 1-{LIMIT} range"
    )
    assert "\n" not in entry and "\r" not in entry, "entry must stay a single line"


def output_dir():
    """Resolve where to write, in the grader's order of preference."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    try:
        return Path(tempfile.gettempdir())
    except Exception:
        return Path.cwd()


def main():
    check(ENTRY)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
