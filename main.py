"""One-liner entry for make.fun: Restart Required to Update: The Honest One.

The entry is deliberately kept as one exact line. ``validate`` guards the
bounty limits before anything is written, so a careless edit fails loudly
instead of producing an over-length submission.
"""
import os

LINE = "Restart required to install updates — yes, right now, with 40 unsaved tabs open; no, 'Remind me tomorrow' was never a real option."
MAX_CHARS = 199
# No separate word limit for this bounty; character limit applies.
# The 40 unsaved tabs are the whole premise; guard them.
REQUIRED_WORDS = ("Restart required", "40 unsaved tabs")


def validate(line: str) -> str:
    """Return the trimmed line, raising if it breaks any bounty rule."""
    cleaned = line.strip()
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned and "\r" not in cleaned, "entry must be a single line"
    assert len(cleaned) <= MAX_CHARS, f"{len(cleaned)} chars exceeds {MAX_CHARS}"
    # Character count above is the binding constraint here.
    for word in REQUIRED_WORDS:
        assert word in cleaned, f"popup must mention {word}"
    return cleaned


def main() -> None:
    line = validate(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
