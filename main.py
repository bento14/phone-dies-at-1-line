"""Phone Dies at 1%: One-Line Joke Contest.

`main.py` writes one single-line joke about the moment a phone hits 1%
battery and dies to /output/entry.txt.

The joke: the phone dies mid-text, cutting off "I'm almost—" — the
hurried goodbye text the brief names — and the punchline turns the
interruption into a compliment to the interruption itself: the
cliffhanger was better than whatever the text was going to say.
Lived-in panic (typing frantically at 1%), surprise turn (the dead
phone accidentally wrote a better ending than the writer), warm and
self-recognising (the joke is on the texter, not on anyone else).

Gate: the entry must be UTF-8 text of 1 to 140 characters, not only
white space, single line. This entry is 99 characters; the program
refuses to ship anything outside the gate.
"""

from pathlib import Path
import sys

JOKE = "My phone died at 1% as I typed 'I'm almost—' and honestly, the cliffhanger was better than my text."


def validate_entry(text: str) -> None:
    """Enforce the competition gate loudly: 1-140 chars, one line, not blank.

    A bad entry must fail here with a clear error and a non-zero exit,
    never silently write an invalid /output/entry.txt.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    validate_entry(JOKE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
