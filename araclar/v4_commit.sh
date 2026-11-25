#!/bin/bash
# V2 commit yardımcısı: kilidi tazeler, commit eder, push eder.
set -e
cd "$(dirname "$0")/.."
NOW=$(date -u +%Y-%m-%dT%H:%MZ)
python3 - "$NOW" <<'PY'
import sys,re
p='V4_KILIT.md'; s=open(p).read()
s=re.sub(r"- \*\*Son tazeleme:\*\*.*", "- **Son tazeleme:** "+sys.argv[1], s)
open(p,'w').write(s)
PY
git add -A
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0194bWsgztJEMfCr7J3TZK17"
for i in 1 2 3 4; do git push -q origin claude/ikinci-cekmece-v4-final && break || sleep $((2**i)); done
git log --oneline -1
