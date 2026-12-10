"""SOL Tomorrow v3: one exact price call, one catalyst, one invalidation.

The call is fixed in this file so every run writes byte-identical output.
It replaces the v2 line for the Thursday final: v2 said "tomorrow,
Thursday" and leaned on Samani-linked flow last seen on 7 Dec, while
Thursday's tape faded from $62.41 toward $60.71 and Wednesday's ETF
print showed Bitwise's BSOL as the sole seller in a $9.39M outflow,
the second straight session of redemptions. The target, $59.12, sits
under the 8 Dec close of $59.70 and above the 9 Dec low of $58.88.
See DUEL.md for the twelve-candidate duel behind the choice.
"""

import os
from pathlib import Path

ENTRY = (
    "SOL closes tomorrow, Friday, at $59.12 as BSOL, sole seller in "
    "Wednesday's $9.39M ETF outflow, keeps redeeming into the $62.41 "
    "fade; above $62.41, I am wrong."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 characters, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end as a complete sentence"
    assert ". " not in text, "entry must be one sentence, not several"
    assert "$59.12" in text and "tomorrow, Friday" in text, "call needs level and day"
    assert "$9.39M" in text and "BSOL" in text, "call needs its single named catalyst"
    assert "I am wrong" in text, "call needs its invalidation level"
    assert len(text) == 158, f"v3 line is pinned at 158 characters, got {len(text)}"

    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
