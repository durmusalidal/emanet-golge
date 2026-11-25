#!/usr/bin/env python3
"""Kitap Markdown'ı: ön sayfalar + kanonik roman metni (teslim/IKINCI_CEKMECE_FINAL.md) değiştirilmeden.
Kullanım: python3 araclar/uretim_md.py <roman.md> <onsoz.md|yok> <cikti.md>"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
ONAY = ROOT / "referanslar/chatgpt_v3/02_ONAYLI_METINLER"
roman, onsoz, out = sys.argv[1], sys.argv[2], sys.argv[3]
kun = [l.strip().lstrip("# ") for l in (ONAY / "KUNYE_TASLAK.md").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("<!--")]
parca = ["<!-- İkinci Çekmece: kitap düzeni. Ön sayfalardan sonra gelen roman metni teslim/IKINCI_CEKMECE_FINAL.md ile birebir aynıdır. -->",
         "", "<!-- Yarım başlık -->", "", "**İkinci Çekmece**", "",
         "<!-- İç kapak -->", "", "Durmuş Ali Dal", "", "**İkinci Çekmece**", "", "Roman", "",
         "<!-- Künye -->", "", *[l + "  " for l in kun], "",
         "<!-- İthaf -->", "", "*" + (ONAY / "ITHAF.md").read_text(encoding="utf-8").strip() + "*", ""]
if onsoz != "yok":
    parca += ["<!-- Önsöz (TASLAK: yazar onayı bekliyor) -->", "", "## Önsöz", "", pathlib.Path(onsoz).read_text(encoding="utf-8").strip(), ""]
parca += ["<!-- ROMAN METNİ BAŞLANGICI -->", ""]
metin = pathlib.Path(roman).read_text(encoding="utf-8")
pathlib.Path(out).write_text("\n".join(parca) + "\n" + metin, encoding="utf-8")
assert pathlib.Path(out).read_text(encoding="utf-8").endswith(metin)
print(out)
