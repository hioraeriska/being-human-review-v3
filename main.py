import os
from pathlib import Path

line = "Cried at a soup commercial, then paid $19 for soup delivery to a house already full of soup — would human again ★★★★☆"
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
print(line)
