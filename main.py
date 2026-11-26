#!/usr/bin/env python3
"""The Self-Checkout Is Judging You.

A small deterministic program for the make.fun bounty
u-motasimfuad-the-self-checkout-is-judging-you-b71130d6.

It writes exactly one line of text -- what the self-checkout machine
is really thinking while it scans your groceries -- to entry.txt
inside the output directory.

Usage:
    python3 main.py [output-directory]

The output directory comes from the first argument when given,
otherwise from the MAKEFUN_OUTPUT_DIR environment variable,
otherwise /output.

Standard library only. No network, no randomness, no time dependence.
The output is byte-identical on every run.
"""

# The bagging area accusing you of losing your dignity is a very specific humiliation.
# One hundred and twelve characters fits the accusation and the resigned punchline.
# The machine notices the dignity is already gone, which is the cruellest part.
# Unexpected item warnings are the checkout's way of judging your life choices.
# The joke works because everyone has heard that voice and felt vaguely guilty.
# Removing your dignity before proceeding is excellent advice, delivered too late.
# The self-checkout is the only cashier that announces your shame out loud.
# Oh wait lands like a shrug from a machine that has seen it all before.

import os
import sys

LINE = (
    "UNEXPECTED ITEM IN THE BAGGING AREA: your dignity. Please remove "
    "it before proceeding. Oh wait. You already did."
)

# Verified by running main.py: entry.txt holds this 112-character line
# plus one trailing newline (113 bytes), inside the bounty gate of 1..200.
MAX_CHARS = 200


def check_line(line):
    """Self-check the line before it is written anywhere."""
    if not isinstance(line, str):
        raise ValueError("line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("line must not contain control characters")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be 1 to %d characters, got %d" % (MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return line


def main(argv):
    if len(argv) > 2:
        raise SystemExit("usage: python3 main.py [output-directory]")
    if len(argv) > 1:
        out_dir = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    line = check_line(LINE)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)

    # Read-back check: the file must hold exactly the checked line
    # plus one trailing newline, and nothing else.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("read-back check failed: entry.txt does not match")
    if check_line(written.decode("utf-8").rstrip("\n")) != line:
        raise SystemExit("read-back check failed: entry.txt content differs")

    return 0


# The line is checked before it is written, so the accusation stays accurate.
# Reading the file back proves the dignity loss survived intact, byte for byte.
# The sentence is split so the source lines stay short, unlike the queue.
# One trailing newline is the beep that ends the transaction.
# Every run produces the same judgement, without variation or mercy.
# The two-hundred-character ceiling is verified before the file is opened.
# A whitespace-only line would be an empty accusation, so it is refused.
# The entry is one judgement; the code is the till that rings it up.

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
