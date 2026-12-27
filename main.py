#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent — a make.fun entry.

The router's excuse: it did not fail, it intervened. The last
percent of any download is just an installer begging to add
toolbars, and this router has watched its owner click yes
before. Smug, protective, and entirely unrepentant.
"""

import os

ENTRY = (
    "I stopped at 99% because the last 1% is just the installer "
    "asking about three toolbars, and I could not watch you "
    "click 'yes' to all of them again."
)

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the router's excuse, exactly as the judge reads it."""
    return ENTRY


def validate(text: str) -> None:
    """Fail loudly if the line would break the gate or the brief.

    Gate: UTF-8 text of 1 to 180 characters, not only white space.
    Brief: one line in the router's own voice, at the 99% moment,
    sidestepping the stock bill/microwave/sorry jokes — so the
    line must keep its beats: the stop, the installer, the
    toolbars, and the owner's history of clicking yes.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, with no line breaks")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    required = {
        "the 99% moment": "stopped at 99%",
        "the culprit": "the installer",
        "the specific shame": "three toolbars",
        "the payoff": "click 'yes' to all of them again",
    }
    missing = [name for name, needle in required.items() if needle not in text]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))
    for stock in ("microwave", "bill", "sorry"):
        if stock in text.lower():
            raise ValueError(f"entry leans on the stock joke: {stock}")


def main() -> None:
    text = entry_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read it back the way the sealed scorer will: raw bytes that
    # must decode as UTF-8 and hold the same single line.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != text:
        raise ValueError("written entry does not match the validated line")
    validate(written)
    print(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
