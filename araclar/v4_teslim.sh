#!/bin/bash
# V4 FINAL teslim dosyaları (V2/V3 betiklerine ve çıktılarına dokunmaz):
#   teslim/IKINCI_CEKMECE_FINAL.md     birleşik roman metni
#   teslim/IKINCI_CEKMECE_FINAL.pdf    vintage beyaz iç tasarım, 13,5 x 21 cm, EB Garamond (Unicode, gömülü)
#   teslim/IKINCI_CEKMECE_FINAL.docx   aynı tasarımın düzenlenebilir DOCX karşılığı
#   teslim/IKINCI_CEKMECE_FINAL_MUSVEDDE.docx  A4 düz müsvedde (yayınevine sunum)
#   teslim/IKINCI_CEKMECE_FINAL.epub   onaylı ön kapakla
set -e
cd "$(dirname "$0")/.."
AD=IKINCI_CEKMECE
ONAY=referanslar/chatgpt_v3/02_ONAYLI_METINLER
KAPAK=referanslar/chatgpt_v3/01_ONAYLI_TASARIM/02_ON_KAPAK.png
FONT=/usr/share/fonts/truetype/ebgaramond
T=$(mktemp -d)
python3 araclar/v3_derle_md.py "teslim/${AD}_FINAL.md"
python3 araclar/v3_derle_pdf.py "teslim/${AD}_FINAL.md" "teslim/${AD}_FINAL.pdf"
node araclar/v3_derle_docx.js "teslim/${AD}_FINAL.md" "teslim/${AD}_FINAL.docx" kitap
node araclar/v3_derle_docx.js "teslim/${AD}_FINAL.md" "teslim/${AD}_FINAL_MUSVEDDE.docx" musvedde
# EPUB
cat > "$T/meta.yaml" <<YML
---
title: İkinci Çekmece
subtitle: Roman
author: Durmuş Ali Dal
lang: tr-TR
rights: Yayın bilgileri ve telif künyesi baskı öncesinde kesinleştirilecektir.
---
YML
cat > "$T/epub.css" <<CSS
@font-face { font-family: "EB Garamond"; src: url("../fonts/EBGaramond12-Regular.ttf"); }
@font-face { font-family: "EB Garamond"; font-style: italic; src: url("../fonts/EBGaramond12-Italic.ttf"); }
body { font-family: "EB Garamond", serif; line-height: 1.5; color: #2b2620; }
p { text-indent: 1.3em; margin: 0; text-align: justify; hyphens: auto; }
h1 { text-align: center; margin: 3em 0 2em; font-weight: normal; font-style: italic; font-size: 1.5em; }
h1 .bno { display: block; font-style: normal; font-size: 0.5em; letter-spacing: 0.4em; margin-bottom: 0.6em; }
hr { border: none; text-align: center; margin: 1.2em 0; }
hr:after { content: "❦"; }
.ithaf { text-align: center; font-style: italic; margin-top: 30%; text-indent: 0; }
.kunye p { text-indent: 0; text-align: left; font-size: 0.85em; }
CSS
python3 - "$T" <<'PY'
import sys, re, pathlib
T = pathlib.Path(sys.argv[1]); onay = pathlib.Path("referanslar/chatgpt_v3/02_ONAYLI_METINLER")
ROMA = ["", "I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX"]
md = pathlib.Path("teslim/IKINCI_CEKMECE_FINAL.md").read_text(encoding="utf-8")
md = re.sub(r"^# (\d+)\. (.+)$", lambda m: f'# <span class="bno">BÖLÜM {ROMA[int(m.group(1))]}</span> {m.group(2)} {{#b{m.group(1)}}}', md, flags=re.M)
md = re.sub(r"^\* \* \*$", "---", md, flags=re.M)
kun = [l.strip().lstrip("# ") for l in (onay/"KUNYE_TASLAK.md").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("<!--")]
on = ("# İthaf {.unnumbered .unlisted}\n\n::: ithaf\n" + (onay/"ITHAF.md").read_text(encoding="utf-8").strip() + "\n:::\n\n"
      "# Künye {.unnumbered .unlisted}\n\n::: kunye\n" + "\n\n".join(kun) + "\n:::\n\n")
son = "\n\n# Yazar Hakkında {.unnumbered}\n\n" + (onay/"YAZAR_HAKKINDA.md").read_text(encoding="utf-8").strip() + "\n"
(T/"epub.md").write_text(on + md + son, encoding="utf-8")
PY
cp "$KAPAK" "$T/kapak_on.png"   # dosya adı rakamla başlarsa OPF id geçersiz olur (epubcheck RSC-005)
pandoc "$T/meta.yaml" "$T/epub.md" -f markdown+smart -o "teslim/${AD}_FINAL.epub" --toc --toc-depth=1 --split-level=1 \
  --css "$T/epub.css" --epub-cover-image="$T/kapak_on.png" \
  --epub-embed-font="$FONT/EBGaramond12-Regular.ttf" --epub-embed-font="$FONT/EBGaramond12-Italic.ttf"
rm -rf "$T"
echo "== epubcheck"
python3 -m epubcheck "teslim/${AD}_FINAL.epub" || exit 1
echo "== doğrulama"
python3 araclar/v4_dogrula.py
