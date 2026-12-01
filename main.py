#!/usr/bin/env python3
"""The Useless Invention Pitch Tank.

Writes a single original pitch line (123 characters) to
/output/entry.txt. Deterministic: the same line every run.

The line is written by hand for this bounty: it names a made-up
invention (Umbrella 2.0), gives it the plain everyday job of keeping
you dry, and follows the absurdity through deadpan - it opens the
instant it rains, in your bag, in the car, at 3 a.m., and has never
once kept anyone dry. Spoken to an investor, straight-faced, closing
on its strongest beat.
"""
import os

LINE = (
    "Meet Umbrella 2.0: it opens the instant it rains \u2014 in your bag, "
    "in the car, at 3 a.m. \u2014 and has never once kept anyone dry."
)


def main() -> None:
    # The pitch must stay a single line: a stray newline would break
    # the competition's one-line gate, so fail fast before writing.
    assert "\n" not in LINE and "\r" not in LINE, "pitch must be one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify: exactly one line, 123 characters,
    # valid UTF-8, no trailing newline or extra bytes.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, f"entry mismatch: {len(written)} chars, expected 123"
    assert 1 <= len(written) <= 200
    assert written.strip() == written
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
