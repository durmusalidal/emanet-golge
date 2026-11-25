#!/usr/bin/env python3
"""Tanıtım maketleri: yalnızca üretilmiş gerçek dosyalardan (ön kapak, sırt, arka kapak, iç blok sayfaları).
Kapak tasarımına yeni öğe eklenmez; perspektif, gölge ve zemin yalnızca sunum içindir.
Kullanım: python3 araclar/uretim_maket.py <matbaa_klasoru> <ic_blok.pdf> <cikti_klasoru>
"""
import pathlib, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

M, IC, OUT = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
PX = 300 / 25.4
def px(v): return int(round(v * PX))


def katsayi(hedef, kaynak):
    A = []
    for (x, y), (X, Y) in zip(hedef, kaynak):
        A.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); A.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
    b = np.array(kaynak).reshape(8)
    return np.linalg.solve(np.array(A, float), b).tolist()


def yerlestir(tuval, im, dortgen, karart=1.0):
    w, h = im.size
    k = katsayi(dortgen, [(0, 0), (w, 0), (w, h), (0, h)])
    T = im.convert("RGBA").transform(tuval.size, Image.PERSPECTIVE, k, Image.BICUBIC)
    if karart != 1.0:
        a = np.asarray(T).astype(np.float32); a[..., :3] *= karart
        T = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    tuval.alpha_composite(T)


def zemin(w, h):
    y = np.linspace(0, 1, h)[:, None]; x = np.linspace(-1, 1, w)[None, :]
    v = 236 - 22 * y - 10 * x ** 2
    a = np.stack([v, v - 3, v - 8], -1).clip(0, 255).astype(np.uint8)
    return Image.fromarray(a).convert("RGBA")


def golge(tuval, poligon, bulanik=40, opaklik=110):
    g = Image.new("L", tuval.size, 0); ImageDraw.Draw(g).polygon(poligon, fill=opaklik)
    g = g.filter(ImageFilter.GaussianBlur(bulanik))
    s = Image.new("RGBA", tuval.size, (30, 25, 20, 0)); s.putalpha(g)
    tuval.alpha_composite(s)


def main():
    on = Image.open(M / "ON_KAPAK_FINAL.png").convert("RGB")
    on = on.crop((0, px(3), on.width - px(3), on.height - px(3)))            # net ön yüz
    arka = Image.open(M / "ARKA_KAPAK_FINAL.png").convert("RGB")
    arka = arka.crop((px(3), px(3), arka.width, arka.height - px(3)))
    sirt = Image.open(M / "KITAP_SIRTI_FINAL.png").convert("RGB")
    sirt = sirt.crop((0, px(3), sirt.width, sirt.height - px(3)))
    oran = sirt.width / on.width

    # 1) 3D kitap
    W, H = 2400, 1800
    t = zemin(W, H)
    hb = 1320; wb = int(hb * on.width / on.height); sw = max(int(wb * oran * 1.25), 26)
    x0, y0 = 980, 230
    on_q = [(x0, y0), (x0 + wb, y0 + 40), (x0 + wb, y0 + hb - 30), (x0, y0 + hb)]
    sirt_q = [(x0 - sw, y0 + 18), (x0, y0), (x0, y0 + hb), (x0 - sw, y0 + hb - 14)]
    golge(t, [(x0 - sw + 20, y0 + hb - 10), (x0 + wb + 140, y0 + hb - 30), (x0 + wb + 60, y0 + hb + 40), (x0 - sw + 10, y0 + hb + 30)], 30, 120)
    yerlestir(t, sirt, sirt_q, 0.78)
    yerlestir(t, on, on_q)
    # sırt-kapak birleşiminde ince ışık çizgisi
    d = ImageDraw.Draw(t); d.line([(x0 + 2, y0 + 2), (x0 + 2, y0 + hb - 2)], fill=(255, 255, 255, 40), width=3)
    t.convert("RGB").save(OUT / "MAKET_KITAP_3D.png", optimize=True)

    # 2) ön ve arka kapak yan yana (düz)
    W2, H2 = 2600, 1700
    t = zemin(W2, H2)
    hb2 = 1400; wb2 = int(hb2 * on.width / on.height)
    for i, im in enumerate((on, arka)):
        x = 300 + i * (wb2 + 160); y = 150
        golge(t, [(x + 25, y + 30), (x + wb2 + 25, y + 30), (x + wb2 + 25, y + hb2 + 30), (x + 25, y + hb2 + 30)], 25, 120)
        t.alpha_composite(im.resize((wb2, hb2), Image.LANCZOS).convert("RGBA"), (x, y))
    t.convert("RGB").save(OUT / "MAKET_ON_ARKA_KAPAK.png", optimize=True)

    # 3) açık iç sayfalar (s. 10–11, ilk bölümün devamı)
    tmp = pathlib.Path(tempfile.mkdtemp())
    for s in (10, 11):
        subprocess.run(["pdftoppm", "-r", "150", "-png", "-singlefile", "-f", str(s), "-l", str(s), IC, str(tmp / f"s{s}")], check=True)
    sol, sag = Image.open(tmp / "s10.png").convert("RGB"), Image.open(tmp / "s11.png").convert("RGB")
    W3, H3 = sol.width * 2 + 400, sol.height + 300
    t = zemin(W3, H3)
    x, y = 200, 150
    golge(t, [(x + 15, y + 25), (x + 2 * sol.width + 15, y + 25), (x + 2 * sol.width + 15, y + sol.height + 25), (x + 15, y + sol.height + 25)], 25, 120)
    for i, im in enumerate((sol, sag)):
        a = np.asarray(im).astype(np.float32)
        xs = np.linspace(0, 1, im.width)
        cilt = (1 - 0.18 * np.exp(-((1 - xs) if i == 0 else xs) * 14))[None, :, None]   # cilt payı gölgesi
        t.alpha_composite(Image.fromarray((a * cilt).clip(0, 255).astype(np.uint8)).convert("RGBA"), (x + i * sol.width, y))
    t.convert("RGB").save(OUT / "MAKET_IC_SAYFALAR.png", optimize=True)
    print("maketler:", sorted(p.name for p in OUT.glob("MAKET_*.png")))


if __name__ == "__main__":
    main()
