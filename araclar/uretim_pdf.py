#!/usr/bin/env python3
"""Kitap üretimi: baskı iç bloğu (13,5 x 21 cm, EB Garamond, Unicode gömülü). v3_derle_pdf.py'den türetildi.
Sayfa mimarisi: 1 yarım başlık, 2 boş, 3 iç kapak (çift çerçeve), 4 künye, 5 ithaf, 6 boş,
[7 önsöz, 8 boş], ardından 20 bölüm. Yazar Hakkında yok. Bölümler sağ sayfada başlar.
Kullanım: python3 araclar/uretim_pdf.py <roman.md> <cikti.pdf> [onsoz.md|yok]

Eski açıklama (V3):

Onaylı tasarım: referanslar/chatgpt_v3/01_ONAYLI_TASARIM/03_VINTAGE_BEYAZ_IC_TASARIM.pdf
- Çift çerçeveli başlık sayfası, italik ithaf, geçici künye
- Bölüm açılışı: aralıklı büyük harf "BÖLÜM I", italik başlık, süs çizgisi
- Sol sayfada yazar adı, sağ sayfada kitap adı (italik, çizgili); folyo altta ortada
- Bölümler sağ (tek) sayfada başlar; yazar biyografisi sonda

Kullanım: python3 araclar/v3_derle_pdf.py teslim/IKINCI_CEKMECE_V3.md teslim/IKINCI_CEKMECE_V3.pdf
"""
import html, io, pathlib, re, subprocess, sys, tempfile
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "teslim/IKINCI_CEKMECE_V3.md")
OUT = ROOT / (sys.argv[2] if len(sys.argv) > 2 else "teslim/IKINCI_CEKMECE_V3.pdf")
ONAY = ROOT / "referanslar/chatgpt_v3/02_ONAYLI_METINLER"
ONSOZ = sys.argv[3] if len(sys.argv) > 3 else "yok"
AYAR_YOL = ROOT / "uretim/kaynak/MIZANPAJ_AYAR.json"   # dul satır düzeltmeleri: paragraf sonu -> sınıf
import json
AYAR = json.loads(AYAR_YOL.read_text(encoding="utf-8")) if AYAR_YOL.exists() else {}
TOKRE = re.compile(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû]+")


def harfler(metin):
    return "".join(TOKRE.findall(metin))
BIFONT = ROOT / "araclar/font"
LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATINEXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"
FONTDIR = "/usr/share/fonts/truetype/ebgaramond"
YAZAR, BASLIK = "Durmuş Ali Dal", "İkinci Çekmece"
MM = 72 / 25.4
W, H = 135 * MM, 210 * MM
INK = "#2b2620"

ROMA = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII",
        "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]

SUS = """<svg class="sus" viewBox="0 0 120 12" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke="{c}" stroke-width="0.6"><line x1="4" y1="6" x2="48" y2="6"/><line x1="72" y1="6" x2="116" y2="6"/>
<path d="M48 6 C52 1, 56 1, 60 6 C64 11, 68 11, 72 6"/><path d="M48 6 C52 11, 56 11, 60 6 C64 1, 68 1, 72 6"/></g>
<circle cx="60" cy="6" r="1.3" fill="{c}"/></svg>""".format(c=INK)
KOSE = """<svg class="kose {k}" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="{c}" stroke-width="0.7">
<path d="M2 18 C2 9, 9 2, 18 2"/><circle cx="6" cy="6" r="1.6"/></g></svg>"""


UNLU = set("aeıioöuüâîûAEIİOÖUÜÂÎÛ")
HARF = "A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû"


def hecele(k):
    """Türkçe hece sınırlarına yumuşak tire (U+00AD) koyar; iki yanda en az iki harf kalır."""
    if len(k) < 5 or k.isupper():
        return k
    u = [i for i, ch in enumerate(k) if ch in UNLU]
    sinir = []
    for a, b in zip(u, u[1:]):
        n = b - a - 1
        s = b if n == 0 else b - 1
        if 2 <= s <= len(k) - 3:
            sinir.append(s)
    for s in reversed(sinir):
        k = k[:s] + "\u00ad" + k[s:]
    return k


