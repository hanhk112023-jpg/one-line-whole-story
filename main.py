"""One line, one whole story.

A widower, two cups of tea, forty years of habit -- and one morning
that quietly breaks the pattern. This module simply hands that line
to whoever is listening: the terminal, and the entry file.
"""

import os
import sys

LINE = (
    "For forty years Tomas left two cups of tea on the wall for his buried wife; "
    "the first morning he left only one, a second was already steaming beside it."
)
LIMIT = 240


class EntryProblem(Exception):
    """Raised when the story does not fit the brief."""


def verify(story: str) -> str:
    """Return the story unchanged once it proves non-blank and in budget."""
    if not story or not story.strip():
        raise EntryProblem("story is blank")
    if len(story) > LIMIT:
        raise EntryProblem(f"story runs {len(story)} chars; cap is {LIMIT}")
    return story


def save(story: str) -> None:
    where = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(os.path.abspath(where))
        os.makedirs(parent, exist_ok=True)
        with open(where, "w", encoding="utf-8") as fh:
            fh.write(story)
            fh.write("\n")
        try:
            os.chmod(where, 0o644)
        except OSError:
            pass
    except OSError as problem:
        print(f"warning: could not save entry to {where}: {problem}", file=sys.stderr)


def run() -> int:
    story = verify(LINE)
    save(story)
    print(story)
    return 0


if __name__ == "__main__":
    sys.exit(run())
