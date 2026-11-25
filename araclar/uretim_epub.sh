#!/bin/bash
# Kitap üretimi: EPUB 3 (yeniden akışkan). Yazar Hakkında yok. Okur yazı tipi, boyut ve temayı değiştirebilir:
# metin rengi ve arka plan verilmez, ölçüler em ile; gömülü EB Garamond yalnızca varsayılandır.
# Kullanım: bash araclar/uretim_epub.sh <roman.md> <onsoz.md> <cikti.epub>
set -e
cd "$(dirname "$0")/.."
MD=$1; ONSOZ=$2; OUT=$3
ONAY=referanslar/chatgpt_v3/02_ONAYLI_METINLER
FONT=/usr/share/fonts/truetype/ebgaramond
T=$(mktemp -d)
cat > "$T/meta.yaml" <<YML
---
title:
- type: main
  text: İkinci Çekmece
- type: subtitle
  text: Roman
creator:
- role: author
  text: Durmuş Ali Dal
lang: tr
subject: Roman
rights: Yayın bilgileri ve telif künyesi baskı öncesinde kesinleştirilecektir.
---
YML
cat > "$T/epub.css" <<CSS
@font-face { font-family: "EB Garamond"; src: url("../fonts/EBGaramond12-Regular.ttf"); }
@font-face { font-family: "EB Garamond"; font-style: italic; src: url("../fonts/EBGaramond12-Italic.ttf"); }
body { font-family: "EB Garamond", Georgia, serif; line-height: 1.5; margin: 0; }
p { text-indent: 1.3em; margin: 0; text-align: justify; -webkit-hyphens: auto; hyphens: auto; widows: 2; orphans: 2; }
p.ilk, h1 + p, hr + p, .ithaf p, .kunye p { text-indent: 0; }
h1 { text-align: center; margin: 2.5em 0 1.8em; font-weight: normal; font-style: italic; font-size: 1.5em; line-height: 1.25; page-break-after: avoid; }
h1 .bno { display: block; font-style: normal; font-size: 0.5em; letter-spacing: 0.35em; margin-bottom: 0.6em; }
hr { border: none; text-align: center; margin: 1.2em 0; height: 1em; }
hr:after { content: "\2766"; }
.ithaf { text-align: center; font-style: italic; margin-top: 30%; }
.ithaf p { text-align: center; }
.kunye p { text-align: left; font-size: 0.85em; margin-bottom: 0.5em; }
section.title-page, .titlepage { text-align: center; }
h1.gizli { display: none; }
CSS
python3 - "$T" "$MD" "$ONSOZ" <<'PY'
import sys, re, pathlib
T = pathlib.Path(sys.argv[1]); md = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
onsoz = pathlib.Path(sys.argv[3]).read_text(encoding="utf-8").strip()
onay = pathlib.Path("referanslar/chatgpt_v3/02_ONAYLI_METINLER")
ROMA = ["", "I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV","XVI","XVII","XVIII","XIX","XX"]
md = re.sub(r"^# (\d+)\. (.+)$", lambda m: f'# <span class="bno">BÖLÜM {ROMA[int(m.group(1))]}</span> {m.group(2)} {{#b{m.group(1)}}}', md, flags=re.M)
md = re.sub(r"^\* \* \*$", "---", md, flags=re.M)
kun = [l.strip().lstrip("# ") for l in (onay/"KUNYE_TASLAK.md").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("<!--")]
on = ("# Künye {#kunye .unnumbered .unlisted .gizli epub:type=copyright-page}\n\n::: kunye\n" + "\n\n".join(kun) + "\n:::\n\n"
      "# İthaf {#ithaf .unnumbered .unlisted .gizli epub:type=dedication}\n\n::: ithaf\n" + (onay/"ITHAF.md").read_text(encoding="utf-8").strip() + "\n:::\n\n"
      "# Önsöz {#onsoz .unnumbered epub:type=preface}\n\n" + onsoz + "\n\n")
(T/"epub.md").write_text(on + md.rstrip() + "\n", encoding="utf-8")
PY
cp referanslar/chatgpt_v3/01_ONAYLI_TASARIM/02_ON_KAPAK.png "$T/kapak_on.png"
pandoc "$T/meta.yaml" "$T/epub.md" -f markdown+smart -t epub3 -o "$OUT" --toc --toc-depth=1 --split-level=1 \
  --css "$T/epub.css" --epub-cover-image="$T/kapak_on.png" --epub-title-page=true \
  --epub-embed-font="$FONT/EBGaramond12-Regular.ttf" --epub-embed-font="$FONT/EBGaramond12-Italic.ttf"
rm -rf "$T"
python3 -m epubcheck "$OUT" && echo "epubcheck: hata yok"
