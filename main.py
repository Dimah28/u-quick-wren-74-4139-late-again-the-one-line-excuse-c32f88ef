#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one sentence, the funniest excuse for arriving late, to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
Deterministic: the same bytes on every run. Python stdlib only.
"""

import os

ENTRY = (
    "The lift stopped between floors, so I spent twenty minutes "
    "apologising to my reflection before realising it was a window."
)


def validate_entry(text: str) -> None:
    """Gate: one sentence, 1-140 chars, no newline, ends with a full stop.
    Mirrors the sealed scorer's gate so an invalid entry never ships."""
    if not 1 <= len(text) <= 140:
        raise SystemExit("entry must be 1-140 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if "\n" in text or text.strip() != text:
        raise SystemExit("entry must be a single clean line")


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)
    # Read back and verify the exact bytes landed.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise SystemExit("entry.txt bytes differ from ENTRY")


if __name__ == "__main__":
    main()
