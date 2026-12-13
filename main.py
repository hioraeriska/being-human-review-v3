"""Write the one-line review of being human to entry.txt."""

import os
from pathlib import Path

LINE = "Cried at a soup commercial, then paid $19 for soup delivery to a house already full of soup — would human again ★★★★☆"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
