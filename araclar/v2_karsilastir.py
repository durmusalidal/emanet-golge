#!/usr/bin/env python3
"""V1 (teslim/v1/EMANET_GOLGE.md) ile V2 bölümlerini aynı yöntemle karşılaştırır; Markdown tablo basar."""
import re, sys, glob, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from sayim import olc, PHR
ROOT = pathlib.Path(__file__).resolve().parent.parent
v1 = (ROOT/"teslim/v1/EMANET_GOLGE.md").read_text(encoding="utf-8")
v2 = "\n\n".join(f.read_text(encoding="utf-8") for f in sorted((ROOT/"bolumler").glob("[0-9][0-9]_*.md")))
def chapters(t):
    parts = re.split(r"^(# \d+\. .+)$", t, flags=re.M)
    return [(parts[i].strip("# ").strip(), olc(parts[i+1])[0]) for i in range(1, len(parts), 2)]
a1, b1, f1 = olc(v1); a2, b2, f2 = olc(v2)
print("| Ölçüm | V1 | V2 | Fark |\n|---|---|---|---|")
print(f"| Kelime (Yöntem A) | {a1} | {a2} | {a2-a1:+} |\n| Kelime (Yöntem B) | {b1} | {b2} | {b2-b1:+} |")
c1, c2 = chapters(v1), chapters(v2)
print(f"| Bölüm sayısı | {len(c1)} | {len(c2)} | {len(c2)-len(c1):+} |")
for k in [x[1] for x in []]: pass
L1=[n for _,n in c1]; L2=[n for _,n in c2]
print(f"| Bölüm uzunluğu (en kısa–en uzun) | {min(L1)}–{max(L1)} | {min(L2)}–{max(L2)} | |")
print(f"| Ortalama bölüm uzunluğu | {sum(L1)//len(L1)} | {sum(L2)//len(L2)} | |")
for p in PHR: print(f"| \"{p}\" | {f1[p]} | {f2[p]} | {f2[p]-f1[p]:+} |")
print("\n| V2 bölüm | Kelime |\n|---|---|")
for t, n in c2: print(f"| {t} | {n} |")
