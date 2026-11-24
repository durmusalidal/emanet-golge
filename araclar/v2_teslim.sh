#!/bin/bash
# V2 teslim dosyaları: teslim/<AD>_V2.{md,docx,pdf,epub}  (PDF 13,5 x 21 cm)
set -e
cd "$(dirname "$0")/.."
AD=${AD:-IKINCI_CEKMECE}
export TITLE=${TITLE:-İkinci Çekmece}
SOFF=.claude/marketplace/document-skills/skills/docx/scripts/office/soffice.py
T=$(mktemp -d)
python3 araclar/v2_derle_md.py "teslim/${AD}_V2.md"
node araclar/v2_derle_docx.js "teslim/${AD}_V2.md" "$T/p1.docx"
(cd "$T" && timeout 300 python3 "$OLDPWD/$SOFF" --headless --convert-to pdf p1.docx >/dev/null 2>&1)
python3 - "$T/p1.pdf" "$T/sayfalar.json" <<'PY'
import sys,subprocess,re,json,os
pdf,out=sys.argv[1],sys.argv[2]; title=os.environ["TITLE"]
n=int(re.search(r"Pages:\s+(\d+)",subprocess.run(["pdfinfo",pdf],capture_output=True,text=True).stdout).group(1))
found=[]
for p in range(1,n+1):
    t=subprocess.run(["pdftotext","-f",str(p),"-l",str(p),"-layout",pdf,"-"],capture_output=True,text=True).stdout
    L=[l.strip() for l in t.splitlines() if l.strip()]
    if L and L[0]==title: L=L[1:]
    if len(L)>=3 and re.fullmatch(r"\d{1,2}",L[0]) and int(L[0])==len(found)+1 and re.fullmatch(r"\d+",L[-1]):
        found.append(int(L[-1]))
assert len(found)==20, found
json.dump(found,open(out,"w")); print("bölüm sayfaları:",found)
PY
node araclar/v2_derle_docx.js "teslim/${AD}_V2.md" "teslim/${AD}_V2.docx" "$T/sayfalar.json"
zip -d "teslim/${AD}_V2.docx" '*/' >/dev/null 2>&1 || true
(cd teslim && timeout 300 python3 "../$SOFF" --headless --convert-to pdf "${AD}_V2.docx" >/dev/null 2>&1)
cat > "$T/meta.yaml" <<YML
---
title: $TITLE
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
sed 's/^\* \* \*$/---/' "teslim/${AD}_V2.md" > "$T/epub.md"
pandoc "$T/meta.yaml" "$T/epub.md" -f markdown+smart -o "teslim/${AD}_V2.epub" --toc --toc-depth=1 --split-level=1 --css "$T/epub.css" --metadata title="$TITLE"
rm -rf "$T"
echo "== doğrulama"
python3 araclar/v2_dogrula.py "$AD"
