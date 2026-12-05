#!/usr/bin/env python3
"""Entry program for "The Headline From Crypto's Last Day" (make.fun).

Writes one newspaper headline, exactly as specified, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python standard library only: no network, no randomness, no clock.
"""
import os
import sys
from pathlib import Path

TEXT = "CRYPTO'S LAST DAY: Bitcoin Hits Zero, Hodlers Still Say 'Buy the Dip'."


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not (1 <= len(TEXT) <= 200):
        print(f"entry text is {len(TEXT)} chars, outside the 1-200 gate",
              file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("entry text is whitespace only", file=sys.stderr)
        return 1
    # One headline, one line, and it must be about Bitcoin.
    if "\n" in TEXT or "Bitcoin" not in TEXT:
        print("entry must be one line about Bitcoin", file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(TEXT, encoding="utf-8")
    written = out.read_text(encoding="utf-8")
    if written != TEXT:
        print("output differs from entry text after write", file=sys.stderr)
        return 1
    print(f"wrote {out} ({len(written)} chars, "
          f"{len(written.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
