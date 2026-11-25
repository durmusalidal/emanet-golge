#!/usr/bin/env python3
"""Kitap ayracı: 50 x 180 mm net, her kenarda 3 mm taşma (56 x 186 mm), çift taraflı, iki ayrı yüz.
Kaynak: onaylı ayracın düz yüzleri (teslim/gorsel/AYRAC_*_REFERANS.png; onaylı 04_CIFT_TARAFLI_AYRAC.png'den kesildi).
- Ön yüz: onaylı görsel, yazıları doğru; değiştirilmedi.
- Arka yüz: eski yazılar görselden temizlendi; kitap adı, slogan ve yazar adı gerçek yazı katmanıyla dizildi.
  Slogan roman alıntısı değildir; tırnaksız dizildi.
ISBN, barkod ve yayınevi logosu yok. Çözünürlük: kaynak yüzler ~195 ppi; 300 ppi'ye büyütme yeni ayrıntı eklemez.
Kullanım: python3 araclar/uretim_ayrac.py <cikti_klasoru>
"""
import pathlib, subprocess, sys
import numpy as np
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
FONT = "/usr/share/fonts/truetype/ebgaramond"
MM = 72 / 25.4; PX = 300 / 25.4
TW, TH, T = 50.0, 180.0, 3.0
BW, BH = TW + 2 * T, TH + 2 * T
KREM = (0.925, 0.871, 0.757)
OLCEK_W = 52.0           # yüz genişliği (mm): kenar çerçevesi kesim çizgisinin 1 mm dışına taşar
KIRP_UST = 7.0           # ölçeklenen yüzün üstünden kırpılan (mm)


def px(v):
    return int(round(v * PX))


def yuz_yerlestir(yol):
    im = Image.open(yol).convert("RGB")
    s = px(OLCEK_W) / im.width
    im = im.resize((px(OLCEK_W), int(im.height * s)), Image.LANCZOS)
    tuval = Image.new("RGB", (px(BW), px(BH)))
    x0 = (px(BW) - im.width) // 2
    tuval.paste(im, (x0, -px(KIRP_UST)))
    a = np.asarray(tuval).copy()
    # yan taşma: kenar sütunları aynalanır
    for x in range(0, x0):
        a[:, x] = a[:, 2 * x0 - x]
    sag = x0 + im.width
    for x in range(sag, a.shape[1]):
        a[:, x] = a[:, 2 * sag - x - 2]
    return Image.fromarray(a), s


