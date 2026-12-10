"""One Line, One Whole Story.

Writes one line (<=240 chars) to /output/entry.txt and prints it.
Override the output path with the ENTRY_OUTPUT environment variable.
"""

import os
import sys

LINE = (
    "Every morning, old Tomas left two cups of tea on the wall for the "
    "wife he'd buried; the first morning he left only one, a second cup "
    "was already steaming beside it."
)


def write_entry(text: str) -> None:
    """Write the entry text, never crashing on filesystem problems."""
    if not (1 <= len(text) <= 240) or not text.strip():
        raise ValueError("entry must be 1-240 non-blank characters")
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text)
        try:
            os.chmod(out, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out}: {exc}", file=sys.stderr)


def main() -> int:
    write_entry(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
