"""SOL Tomorrow: one exact price call, one catalyst, one sentence.

The call is fixed in this file so every run writes byte-identical output.
It was anchored to the verified 9 Dec 2026 tape (see DUEL.md): SOL squeezed
to a $63.27 intraday high while a named treasury holder's 636,000 SOL sat
at an OTC desk, so the entry fades the squeeze instead of chasing it.
"""

import os
from pathlib import Path

ENTRY = (
    "SOL closes tomorrow, Thursday, at $59.38 as FalconX works Forward "
    "Industries' 636,000 SOL into the $63.27 squeeze and the chase bid "
    "runs out."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 characters, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end as a complete sentence"
    assert ". " not in text, "entry must be one sentence, not several"
    assert "$59.38" in text and "tomorrow" in text, "call needs level and day"
    assert "636,000 SOL" in text, "call needs its single named catalyst"

    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
