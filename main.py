"""One-line entry: a text message from my dog."""

from pathlib import Path

MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")
LINE = (
    "hi. the vacuum moved again so i hid your left shoe for safety. "
    "the treat jar is empty, which feels connected. come home."
)


def check(text: str) -> str:
    """Return the entry only if it fits the one-line gate."""
    assert text == text.strip(), "entry must not have surrounding space"
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    return text


def main() -> None:
    entry = check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
