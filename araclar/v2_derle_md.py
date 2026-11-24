#!/usr/bin/env python3
"""V2: bölümleri teslim/<AD>_V2.md olarak birleştirir. Yalnızca roman metni."""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
out = sys.argv[1] if len(sys.argv) > 1 else "teslim/IKINCI_CEKMECE_V2.md"
files = sorted((ROOT / "bolumler").glob("[0-9][0-9]_*.md"))
text = "\n\n".join(f.read_text(encoding="utf-8").strip() for f in files) + "\n"
(ROOT / out).parent.mkdir(exist_ok=True)
(ROOT / out).write_text(text, encoding="utf-8")
w = len(re.findall(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû'’]+", re.sub(r"^#.*$", "", text, flags=re.M).replace("* * *", "")))
print(out, len(files), "bölüm,", w, "kelime")
