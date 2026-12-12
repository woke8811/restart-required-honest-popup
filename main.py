"""Write a one-line restart-required popup message to the entry output."""

import os

LINE = (
    "Restart required to install updates — yes, right now, with 40 unsaved "
    "tabs open; no, 'Remind me tomorrow' was never a real option."
)
MAX_CHARS = 199
REQUIRED_WORDS = ("Restart required", "updates", "40 unsaved tabs", "Remind me tomorrow")


def validate(text):
    """Check that the line satisfies the entry constraints."""
    assert text, "line must not be empty"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert len(text) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"
    assert text == text.strip(), "line must not have surrounding whitespace"
    assert text.endswith("."), "line must end with a full stop"
    assert 1 <= len(text.split()) <= 30, "line must stay within 30 words"
    for word in REQUIRED_WORDS:
        assert word in text, f"required phrase missing: {word}"


def main():
    validate(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
