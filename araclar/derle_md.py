#!/usr/bin/env python3
"""Bölümleri teslim/EMANET_GOLGE.md olarak birleştirir. Yalnızca roman metni."""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
from durum import PLAN  # aynı klasör
out = ["% Emanet Gölge", "% ", "", ""]
body = []
for p in PLAN:
    t = (ROOT / "bolumler" / f"{p}.md").read_text(encoding="utf-8").strip()
    body.append(t)
text = "\n\n".join(body) + "\n"
(ROOT / "teslim").mkdir(exist_ok=True)
(ROOT / "teslim" / "EMANET_GOLGE.md").write_text(text, encoding="utf-8")
print("teslim/EMANET_GOLGE.md:", len(re.findall(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû'’]+", re.sub(r"^#.*$", "", text, flags=re.M).replace("* * *",""))), "kelime")
