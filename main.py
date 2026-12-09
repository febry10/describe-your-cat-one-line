"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing a cat to ``/output/entry.txt`` (or
``$MAKEFUN_OUTPUT_DIR/entry.txt`` when set).

The line is one exact, true-to-life detail delivered deadpan: every
morning at 4 a.m. the cat sits on the speaker's chest and stares until
the speaker admits the food bowl is only half empty. No generic
"cute and fluffy" line, no stock cat cliche, no mocking punchline —
just a sharp, specific ritual any cat owner will recognise at once,
that still sounds like something a real person could say about their
own cat.

Python standard library only, deterministic, no network access.
"""

import hashlib
import os
import sys

LINE = (
    "Every morning at 4 a.m. my cat sits on my chest and stares at me "
    "until I admit the food bowl is only half empty."
)

# sha256 of the exact bytes entry.txt must contain (LINE + one newline).
# Placeholder: replaced with the real digest after the first run.
EXPECTED_SHA256 = "201bf449115c78077ebc9e1861a292f6dfb8cba0d3e4e5793221be94397ec72d"


def main() -> int:
    if not LINE.strip():
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > 200:
        print(
            "error: line is %d characters, over the 200 limit" % len(LINE),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Read the file back and confirm it is byte-identical to the line
    # plus one trailing newline, so a silent write failure or an
    # encoding surprise can never ship a wrong entry.
    with open(output_path, "rb") as handle:
        written_bytes = handle.read()
    if written_bytes != (LINE + "\n").encode("utf-8"):
        print("error: entry.txt does not match the line", file=sys.stderr)
        return 1

    # Pin the exact output bytes with a sha256 check, so even a
    # one-byte drift (encoding, newline, stray space) fails loudly
    # instead of shipping a subtly different entry.
    digest = hashlib.sha256(written_bytes).hexdigest()
    if digest != EXPECTED_SHA256:
        print("error: entry.txt sha256 mismatch: %s" % digest, file=sys.stderr)
        return 1

    print("Wrote %d characters to %s" % (len(LINE), output_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
