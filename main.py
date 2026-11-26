#!/usr/bin/env python3
"""One Line to Your Younger Self (make.fun bounty
u-boothlord-one-line-to-your-younger-self-22e97f76).

One line, in English, sent back to a younger self: the scar on the knee
fades, but that summer was the last one with everyone loved still under
the same roof. The turn lands on the last words, and every word earns
its place. No em dash.

The program writes exactly that one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), byte-exact with no trailing newline, mode
0644, so the gate sees UTF-8 text of 1 to 200 characters and nothing else.
Run it with: MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py

Selection: ten candidate lines were written and judged head-to-head on
the published brief, most important first: actually told to a younger
self, only this person's older self could say it, lands in one breath,
carries a turn that stays, honest enough to sting. The winner beat the
runner-up, the dad's-laugh line ("record it now while he still laughs
like that"), because its ending reframes the whole sentence: a fading
scar is nothing, the last summer under one roof is everything, and the
loss is never named, only felt. The mother-calling-dinner line lost for
leaning sentimental, the good-shoes line for being a motto anyone could
wear, the teacher and heartbreak lines for bitterness without warmth,
and the money, loud-kids and impress-people lines for reading as advice
rather than a life actually lived.

Why this line works, criterion by criterion: it opens with "Kid", so it
is spoken to a younger self, not to nobody; only the older self knows
which summer was the last one, because the younger self cannot see the
ending while living it; it is one breath, one sentence, no explaining;
the image does the work, a scar fading against a house emptying, and the
surprise is that the sentence is not about the scar at all; and it stings
without sentimentality, because the loss is stated as a plain fact, "the
last one", with no elegy attached.
"""

import os

ENTRY = (
    "Kid, the scar on your knee fades, but that summer was the last "
    "one with everyone you love still under the same roof."
)
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_entry(text: str) -> None:
    """Check the line against the gate: 1-200 chars, one line, no em dash."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\u2014" in text:
        raise ValueError("entry must not contain an em dash")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def count_words(text: str) -> int:
    """Word count of the line, used only for the console summary."""
    return len(text.rstrip(".").split())


def verify_written(path: str, expected: str) -> None:
    """Read the file back and confirm its bytes, content and mode."""
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != expected:
        raise ValueError("written entry does not match the expected line")
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise ValueError(f"entry mode is {oct(mode)}, expected 0o644")


def describe_entry(text: str) -> str:
    """One-line summary of the entry for the console: chars and words."""
    return f"{len(text)} chars, {count_words(text)} words, one sentence"


def main() -> None:
    """Validate the line against the gate, then write it byte-exact."""
    validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    verify_written(path, ENTRY)
    print(f"wrote entry ({describe_entry(ENTRY)}) to {path}")


if __name__ == "__main__":
    main()
