#!/bin/bash
# Kitap üretimi: bütün kitap dosyalarını kanonik metinden yeniden üretir ve doğrular.
# Sırt genişliği (mm) kâğıt seçilene kadar çalışma varsayımıdır: bkz. uretim/02_MATBAA/BASKI_OZELLIKLERI.md
set -e
cd "$(dirname "$0")/.."
SIRT=${1:-10.0}
MD=teslim/IKINCI_CEKMECE_FINAL.md
ON=uretim/kaynak/ONSOZ_TASLAK.md
python3 araclar/uretim_pdf.py $MD uretim/02_MATBAA/IKINCI_CEKMECE_BASKI_IC_BLOK.pdf $ON
python3 araclar/uretim_pdf.py $MD uretim/01_TAM_KITAP/IKINCI_CEKMECE_ONSOZSUZ.pdf yok
N=$(pdfinfo uretim/02_MATBAA/IKINCI_CEKMECE_BASKI_IC_BLOK.pdf | awk '/^Pages/{print $2}')
python3 araclar/uretim_kapak.py uretim/02_MATBAA $SIRT $N
python3 araclar/uretim_tam_kitap.py uretim/02_MATBAA/IKINCI_CEKMECE_BASKI_IC_BLOK.pdf uretim/02_MATBAA/TAM_KAPAK_FINAL.png $SIRT \
  uretim/01_TAM_KITAP/IKINCI_CEKMECE_TAM_KITAP.pdf uretim/01_TAM_KITAP/E_KITAP_KAPAGI.jpg
bash araclar/uretim_epub.sh $MD $ON uretim/01_TAM_KITAP/IKINCI_CEKMECE.epub 2>&1 | grep -v -E "WARNING|translations|Aeson|Abstract|Invalid Term" || true
node araclar/uretim_docx.js $MD uretim/01_TAM_KITAP/IKINCI_CEKMECE_KITAP.docx kitap $ON
node araclar/uretim_docx.js $MD uretim/01_TAM_KITAP/IKINCI_CEKMECE_MUSVEDDE.docx musvedde yok
python3 araclar/uretim_md.py $MD $ON uretim/01_TAM_KITAP/IKINCI_CEKMECE_KITAP.md
python3 araclar/uretim_dogrula.py
