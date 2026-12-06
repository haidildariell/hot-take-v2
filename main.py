"""Hot Take v2 entry writer.

Writes one single-sentence hot take about AI coding agents to
/output/entry.txt. Pure standard library, deterministic, writes only
to /output. The text is validated against the competition gate
(1-199 characters, non-blank, exactly one sentence) before writing.
"""

from pathlib import Path

CHAMPION_TEXT = (
    "Prompt engineering is the new job title for people whose real skill "
    "is arguing with a slot machine until it pays."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 199


def build_text() -> str:
    """Return the entry text exactly as drafted, no trailing newline."""
    return CHAMPION_TEXT


def validate(text: str) -> None:
    """Assert the text satisfies the competition gate."""
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
    )
    assert text.strip(), "entry must not be only whitespace"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert text.endswith("."), "entry must end with a single period"
    assert "\n" not in text, "entry must be a single line"


def write_entry(text: str) -> None:
    """Write the validated text to /output/entry.txt as UTF-8."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


def main() -> None:
    text = build_text()
    validate(text)
    write_entry(text)


if __name__ == "__main__":
    main()