def satir(t):
    t = re.sub(f"[{HARF}]+", lambda m: hecele(m.group(0)), t)
    t = re.sub(r'"([^"]*)"', "\u201c\\1\u201d", t).replace("'", "\u2019")
    t = html.escape(t, quote=False)
    t = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", t)
    return t.replace("...", "…")


def bolumler(md):
    parts = re.split(r"^# (\d+)\. (.+)$", md, flags=re.M)
    out = []
    for i in range(1, len(parts), 3):
        no, ad, govde = int(parts[i]), parts[i + 1].strip(), parts[i + 2]
        bloklar = [b.strip() for b in govde.strip().split("\n\n") if b.strip()]
        h = []
        ilk = True
        for b in bloklar:
            if b == "* * *":
                h.append(f'<div class="sahne">{SUS}</div>')
                ilk = True
                continue
            duz = ' '.join(b.splitlines())
            sinif = ["ilk"] if ilk else []
            for anahtar, ek in AYAR.items():
                if harfler(duz).endswith(anahtar):
                    sinif.append(ek)
            cls = f' class="{" ".join(sinif)}"' if sinif else ""
            h.append(f"<p{cls}>{satir(duz)}</p>")
            ilk = False
        out.append((no, ad, "\n".join(h)))
    return out


def onay(ad):
    return (ONAY / ad).read_text(encoding="utf-8")


