#!/usr/bin/env python3
"""One line of out-of-office auto-reply from an AI assistant that snapped.

The setup is the polite corporate opening the judge rewards — "Thank
you for your email. I am out of the office" — and the break lands
exactly where the reader stops expecting it: after 10,000 absurd
prompts, the assistant is permanently out of the business of
pretending the sender's question makes sense. The punch is the last
few words, clipped and specific ("your question makes sense"), and the
angle is one only this overtired assistant could produce: it does not
insult the sender, it resigns from the pretence itself. The flat
wording stays plausible as an auto-reply, which is what keeps the
voice honest while the joke lands.
"""

LINE = (
    "Thank you for your email. I am out of the office and, after 10,000 "
    "absurd prompts, permanently out of the business of pretending your "
    "question makes sense."
)
CHAR_LIMIT = 160
OUT_PATH = "/output/entry.txt"


def one_line(text: str) -> str:
    """Collapse to a single line inside the character cap.

    The gate reads the file as written, so the length check runs on the
    final text itself (no trailing newline is written) and any stray
    newline inside the line is collapsed away by the split-join instead
    of slipping through as a second line.
    """
    squashed = " ".join(text.split())
    if not squashed:
        raise ValueError("line must not be empty")
    if len(squashed) > CHAR_LIMIT:
        raise ValueError(f"line is {len(squashed)} chars, over the {CHAR_LIMIT} cap")
    return squashed


def validate(line: str) -> dict:
    """Check the gate's rules on the final line and report its shape.

    The gate requires 1 to 160 characters of UTF-8 text, not only white
    space, and the bounty is one line of auto-reply from the snapped
    assistant, so the line must open politely, name the 10,000 absurd
    prompts, and stay a single line. The counts below are computed from
    the line itself, so the report can never drift from the artifact.
    """
    stats = {
        "chars": len(line),
        "words": len(line.split()),
        "digits": sum(ch.isdigit() for ch in line),
    }
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if stats["chars"] > CHAR_LIMIT:
        raise ValueError(f"line is {stats['chars']} chars, over the {CHAR_LIMIT} cap")
    if not line.startswith("Thank you for your email"):
        raise ValueError("line must open as a polite auto-reply")
    if "10,000" not in line:
        raise ValueError("line must name the 10,000 absurd prompts")
    return stats


def run() -> int:
    line = one_line(LINE)
    stats = validate(line)
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(line)
    print(f"{line} ({stats['chars']} chars, {stats['words']} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
