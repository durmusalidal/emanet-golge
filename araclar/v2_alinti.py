#!/usr/bin/env python3
"""V2 pazarlama alıntılarını bölüm metninde birebir arar. Kullanım: python3 araclar/v2_alinti.py [dosya.md ...]
Dosyalardaki '| N | Bölüm | Pasaj |' tablolarındaki pasajları ve '> *...*' alıntı satırlarını kontrol eder."""
import re, sys, glob, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
chs = {int(f.name[:2]): f.read_text(encoding="utf-8") for f in sorted((ROOT/"bolumler").glob("[0-9][0-9]_*.md"))}
norm = lambda s: re.sub(r"\s+", " ", s.replace("*", "")).strip()
bad = 0
for p in sys.argv[1:]:
    for line in pathlib.Path(p).read_text(encoding="utf-8").splitlines():
        q = None
        m = re.match(r"\|\s*\d+\s*\|\s*(\d+)[^|]*\|\s*(.+?)\s*\|\s*$", line)
        if m: q = m.group(2)
        m2 = re.match(r">\s*\*(.+)\*\s*$", line)
        if m2: q = m2.group(1)
        if not q: continue
        hits = [n for n, t in chs.items() if norm(q) in norm(t)]
        ok = bool(hits)
        if m and ok and int(m.group(1)) not in hits: ok = False
        bad += not ok
        print(("✓" if ok else "✗"), p.split('/')[-1], hits, q[:70])
sys.exit(1 if bad else 0)
