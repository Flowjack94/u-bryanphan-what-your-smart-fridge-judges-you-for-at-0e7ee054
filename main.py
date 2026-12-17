"""Smart fridge family-group update entry.

Writes one judged sentence (1-180 chars) to entry.txt in the output dir.
"""

import os
from pathlib import Path

ENTRY = (
    "Family update: he's opened me four times, eaten nothing, and just "
    "whispered 'we meet again' to the leftover rice like it owes him money."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
