#!/usr/bin/env python3
"""Kitap üretimi: kapak dosyaları (onaylı görsellerden; yeni konsept yok).

Kaynak: referanslar/chatgpt_v3/01_ONAYLI_TASARIM/02_ON_KAPAK.png (ön kapak, 1024x1536)
        referanslar/chatgpt_v3/01_ONAYLI_TASARIM/01_TAM_KAPAK.png (arka kapak ve sırt dokusu, 1536x1024)
- Ön kapak: onaylı görsel; üzerindeki yazar adı ve kitap adı kontrol edildi, bozuk değil, olduğu gibi korunur.
- Arka kapak: eski arka metin görselden temizlenir; onaylı arka kapak metni ve slogan gerçek yazı
  katmanı (EB Garamond, PDF'te vektör) olarak dizilir. Yalı fotoğrafı, mektuplar, defne korunur.
- Sırt: onaylı sırt dokusu, anahtar ve yalı simgesi; yazar adı ve kitap adı gerçek yazı katmanı.
  Sırt genişliği parametredir (mm); kâğıt seçilmeden kesin değildir.
Kullanım: python3 araclar/uretim_kapak.py <cikti_klasoru> <sirt_mm> [sayfa_sayisi]
"""
import io, pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader

ROOT = pathlib.Path(__file__).resolve().parent.parent
REF = ROOT / "referanslar/chatgpt_v3/01_ONAYLI_TASARIM"
ARKA_METIN = ROOT / "referanslar/chatgpt_v3/02_ONAYLI_METINLER/ARKA_KAPAK.md"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SIRT = float(sys.argv[2])
SAYFA = sys.argv[3] if len(sys.argv) > 3 else "?"
FONT = "/usr/share/fonts/truetype/ebgaramond"
DPI = 300
MM = 72 / 25.4
PX = DPI / 25.4                     # mm -> piksel
TASMA, NET_W, NET_H = 3.0, 135.0, 210.0
TOP_W = TASMA + NET_W + SIRT + NET_W + TASMA
TOP_H = TASMA + NET_H + TASMA
SLOGAN = ["Bazı gerçekler saklanmaz,", "sadece başka bir çekmeceye kaldırılır."]
KREM = (0.937, 0.890, 0.784)        # gövde metni
ALTIN = (0.855, 0.737, 0.502)       # slogan


def px(v):
    return int(round(v * PX))


def bulanik(a, r):
    """float dizi (H,W,C) için Gauss bulanıklığı (PIL, kanal kanal, 8 bit ölçekli; düşük frekans için yeterli)."""
    out = np.zeros_like(a)
    for c in range(a.shape[2]):
        ch = a[..., c]
        lo, hi = float(ch.min()), float(ch.max())
        n = np.clip((ch - lo) / (hi - lo + 1e-9) * 255, 0, 255).astype(np.uint8)
        b = np.asarray(Image.fromarray(n, "L").filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255
        out[..., c] = b * (hi - lo) + lo
    return out


def arka_temizle(tam):
    """01_TAM_KAPAK arka panelinden eski metni kaldırır; dokuyu ve vinyeti korur."""
    a = np.asarray(tam.convert("RGB"), dtype=np.float32)
    arka = a[:, :712].copy()
    H, W, _ = arka.shape
    # metin bölgesi (eski slogan, ayraçlar, eski arka metin)
    y0, y1, x0, x1 = 28, 640, 60, 700
    maske = np.ones((H, W, 1), np.float32)
    maske[y0:y1, x0:x1] = 0
    # düşük frekans: kaba ızgarada maskeli ortalama, boş hücreler komşulardan yayılımla doldurulur
    B = 16
    gh, gw = H // B, W // B
    ak = arka[: gh * B, : gw * B].reshape(gh, B, gw, B, 3)
    mk = maske[: gh * B, : gw * B, 0].reshape(gh, B, gw, B)
    say = mk.sum((1, 3))
    top = (ak * mk[..., None]).sum((1, 3))
    izgara = np.where(say[..., None] > B * B * 0.9, top / np.maximum(say[..., None], 1), np.nan)
    bilinen = ~np.isnan(izgara[..., 0])
    sabit = bilinen.copy()
    deger = np.nan_to_num(izgara)
    for _ in range(400):
        pad = np.pad(deger, ((1, 1), (1, 1), (0, 0)), mode="edge")
        ort = (pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:]) / 4
        deger = np.where(sabit[..., None], deger, ort)
    low = np.zeros_like(arka)
    for c in range(3):
        im = Image.fromarray(deger[..., c].astype(np.float32), "F").resize((gw * B, gh * B), Image.BICUBIC)
        low[: gh * B, : gw * B, c] = np.asarray(im)
    low[gh * B:, :] = arka[gh * B:, :]
    low[:, gw * B:] = arka[:, gw * B:]
    # yüksek frekans doku: temiz koyu alandan, aynalanarak döşenir
    yama = arka[660:1000, 440:700]
    yama_h = yama - bulanik(yama, 8)
    ph, pw = yama_h.shape[:2]
    m2 = np.concatenate([yama_h, yama_h[:, ::-1]], 1)
    m2 = np.concatenate([m2, m2[::-1]], 0)
    reps = (int(np.ceil((y1 - y0) / m2.shape[0])) + 1, int(np.ceil((x1 - x0) / m2.shape[1])) + 1, 1)
    doku = np.tile(m2, reps)[: y1 - y0, : x1 - x0]
    yeni = arka.copy()
    yeni[y0:y1, x0:x1] = low[y0:y1, x0:x1] + doku
    # yumuşak geçiş
    k = np.zeros((H, W, 1), np.float32)
    k[y0:y1, x0:x1] = 1
    k = bulanik(np.repeat(k, 3, 2), 28)[..., :1]
    k = np.clip(k / 0.5, 0, 1)
    sonuc = arka * (1 - k) + yeni * k
    return Image.fromarray(np.clip(sonuc, 0, 255).astype(np.uint8)), arka