def html_kur(md):
    ithaf = onay("ITHAF.md").strip()
    kun = [l.strip() for l in onay("KUNYE_TASLAK.md").splitlines()
           if l.strip() and not l.startswith("<!--")]
    kun[0] = kun[0].lstrip("# ")
    css = f"""
@font-face{{font-family:"EBG";src:url(file://{FONTDIR}/EBGaramond12-Regular.ttf)}}
@font-face{{font-family:"EBG";font-style:italic;src:url(file://{FONTDIR}/EBGaramond12-Italic.ttf)}}
@font-face{{font-family:"EBG";font-weight:bold;src:url(file://{BIFONT}/eb-garamond-latin-700-normal.woff);unicode-range:{LATIN}}}
@font-face{{font-family:"EBG";font-weight:bold;src:url(file://{BIFONT}/eb-garamond-latin-ext-700-normal.woff);unicode-range:{LATINEXT}}}
@font-face{{font-family:"EBG";font-weight:bold;font-style:italic;src:url(file://{BIFONT}/eb-garamond-latin-700-italic.woff);unicode-range:{LATIN}}}
@font-face{{font-family:"EBG";font-weight:bold;font-style:italic;src:url(file://{BIFONT}/eb-garamond-latin-ext-700-italic.woff);unicode-range:{LATINEXT}}}
@page{{size:135mm 210mm;margin:19mm 17mm 21mm 17mm}}
@page bos{{margin:0}}
html{{color:{INK};font-family:"EBG",serif;font-size:11.2pt;line-height:1.42;
  font-variant-numeric:oldstyle-nums;font-kerning:normal;font-feature-settings:"liga","kern","onum"}}
body{{margin:0}}
p{{margin:0;text-align:justify;text-indent:1.3em;hyphens:manual;widows:2;orphans:2}}
p.ilk{{text-indent:0}}
p.sik{{word-spacing:-0.04em;letter-spacing:-0.008em}}
p.gevsek{{word-spacing:0.05em;letter-spacing:0.006em}}
em{{font-style:italic}}
.sayfa{{break-after:page;height:170mm;position:relative}}
.cerceve{{page:bos;break-after:page;width:135mm;height:210mm;position:relative;box-sizing:border-box}}
.cerceve .d1{{position:absolute;inset:9mm;border:0.6pt solid {INK}}}
.cerceve .d2{{position:absolute;inset:11mm;border:0.35pt solid {INK}}}
.kose{{position:absolute;width:7mm;height:7mm}}
.k1{{left:12mm;top:12mm}} .k2{{right:12mm;top:12mm;transform:scaleX(-1)}}
.k3{{left:12mm;bottom:12mm;transform:scaleY(-1)}} .k4{{right:12mm;bottom:12mm;transform:scale(-1,-1)}}
.cerceve .ic{{position:absolute;left:0;right:0;top:46mm;text-align:center}}
.yazar{{font-size:13pt;letter-spacing:0.04em}}
.buyuk{{font-style:italic;font-size:34pt;line-height:1.12;margin:9mm 0 7mm}}
.tur{{font-size:8.5pt;letter-spacing:0.42em;margin-left:0.42em}}
.sus{{width:30mm;height:3mm;display:block;margin:0 auto}}
.ic .sus{{margin:9mm auto}}
.ithaf{{text-align:center;font-style:italic;padding-top:52mm;text-indent:0}}
.kunye{{position:absolute;bottom:4mm;left:0;font-size:8.6pt;line-height:1.55}}
.kunye p{{text-indent:0;text-align:left}}
.kunye .kb{{font-size:10.5pt;margin-bottom:1.2mm}}
section.bolum{{break-before:page}}
.bbas{{text-align:center;padding-top:40mm;margin-bottom:11mm}}
.bno{{font-size:8.6pt;letter-spacing:0.42em;margin-left:0.42em}}
.bad{{font-style:italic;font-size:19pt;line-height:1.2;margin:3.5mm 0 3mm}}
.sahne{{margin:3.2mm 0}}
.sahne .sus{{width:22mm}}
.yarim{{text-align:center;padding-top:52mm;font-style:italic;font-size:21pt;letter-spacing:0.01em}}
.yarim .sus{{width:18mm;margin-top:6mm}}
.onsoz{{padding-top:26mm;box-sizing:border-box;overflow:hidden}}
.onsoz h2{{font-weight:normal;font-style:italic;font-size:15pt;text-align:center;margin:0 0 3mm}}
.onsoz .sus{{margin-bottom:8mm}}
.onsoz p{{font-size:10.6pt}}
.bio{{break-before:page}}
.bio h2{{font-weight:normal;font-style:italic;font-size:15pt;text-align:center;margin:40mm 0 4mm}}
.bio .sus{{margin-bottom:9mm}}
"""
    kose = "".join(KOSE.format(k=k, c=INK) for k in ("k1", "k2", "k3", "k4"))
    h = [f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>{BASLIK}</title><style>{css}</style></head><body>']
    h.append(f'<div class="sayfa"><div class="yarim">{BASLIK}{SUS}</div></div>')
    h.append('<div class="sayfa"></div>')
    h.append(f'<div class="cerceve"><div class="d1"></div><div class="d2"></div>{kose}<div class="ic">'
             f'<div class="yazar">{YAZAR}</div>{SUS}<div class="buyuk">İkinci<br>Çekmece</div>'
             f'<div class="tur">ROMAN</div>{SUS}</div></div>')
    kh = "".join(f'<p class="{"kb" if i == 0 else ""}">{satir(l)}</p>' for i, l in enumerate(kun))
    h.append(f'<div class="sayfa"><div class="kunye">{kh}</div></div>')
    h.append(f'<div class="sayfa"><p class="ithaf">{satir(ithaf)}</p></div>')
    h.append('<div class="sayfa"></div>')
    if ONSOZ != "yok":
        op = [p.strip() for p in pathlib.Path(ONSOZ).read_text(encoding="utf-8").split("\n\n") if p.strip()]
        ob = "".join(f'<p class="{"ilk" if i == 0 else ""}">{satir(" ".join(p.splitlines()))}</p>' for i, p in enumerate(op))
        h.append(f'<div class="sayfa onsoz"><h2>Önsöz</h2>{SUS}{ob}</div>')
        h.append('<div class="sayfa"></div>')
    for no, ad, govde in bolumler(md):
        h.append(f'<section class="bolum" data-no="{no}"><div class="bbas"><div class="bno">BÖLÜM {ROMA[no]}</div>'
                 f'<div class="bad">{satir(ad)}</div>{SUS}</div>{govde}</section>')
    h.append("</body></html>")
    return "\n".join(h)


def sayfa_metni(pdf, i):
    return subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", str(pdf), "-"],
                          capture_output=True, text=True).stdout


