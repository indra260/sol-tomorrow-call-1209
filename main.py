"""SOL Tomorrow v2: one exact price call, one catalyst, one invalidation.

The call is fixed in this file so every run writes byte-identical output.
It fades the third rejection of the $63.00-$63.27 ceiling (9 Dec 2026 high
$63.27, last $62.26 at 22:36 UTC) because two named desks, FalconX and
Wintermute, received 811,719 SOL from Samani-linked wallets in the ten
days to 7 Dec. Unlike v1 it states its invalidation level in the sentence.
See DUEL.md for the twelve-candidate duel behind the choice.
"""

import os
from pathlib import Path

ENTRY = (
    "SOL closes tomorrow, Thursday, at $59.38 as FalconX and Wintermute "
    "work 811,719 Samani-linked SOL into the $63.27 squeeze; above "
    "$63.27, I am wrong."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 characters, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end as a complete sentence"
    assert ". " not in text, "entry must be one sentence, not several"
    assert "$59.38" in text and "tomorrow, Thursday" in text, "call needs level and day"
    assert "811,719" in text, "call needs its single named catalyst"
    assert "I am wrong" in text, "call needs its invalidation level"

    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