def ayrac_kirp(arka_orj, y0, y1):
    """Onaylı arka kapaktaki altın süs çizgisini (orta ayraç) alfa maskeli kırpar."""
    a = arka_orj[y0:y1, 230:510]
    lum = a.mean(2)
    alfa = np.clip((lum - 55) * 4, 0, 255).astype(np.uint8)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    im.putalpha(Image.fromarray(alfa))
    return im


def simge_kirp(tam, kutu, esik=55):
    a = np.asarray(tam.convert("RGB").crop(kutu), dtype=np.float32)
    lum = a.mean(2)
    alfa = np.clip((lum - esik) * 3.5, 0, 255).astype(np.uint8)
    im = Image.fromarray(a.astype(np.uint8)).convert("RGBA")
    im.putalpha(Image.fromarray(alfa).filter(ImageFilter.GaussianBlur(0.6)))
    return im


def main():
    tam = Image.open(REF / "01_TAM_KAPAK.png").convert("RGB")
    on = Image.open(REF / "02_ON_KAPAK.png").convert("RGB")
    Wp, Hp = px(TOP_W), px(TOP_H)
    zemin = Image.new("RGB", (Wp, Hp), (20, 30, 30))

    # --- arka kapak paneli (sol): taşma + net genişlik
    arka_tem, arka_orj = arka_temizle(tam)
    s = Hp / arka_tem.height
    aw = int(arka_tem.width * s)
    arka_b = arka_tem.resize((aw, Hp), Image.LANCZOS)
    panel_w = px(TASMA + NET_W)
    zemin.paste(arka_b.crop((0, 0, panel_w, Hp)), (0, 0))
    # onaylı altın ayraçlar (eski metnin üst ve altındaki)
    for (yy0, yy1, hedef_mm) in ((118, 146, 44.0), (512, 540, 132.0)):
        ay = ayrac_kirp(arka_orj, yy0, yy1)
        ay = ay.resize((int(ay.width * s), int(ay.height * s)), Image.LANCZOS)
        cx = px(TASMA + NET_W / 2)
        zemin.paste(ay, (cx - ay.width // 2, px(TASMA + hedef_mm) - ay.height // 2), ay)

    # --- sırt
    sx0 = px(TASMA + NET_W)
    sw = px(TASMA + NET_W + SIRT) - sx0
    # sırt dokusu: onaylı arka kapağın temiz koyu bölgesi (x 450-560, y 650-1000); sırt kenarlarında hafif gölge
    parca = tam.crop((450, 650, 560, 1000))
    serit = Image.new("RGB", (110, 1050))
    yy0, ters = 0, False
    while yy0 < 1050:
        serit.paste(parca.transpose(Image.FLIP_TOP_BOTTOM) if ters else parca, (0, yy0))
        yy0 += parca.height; ters = not ters
    sirt_doku = serit.crop((0, 0, 110, 1024)).resize((sw, Hp), Image.LANCZOS)
    sa = np.asarray(sirt_doku, dtype=np.float32)
    xs = np.linspace(-1, 1, sw)
    golge = 1 - 0.28 * np.clip((np.abs(xs) - 0.78) / 0.22, 0, 1)
    sirt_doku = Image.fromarray(np.clip(sa * golge[None, :, None], 0, 255).astype(np.uint8))
    zemin.paste(sirt_doku, (sx0, 0))
    yali = simge_kirp(tam, (722, 716, 815, 797), esik=40)
    anahtar = simge_kirp(tam, (746, 606, 792, 700))
    for simge, merkez_mm, oran in ((anahtar, 152.0, 0.50), (yali, 184.0, 0.86)):
        hedef_w = int(sw * oran)
        h = int(simge.height * hedef_w / simge.width)
        sm = simge.resize((hedef_w, h), Image.LANCZOS)
        zemin.paste(sm, (sx0 + (sw - hedef_w) // 2, px(TASMA + merkez_mm) - h // 2), sm)

    # --- ön kapak paneli (sağ): metin ekseni net ön yüzün ortasında
    s2 = (Hp + px(2.5)) / on.height
    on_b = on.resize((int(on.width * s2), int(on.height * s2)), Image.LANCZOS)
    fx0 = px(TASMA + NET_W + SIRT)
    merkez = px(TASMA + NET_W + SIRT + NET_W / 2)
    sol = merkez - on_b.width // 2
    kaydir = px(2.5)                       # yazar adını kesim çizgisinden uzaklaştırmak için 2,5 mm aşağı
    on_panel = Image.new("RGB", (Wp - fx0, Hp))
    on_panel.paste(on_b, (sol - fx0, kaydir))
    ust = on_b.crop((0, 0, on_b.width, 6)).resize((on_b.width, kaydir + 2), Image.BICUBIC)
    on_panel.paste(ust, (sol - fx0, 0))
    zemin.paste(on_panel, (fx0, 0))

    zemin_yol = OUT / "_zemin.jpg"
    zemin.save(zemin_yol, quality=93, subsampling=0, dpi=(DPI, DPI))

    # --- PDF: zemin + vektör yazılar
    pdfmetrics.registerFont(TTFont("EBG", f"{FONT}/EBGaramond12-Regular.ttf"))
    pdfmetrics.registerFont(TTFont("EBG-I", f"{FONT}/EBGaramond12-Italic.ttf"))
    pdf_yol = OUT / "TAM_KAPAK_FINAL.pdf"
    c = canvas.Canvas(str(pdf_yol), pagesize=(TOP_W * MM, TOP_H * MM), initialFontName="EBG", initialFontSize=10)
    c.setTitle("İkinci Çekmece — tam kapak (önizleme/çalışma dosyası)")
    c.setAuthor("Durmuş Ali Dal")
    c.drawImage(ImageReader(str(zemin_yol)), 0, 0, TOP_W * MM, TOP_H * MM)

    def y(mm_ustten):
        return (TOP_H - TASMA - mm_ustten) * MM

    ax = (TASMA + NET_W / 2) * MM
    c.setFillColorRGB(*ALTIN)
    c.setFont("EBG-I", 14.5)
    for i, sat in enumerate(SLOGAN):
        c.drawCentredString(ax, y(25 + i * 7.2), sat)
    paragraflar = [p.strip() for p in ARKA_METIN.read_text(encoding="utf-8").split("\n\n") if p.strip()]
    c.setFillColorRGB(*KREM)
    c.setFont("EBG", 11.2)
    gen = 102 * MM
    yy = 58.0
    for p in paragraflar:
        p = p.replace("'", "’")
        kel, sat = p.split(), ""
        satirlar = []
        for k in kel:
            t = (sat + " " + k).strip()
            if pdfmetrics.stringWidth(t, "EBG", 11.2) > gen:
                satirlar.append(sat); sat = k
            else:
                sat = t
        satirlar.append(sat)
        for sline in satirlar:
            c.drawCentredString(ax, y(yy), sline)
            yy += 5.6
        yy += 3.4
    assert yy < 128, f"arka metin ayraca taşıyor: {yy}"
    # sırt yazıları (yukarıdan aşağı okunur; onaylı tasarımdaki yön)
    sxm = (TASMA + NET_W + SIRT / 2) * MM
    c.saveState()
    c.translate(sxm, y(0))
    c.rotate(-90)
    c.setFillColorRGB(*KREM)
    c.setFont("EBG", 9.6)
    c.drawString(12 * MM, -3.3, "Durmuş Ali Dal")
    w1 = pdfmetrics.stringWidth("Durmuş Ali Dal", "EBG", 9.6)
    # küçük altın süs: iki kısa çizgi ve ortada eşkenar dörtgen
    c.setStrokeColorRGB(*ALTIN); c.setFillColorRGB(*ALTIN); c.setLineWidth(0.5)
    ox = 12 * MM + w1 + 7 * MM
    c.line(ox - 4 * MM, 0, ox - 1.2 * MM, 0); c.line(ox + 1.2 * MM, 0, ox + 4 * MM, 0)
    pth = c.beginPath(); pth.moveTo(ox - 0.9 * MM, 0); pth.lineTo(ox, 0.9 * MM); pth.lineTo(ox + 0.9 * MM, 0); pth.lineTo(ox, -0.9 * MM); pth.close()
    c.drawPath(pth, stroke=0, fill=1)
    c.setFillColorRGB(*KREM)
    c.setFont("EBG-I", 15)
    c.drawString(12 * MM + w1 + 14 * MM, -4.9, "İkinci Çekmece")
    c.restoreState()
    c.showPage()
    c.save()

    # TrimBox / BleedBox
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject
    r = PdfReader(str(pdf_yol)); w = PdfWriter()
    pg = r.pages[0]
    pg.trimbox = RectangleObject([TASMA * MM, TASMA * MM, (TOP_W - TASMA) * MM, (TOP_H - TASMA) * MM])
    pg.bleedbox = RectangleObject([0, 0, TOP_W * MM, TOP_H * MM])
    w.add_page(pg)
    w.add_metadata({"/Title": "İkinci Çekmece — tam kapak", "/Author": "Durmuş Ali Dal",
                    "/Subject": f"Sırt {SIRT} mm (varsayım), {SAYFA} sayfa, 3 mm taşma; RGB; baskı profili belirlenmedi"})
    with open(pdf_yol, "wb") as f:
        w.write(f)

    # PNG'ler: PDF 300 dpi'da rasterleştirilir, paneller ondan kesilir (tek kaynak)
    tmp = OUT / "_tam"
    subprocess.run(["pdftoppm", "-r", str(DPI), "-png", "-singlefile", str(pdf_yol), str(tmp)], check=True)
    tamp = Image.open(str(tmp) + ".png").convert("RGB")
    tamp.save(OUT / "TAM_KAPAK_FINAL.png", dpi=(DPI, DPI), optimize=True)
    tamp.crop((0, 0, px(TASMA + NET_W), tamp.height)).save(OUT / "ARKA_KAPAK_FINAL.png", dpi=(DPI, DPI), optimize=True)
    tamp.crop((px(TASMA + NET_W), 0, px(TASMA + NET_W + SIRT), tamp.height)).save(OUT / "KITAP_SIRTI_FINAL.png", dpi=(DPI, DPI), optimize=True)
    tamp.crop((px(TASMA + NET_W + SIRT), 0, tamp.width, tamp.height)).save(OUT / "ON_KAPAK_FINAL.png", dpi=(DPI, DPI), optimize=True)
    pathlib.Path(str(tmp) + ".png").unlink()
    zemin_yol.unlink()
    print(f"tam kapak {TOP_W:.1f} x {TOP_H:.1f} mm, {tamp.size} px; sırt {SIRT} mm")


if __name__ == "__main__":
    main()
