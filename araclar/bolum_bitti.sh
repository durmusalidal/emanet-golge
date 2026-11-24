#!/bin/bash
# Kullanım: araclar/bolum_bitti.sh <no 01-18> "<Başlık>" "<sıradaki görev metni>"
set -e
cd "$(dirname "$0")/.."
OUT=$(python3 araclar/durum.py)
sed -i "s/^- \[ \] $1 /- [x] $1 /" GOREV_LISTESI.md
python3 - "$3" <<'PY'
import sys,re,pathlib,datetime
p=pathlib.Path("YAZIM_DURUMU.md"); s=p.read_text(encoding="utf-8")
s=re.sub(r"(## Sıradaki görev\n).*?\n", lambda m: m.group(1)+sys.argv[1]+"\n", s, count=1, flags=re.S)
s=re.sub(r"\*\*Son güncelleme:\*\*.*", "**Son güncelleme:** "+datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).strftime("%Y-%m-%d %H.%M")+" (Türkiye saati)", s)
p.write_text(s,encoding="utf-8")
PY
WC=$(echo "$OUT" | grep -o 'toplam [0-9]*')
git add -A
git commit -q -m "Bölüm $1: $2 ($OUT)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0194bWsgztJEMfCr7J3TZK17"
H=$(git log --oneline -1)
python3 - "$H" <<'PY'
import sys,re,pathlib
p=pathlib.Path("YAZIM_DURUMU.md"); s=p.read_text(encoding="utf-8")
s=re.sub(r"(## Son commit\n).*", lambda m: m.group(1)+"`"+sys.argv[1]+"`", s, flags=re.S)
p.write_text(s,encoding="utf-8")
PY
git commit -q -am "Durum: son commit bilgisi" 
for i in 1 2 3 4; do git push -q origin claude/blissful-meitner-33vige && break; sleep $((2**i)); done
echo "$OUT | $H"