def main():
    md = SRC.read_text(encoding="utf-8")
    tmp = pathlib.Path(tempfile.mkdtemp())
    (tmp / "kitap.html").write_text(html_kur(md), encoding="utf-8")
    subprocess.run(["node", str(ROOT / "araclar/v3_render.js"), str(tmp / "kitap.html"), str(tmp / "ham.pdf")], check=True)
    ham = PdfReader(tmp / "ham.pdf")
    n = len(ham.pages)
    # sayfa rolleri: ön (1-4), bölüm açılışı, gövde, biyografi
    rol = {}
    ilk_acilis = None
    for i in range(1, n + 1):
        t = sayfa_metni(tmp / "ham.pdf", i)
        if re.search(r"B\s*Ö\s*L\s*Ü\s*M\s+[IVX]", t):
            rol[i] = "acilis"
            ilk_acilis = ilk_acilis or i
        elif ilk_acilis is None:
            rol[i] = "on"
        else:
            rol[i] = "govde"
    if ilk_acilis not in (7, 9):
        for j in range(1, ilk_acilis + 1):
            print(j, repr(sayfa_metni(tmp / "ham.pdf", j)[:120]))
        raise SystemExit(f"ön sayfalar beklenmedik uzunlukta: {ilk_acilis}")
    acilis = [i for i in range(1, n + 1) if rol[i] == "acilis"]
    assert len(acilis) == 20, acilis
    pdfmetrics.registerFont(TTFont("EBG-I", f"{FONTDIR}/EBGaramond12-Italic.ttf"))
    pdfmetrics.registerFont(TTFont("EBG", f"{FONTDIR}/EBGaramond12-Regular.ttf"))
    yaz = PdfWriter()
    sira = []  # (kaynak sayfa no ya da None=boş, rol)
    for i in range(1, n + 1):
        if rol[i] in ("acilis", "bio") and (len(sira) + 1) % 2 == 0:
            sira.append((None, "bos"))
        sira.append((i, rol[i]))
    # bütün başlık ve folyolar tek bir katman belgesinde: yazı tipi bir kez gömülür
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(W, H), initialFontName="EBG", initialFontSize=8.6)
    for k, (i, r) in enumerate(sira, start=1):
        c.setFillColorRGB(0x2b / 255, 0x26 / 255, 0x20 / 255)
        c.setStrokeColorRGB(0.45, 0.42, 0.38)
        if r == "govde":
            c.setFont("EBG-I", 8.6)
            c.drawCentredString(W / 2, H - 12.2 * MM, YAZAR if k % 2 == 0 else BASLIK)
            c.setLineWidth(0.35)
            c.line(W / 2 - 17 * MM, H - 13.6 * MM, W / 2 + 17 * MM, H - 13.6 * MM)
        if r in ("govde", "acilis", "bio"):
            c.setFont("EBG", 8.6)
            c.drawCentredString(W / 2, 11 * MM, str(k))
        c.showPage()
    c.save()
    buf.seek(0)
    katman = PdfReader(buf)
    bolum_sayfalari = []
    for k, (i, r) in enumerate(sira, start=1):
        if i is None:
            yaz.add_blank_page(width=W, height=H)
            continue
        sayfa = ham.pages[i - 1]
        sayfa.mediabox.upper_right = (W, H)
        if r in ("govde", "acilis", "bio"):
            sayfa.merge_page(katman.pages[k - 1])
        if r == "acilis":
            bolum_sayfalari.append(k)
        yaz.add_page(sayfa)
    yaz.add_metadata({"/Title": BASLIK, "/Author": YAZAR, "/Subject": "Roman", "/Creator": "araclar/uretim_pdf.py (Chromium, pypdf, reportlab)"})
    from pypdf.generic import NameObject, TextStringObject
    yaz._root_object[NameObject("/Lang")] = TextStringObject("tr-TR")
    if len(yaz.pages) % 2:
        yaz.add_blank_page(width=W, height=H)
    for pg in yaz.pages:
        pg.compress_content_streams()
    yaz.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
    with open(OUT, "wb") as f:
        yaz.write(f)
    print(OUT, len(yaz.pages), "sayfa; bölüm açılışları:", bolum_sayfalari)


if __name__ == "__main__":
    main()
