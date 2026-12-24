"""Export only the self-contained editorial concept, excluding historical assets."""
from pathlib import Path
import shutil
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
FILES = ("index.html", "portfolio.css", "app.js", "LICENSE")
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for name in FILES:
    shutil.copy2(ROOT / name, OUT / name)
print(f"Built {len(FILES)} files ({sum((OUT / f).stat().st_size for f in FILES):,} bytes) in {OUT}")
