"""A cold little text, sent in the blue hour.

The fridge does not accuse; it keeps receipts. A timestamp, a fifth
visit, a whispered alibi to the cheese -- then tomorrow's lunch,
eaten standing in the light everyone pretends is not a stage.
"""

import os
from pathlib import Path

LINE = "u up? It's 3:07am — visit five. You told the cheese 'just water,' then ate tomorrow's lunch in my light, straight from the tub."


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    assert "3:07am" in LINE  # unmistakably a 3am text from the fridge
    out = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
