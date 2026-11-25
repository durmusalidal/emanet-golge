#!/usr/bin/env python3
"""Kapaklı tam kitap PDF'i ve e-kitap kapağı.
Sıra: ön kapak, iç kapak arkası (boş), iç blok (yarım başlıktan son sayfaya), arka kapak içi (boş), arka kapak.
Kapak sayfaları tam kapak PNG'sinden net 135 x 210 mm (taşmasız) kesilir. İki sayfalı görünümde
yaprak düzeni doğru kalsın diye kapak iç yüzleri boş sayfa olarak eklenir.
Kullanım: python3 araclar/uretim_tam_kitap.py <ic_blok.pdf> <TAM_KAPAK_FINAL.png> <sirt_mm> <cikti.pdf> <e_kitap.jpg>
"""
import io, pathlib, sys
from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject

ROOT = pathlib.Path(__file__).resolve().parent.parent
ic, kapak, sirt, cikti, ekitap = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4], sys.argv[5]
MM = 72 / 25.4; PX = 300 / 25.4
W, H = 135 * MM, 210 * MM
def px(v): return int(round(v * PX))
tam = Image.open(kapak).convert("RGB")
arka = tam.crop((px(3), px(3), px(3 + 135), px(3 + 210)))
on = tam.crop((px(3 + 135 + sirt), px(3), px(3 + 135 + sirt + 135), px(3 + 210)))

def sayfa(im):
    """Görüntüyü yazı tipi kaynağı içermeyen tek sayfalık PDF'e çevirir (300 dpi -> 135 x 210 mm)."""
    b = io.BytesIO(); jb = io.BytesIO()
    im.save(jb, "JPEG", quality=90, subsampling=0); jb.seek(0)
    Image.open(jb).save(b, "PDF", resolution=300.0); b.seek(0)
    pg = PdfReader(b).pages[0]
    assert abs(float(pg.mediabox.width) - W) < 0.6 and abs(float(pg.mediabox.height) - H) < 0.6, pg.mediabox
    pg.mediabox.upper_right = (W, H)
    return pg


w = PdfWriter()
w.add_page(sayfa(on)); w.add_blank_page(W, H)
for p in PdfReader(ic).pages: w.add_page(p)
w.add_blank_page(W, H); w.add_page(sayfa(arka))
w.add_metadata({"/Title": "İkinci Çekmece", "/Author": "Durmuş Ali Dal", "/Subject": "Roman (kapaklı dijital inceleme kopyası)"})
w._root_object[NameObject("/PageLayout")] = NameObject("/TwoPageRight")
from pypdf.generic import TextStringObject
w._root_object[NameObject("/Lang")] = TextStringObject("tr-TR")
w.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
with open(cikti, "wb") as f: w.write(f)
print(cikti, len(w.pages), "sayfa")
# e-kitap kapağı: onaylı ön kapak (1024x1536), oran korunarak 1600x2400'e büyütüldü (yeni ayrıntı yok)
src = Image.open(ROOT / "referanslar/chatgpt_v3/01_ONAYLI_TASARIM/02_ON_KAPAK.png").convert("RGB")
src.resize((1600, 2400), Image.LANCZOS).save(ekitap, "JPEG", quality=92, subsampling=0, dpi=(72, 72))
print(ekitap)
