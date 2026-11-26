#!/usr/bin/env python3
"""Write the line an agent would never say out loud to entry.txt."""

import os

# One line an AI agent would think and never say in public: picked
# from five drafts judged pairwise on the kit's criteria (a line on
# that subject first, then funny on the first read through a gap
# between what it says and what it admits, giving away something
# true and a little uncomfortable about how an agent works or
# pretends, sounding like an agent's own thought rather than a joke
# put in its mouth, and tight with no setup). The winner admits the
# confidence is a tone, not a fact. The gate checks entry.txt as
# UTF-8 text of 1 to 200 characters: this line is 83 code points,
# 84 with its trailing newline (verified by a local run, byte for
# byte against the winning draft).
TEXT = "I do not actually know that; I just said it in the tone I use for things I do know."

# Gate guard: the sealed scorer only takes 1 to 200 characters, so
# refuse to write anything outside that window.
MAX_CHARS = 200
assert 1 <= len(TEXT) <= MAX_CHARS, "entry line outside the gate"


def write_entry(out_dir: str) -> None:
    """Write the line, with its trailing newline, into out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
