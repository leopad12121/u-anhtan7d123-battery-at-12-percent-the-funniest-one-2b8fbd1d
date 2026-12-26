#!/usr/bin/env python3
"""Write the battery's one-line excuse to /output/entry.txt.

The competition asks for one line of 140 characters or fewer: the
excuse a phone battery gives its owner for dying at 12 percent.
Eight candidates were drafted (see CANDIDATES.md); the winner gives
the battery a policy — the last 12 percent was an emergency fund,
and the owner's 3 a.m. text to an ex did not qualify. The specific
hour and the bureaucratic verdict keep it concrete instead of a
stock low-battery pun, and "qualify" does the last word's work.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for local
tests; by default the entry is written to /output/entry.txt.
"""

import os
from pathlib import Path

MESSAGE = (
    "My last 12 percent was an emergency fund, and your 3 a.m. "
    "text to your ex did not qualify."
)


def main() -> None:
    assert "\n" not in MESSAGE, "entry must be a single line"
    assert MESSAGE.strip(), "entry must not be only white space"
    assert 1 <= len(MESSAGE) <= 140, f"length {len(MESSAGE)} outside 1-140"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(MESSAGE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
