#!/usr/bin/env python3
"""Write one tiny invented holiday to /output/entry.txt.

Gate (from the competition kit): UTF-8 text of 1 to 140 characters,
not only whitespace. The output path can be overridden with the
ENTRY_OUTPUT environment variable for local testing.

Usage:
    python3 main.py           validate ENTRY and write it to the output path
    python3 main.py --check   validate ENTRY and print its character
                              count, without writing any file
"""

import os
import sys
import unicodedata

ENTRY = (
    "Spoon Twin Day: wave at your tiny upside-down twin in a spoon; "
    "they're doing great too."
)


def validate(entry: str) -> str:
    """Return the entry unchanged if it passes the gate, else raise.

    Beyond the kit gate (1-140 UTF-8 characters, not only whitespace),
    this rejects every control character (Unicode category Cc: the C0
    range U+0000-U+001F, DEL U+007F, and the C1 range U+0080-U+009F).
    That subsumes the old single-line check for "\\n" and "\\r" and also
    catches tabs, NUL bytes, escape sequences, and similar characters
    that would corrupt a one-line plain-text entry.
    """
    if not isinstance(entry, str):
        raise ValueError(f"entry must be text, got {type(entry).__name__}")
    for char in entry:
        if unicodedata.category(char) == "Cc":
            raise ValueError(
                "entry must be a single line of printable text; "
                f"found control character U+{ord(char):04X}"
            )
    if not 1 <= len(entry) <= 140:
        raise ValueError(
            f"entry must be 1 to 140 characters, got {len(entry)}"
        )
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return entry


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args not in ([], ["--check"]):
        print("usage: python3 main.py [--check]", file=sys.stderr)
        return 2
    try:
        entry = validate(ENTRY)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    if args == ["--check"]:
        # Validation only: report the length, write nothing.
        print(f"ok: {len(entry)} characters (gate: 1-140)")
        return 0
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
