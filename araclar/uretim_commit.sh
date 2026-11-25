#!/bin/bash
# Kitap üretimi commit yardımcısı: commit eder, push eder (yalnızca üretim dalına).
set -e
cd "$(dirname "$0")/.."
DAL=claude/ikinci-cekmece-kitap-uretim
[ "$(git branch --show-current)" = "$DAL" ] || { echo "yanlış dal"; exit 1; }
git add -A
git commit -q -m "$1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_0194bWsgztJEMfCr7J3TZK17"
for i in 1 2 3 4; do git push -q -u origin $DAL && break || sleep $((2**i)); done
git log --oneline -1
