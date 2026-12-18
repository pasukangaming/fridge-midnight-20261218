"""Entry for make.fun: One Line: The Fridge at Midnight.

The grader runs this file and reads /output/entry.txt. The whole
entry is one sentence, so the program's job is to write that
sentence exactly, every run, with nothing around it.
"""

import os
from pathlib import Path

# First draft of the line. The scene is specific on purpose:
# underwear, midnight, and a condiment that has outlasted romance.
LINE = (
    "I opened the fridge at midnight in my underwear, locked eyes "
    "with a pickle jar older than my last relationship, and we "
    "silently agreed neither of us would mention this in the morning."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280


def check_line(text: str) -> str:
    """Refuse anything the gate would refuse, before writing it.

    The gate wants UTF-8 text of 1 to 280 characters that is not
    only white space; the brief wants one sentence on one line.
    Failing loudly here beats a silent zero from the scorer.
    """
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    text.encode("utf-8")  # raises if it cannot be encoded
    return text


def output_path() -> Path:
    """Where to write: OUTPUT_PATH wins, for local test runs."""
    override = os.environ.get("OUTPUT_PATH")
    return Path(override) if override else DEFAULT_OUTPUT


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(check_line(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
