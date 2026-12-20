"""Entry: toddler's one-line negotiation (<=120 chars).

Judge wants a funny toddler-voice line negotiating bedtime, so the
entry uses toddler logic (eyes "practicing") as leverage for one
more story instead of a generic "five more minutes" plea.
"""
from pathlib import Path

ENTRY = (
    "I'm not sleepy, my eyes are just practicing being closed — "
    "one more story and they'll learn."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 120


def validate(text: str) -> str:
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "story" not in text.lower():
        raise ValueError("entry must negotiate for one more story")
    if text != text.strip():
        raise ValueError("entry must not carry padding whitespace")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"toddler-negotiation ready final v4 ({len(final)} chars): {final}")


if __name__ == "__main__":
    main()
