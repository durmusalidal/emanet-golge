#!/bin/bash
# Nihai teslim dosyalarını üretir: teslim/EMANET_GOLGE.{md,docx,pdf,epub}
set -e
cd "$(dirname "$0")/.."
SOFF=.claude/marketplace/document-skills/skills/docx/scripts/office/soffice.py
T=$(mktemp -d)
(cd araclar && python3 derle_md.py)
node araclar/derle_docx.js teslim/EMANET_GOLGE.md "$T/p1.docx"
(cd "$T" && timeout 300 python3 "$OLDPWD/$SOFF" --headless --convert-to pdf p1.docx >/dev/null 2>&1)
python3 - "$T/p1.pdf" "$T/sayfalar.json" <<'PY'
import sys,subprocess,re,json
pdf,out=sys.argv[1],sys.argv[2]
n=int(re.search(r"Pages:\s+(\d+)",subprocess.run(["pdfinfo",pdf],capture_output=True,text=True).stdout).group(1))
found=[]
for p in range(1,n+1):
    t=subprocess.run(["pdftotext","-f",str(p),"-l",str(p),"-layout",pdf,"-"],capture_output=True,text=True).stdout
    L=[l.strip() for l in t.splitlines() if l.strip()]
    if L and L[0]=="Emanet Gölge": L=L[1:]
    if len(L)>=2 and re.fullmatch(r"\d{1,2}",L[0]) and int(L[0])==len(found)+1: found.append(p-2)  # ön sayfalar: kapak + içindekiler
assert len(found)==18, found
json.dump(found,open(out,"w")); print("bölüm sayfaları:",found)
PY
node araclar/derle_docx.js teslim/EMANET_GOLGE.md teslim/EMANET_GOLGE.docx "$T/sayfalar.json"
zip -d teslim/EMANET_GOLGE.docx '*/' >/dev/null 2>&1 || true
(cd teslim && timeout 300 python3 "../$SOFF" --headless --convert-to pdf EMANET_GOLGE.docx >/dev/null 2>&1)
# EPUB
cat > "$T/meta.yaml" <<YML
---
title: Emanet Gölge
subtitle: Roman
lang: tr
---
YML
cat > "$T/epub.css" <<CSS
body { font-family: serif; line-height: 1.5; }
p { text-indent: 1.2em; margin: 0; text-align: justify; }
h1 { text-align: center; margin: 2em 0 1.5em; font-weight: normal; }
hr { border: none; text-align: center; margin: 1em 0; }
hr:after { content: "*   *   *"; }
CSS
sed 's/^\* \* \*$/---/' teslim/EMANET_GOLGE.md > "$T/epub.md"
pandoc "$T/meta.yaml" "$T/epub.md" -f markdown+smart -o teslim/EMANET_GOLGE.epub --toc --toc-depth=1 --split-level=1 --css "$T/epub.css" --metadata title="Emanet Gölge"
rm -rf "$T"
echo "== doğrulama"
python3 araclar/dogrula.py
