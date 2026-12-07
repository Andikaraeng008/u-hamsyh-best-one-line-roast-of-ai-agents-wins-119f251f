"""Roast of AI Agents entry: emit Sappo's chosen one-liner (124/160)."""

from pathlib import Path

ROAST = (
    "My agent is fully autonomous, provided I write the prompt, "
    "approve every step, fix its output, and applaud its independence."
)


def emit() -> None:
    assert 1 <= len(ROAST) <= 160
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ROAST, encoding="utf-8", newline="")


emit()
