"""A text message, supposedly from the dog left home alone.

The humour comes from the dog reporting household incidents in a
flat, lowercase voice, as if hiding a shoe were a sensible safety
measure and an empty treat jar were evidence in an investigation.
This module stores that message as one constant and validates its
shape before printing: short sentences, lowercase opening, no line
breaks, and the two props the joke depends on still present.
"""

ENTRY = (
    "hi. the vacuum moved again so i hid your left shoe for safety. "
    "the treat jar is empty, which feels connected. come home."
)
MIN_WORDS = 18
MAX_WORDS = 30
MAX_CHARS = 160
EXPECTED_SENTENCES = 4
REQUIRED_PHRASES = ("vacuum", "left shoe", "treat jar", "come home")


def sentences(text: str) -> list[str]:
    """Split ``text`` into its non-empty full-stop sentences."""
    return [part.strip() for part in text.split(".") if part.strip()]


def validate_single_line(text: str) -> list[str]:
    """Collect problems that would stop the text being one line."""
    errors: list[str] = []
    if not text.strip():
        errors.append("entry must not be empty")
    if "\n" in text or "\r" in text:
        errors.append("entry must stay on a single line")
    if text != text.strip():
        errors.append("entry must not have surrounding whitespace")
    if "  " in text:
        errors.append("entry must not contain double spaces")
    return errors


def validate_entry(text: str) -> list[str]:
    """Check length, word count, casing, and required phrases."""
    errors = validate_single_line(text)
    count = len(text.split())
    if not MIN_WORDS <= count <= MAX_WORDS:
        errors.append(f"word count {count} outside {MIN_WORDS}-{MAX_WORDS}")
    if len(text) > MAX_CHARS:
        errors.append(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.lower():
        errors.append("the dog types entirely in lowercase")
    parts = sentences(text)
    if len(parts) != EXPECTED_SENTENCES or max(map(len, parts), default=0) > 60:
        errors.append(f"expected {EXPECTED_SENTENCES} sentences, each under 61 chars")
    for phrase in REQUIRED_PHRASES:
        if phrase not in text:
            errors.append(f"missing required phrase: {phrase!r}")
    return errors


def main() -> None:
    """Validate the dog's message, then print it exactly once."""
    errors = validate_entry(ENTRY)
    if errors:
        raise ValueError("; ".join(errors))
    print(ENTRY)


if __name__ == "__main__":
    main()