def bulanik(a, r):
    """float dizi (H,W,C) için Gauss bulanıklığı (kanal kanal, 8 bit ölçekli; düşük frekans için yeterli)."""
    from PIL import ImageFilter
    out = np.zeros_like(a)
    for c in range(a.shape[2]):
        ch = a[..., c]; lo, hi = float(ch.min()), float(ch.max())
        n = np.clip((ch - lo) / (hi - lo + 1e-9) * 255, 0, 255).astype(np.uint8)
        out[..., c] = np.asarray(Image.fromarray(n, "L").filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255 * (hi - lo) + lo
    return out


def temizle(im_ref, kutular, yama_kutu):
    """Referans yüzdeki yazı kutularını, vinyeti koruyarak dokuyla doldurur (kapak betiğindeki yöntem)."""
    a = np.asarray(im_ref.convert("RGB"), dtype=np.float32)
    H, W, _ = a.shape
    maske = np.ones((H, W, 1), np.float32)
    for (x0, y0, x1, y1) in kutular:
        maske[y0:y1, x0:x1] = 0
    B = 10
    gh, gw = H // B, W // B
    ak = a[: gh * B, : gw * B].reshape(gh, B, gw, B, 3)
    mk = maske[: gh * B, : gw * B, 0].reshape(gh, B, gw, B)
    say = mk.sum((1, 3)); top = (ak * mk[..., None]).sum((1, 3))
    sabit = say > B * B * 0.9
    deger = np.where(sabit[..., None], top / np.maximum(say[..., None], 1), 0)
    for _ in range(600):
        pad = np.pad(deger, ((1, 1), (1, 1), (0, 0)), mode="edge")
        ort = (pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:]) / 4
        deger = np.where(sabit[..., None], deger, ort)
    low = a.copy()
    for c in range(3):
        low[: gh * B, : gw * B, c] = np.asarray(Image.fromarray(deger[..., c].astype(np.float32), "F").resize((gw * B, gh * B), Image.BICUBIC))
    x0, y0, x1, y1 = yama_kutu
    yama = a[y0:y1, x0:x1]
    yh = yama - bulanik(yama, 6)
    m2 = np.concatenate([yh, yh[:, ::-1]], 1); m2 = np.concatenate([m2, m2[::-1]], 0)
    doku = np.tile(m2, (H // m2.shape[0] + 2, W // m2.shape[1] + 2, 1))[:H, :W]
    yeni = low + doku
    k = np.repeat(1 - maske, 3, 2)
    k = bulanik(k, 6)[..., :1]
    k = np.clip(k / 0.5, 0, 1)
    return Image.fromarray(np.clip(a * (1 - k) + yeni * k, 0, 255).astype(np.uint8))


def main():
    pdfmetrics.registerFont(TTFont("EBG", f"{FONT}/EBGaramond12-Regular.ttf"))
    pdfmetrics.registerFont(TTFont("EBG-I", f"{FONT}/EBGaramond12-Italic.ttf"))
    on, s_on = yuz_yerlestir(ROOT / "teslim/gorsel/AYRAC_ON_YUZ_REFERANS.png")
    ref_arka = Image.open(ROOT / "teslim/gorsel/AYRAC_ARKA_YUZ_REFERANS.png")
    W0 = ref_arka.width
    temiz = temizle(ref_arka, [(18, 60, W0 - 18, 116), (18, 262, W0 - 18, 572), (18, 1272, W0 - 18, 1322)], (30, 165, W0 - 30, 260))
    tmp = OUT / "_arka_temiz.png"; temiz.save(tmp)
    arka, s_ar = yuz_yerlestir(tmp); tmp.unlink()
    # referans piksel -> taşmalı yüzde üstten mm
    mm_y = lambda y: y / ref_arka.height * (ref_arka.height * px(OLCEK_W) / W0) / PX - KIRP_UST
    yol = OUT / "AYRAC_FINAL.pdf"
    c = canvas.Canvas(str(yol), pagesize=(BW * MM, BH * MM), initialFontName="EBG", initialFontSize=10)
    c.setTitle("İkinci Çekmece — kitap ayracı (ön ve arka yüz)"); c.setAuthor("Durmuş Ali Dal")
    for im in (on, arka):
        jp = OUT / "_y.jpg"; im.save(jp, quality=93, subsampling=0)
        c.drawImage(ImageReader(str(jp)), 0, 0, BW * MM, BH * MM)
        if im is arka:
            cx = BW / 2 * MM
            y = lambda mm: (BH - mm) * MM
            c.setFillColorRGB(*KREM)
            c.setFont("EBG", 13.5)
            c.drawCentredString(cx, y(mm_y(100)), "İkinci Çekmece")
            c.setFont("EBG-I", 15.5)
            sl = ["Bazı gerçekler", "saklanmaz,", "sadece başka", "bir çekmeceye", "kaldırılır."]
            ust, alt = mm_y(318), mm_y(548)
            for i, sat in enumerate(sl):
                c.drawCentredString(cx, y(ust + (alt - ust) * i / (len(sl) - 1)), sat)
            c.setFont("EBG", 13.5)
            c.drawCentredString(cx, y(mm_y(1306)), "Durmuş Ali Dal")
        c.showPage()
        jp.unlink()
    c.save()
    r = PdfReader(str(yol)); w = PdfWriter()
    for pg in r.pages:
        pg.trimbox = RectangleObject([T * MM, T * MM, (BW - T) * MM, (BH - T) * MM])
        pg.bleedbox = RectangleObject([0, 0, BW * MM, BH * MM])
        w.add_page(pg)
    w.add_metadata({"/Title": "İkinci Çekmece — kitap ayracı", "/Author": "Durmuş Ali Dal",
                    "/Subject": "50 x 180 mm net, 3 mm taşma; RGB; baskı profili belirlenmedi"})
    with open(yol, "wb") as f:
        w.write(f)
    for i, ad in ((1, "AYRAC_ON_YUZ_FINAL.png"), (2, "AYRAC_ARKA_YUZ_FINAL.png")):
        subprocess.run(["pdftoppm", "-r", "300", "-png", "-singlefile", "-f", str(i), "-l", str(i), str(yol), str(OUT / ad[:-4])], check=True)
    print(yol, "ve iki PNG;", f"{BW} x {BH} mm")


if __name__ == "__main__":
    main()
