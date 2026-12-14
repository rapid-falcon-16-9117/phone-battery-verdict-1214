"""Emit the battery's final verdict as a single line of plain text."""

import os
from pathlib import Path

# The whole entry: a weary battery at 3%, one specific everyday waste,
# and the punchline saved for the very last word.
VERDICT = (
    "You spent my last 20% comparing air fryers for 2027; "
    "I'm dying at 3% for a hypothetical chicken."
)


def destination() -> Path:
    """Where the harness expects entry.txt to land."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_limits(line: str) -> None:
    """Guard the gate rules: 1-200 chars, and the brief's 25-word cap."""
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, gate is 1-200"
    words = len(line.split())
    assert words <= 25, f"entry is {words} words, brief caps at 25"
    assert "\n" not in line, "entry must stay a single sentence on one line"


def main() -> None:
    check_limits(VERDICT)
    target = destination()
    target.write_text(VERDICT + "\n", encoding="utf-8")
    print(f"wrote {len(VERDICT)} chars to {target}")


if __name__ == "__main__":
    main()
