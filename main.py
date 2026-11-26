"""Texts From Your Future Self.

Writes a single text message from the writer's future self to
/output/entry.txt (UTF-8). Python 3.13 standard library only, no network.
"""

import os
from pathlib import Path

ENTRY = "Me, 2032: the email you just sent? Reply-all. Still apologising."

# Gate: the entry must be exactly one line, 1-200 characters, non-empty.
assert ENTRY, "entry must not be empty"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    text = ENTRY + "\n"
    out_path.write_text(text, encoding="utf-8")
    # Gate on what was actually written.
    written = out_path.read_text(encoding="utf-8")
    assert written == text, "written output differs from entry"
    assert written.rstrip("\n") == ENTRY, "output line differs from entry"
    assert 1 <= len(written.rstrip("\n")) <= 200, "output line out of range"


if __name__ == "__main__":
    main()
