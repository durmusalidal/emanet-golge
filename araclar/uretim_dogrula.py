#!/usr/bin/env python3
"""Kitap üretimi doğrulayıcısı. Çıktıyı ekrana ve editor/uretim/DOGRULAMA_CIKTISI.txt dosyasına yazar.
Kullanım: python3 araclar/uretim_dogrula.py
"""
import collections, hashlib, io, json, pathlib, re, subprocess, sys, zipfile
import xml.dom.minidom as minidom
import pdfplumber
from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parent.parent
U = ROOT / "uretim"
ONAY = ROOT / "referanslar/chatgpt_v3/02_ONAYLI_METINLER"
KANON = ROOT / "teslim/IKINCI_CEKMECE_FINAL.md"
KANON_SHA = "b36e6020dc22926b85bf9338f0235b41b7e81aefe2c2ef11c0b232474b27f146"  # V4 FINAL (d5e38b5)
MM = 72 / 25.4
TOK = re.compile(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû]+")
BIO_IZ = ["Yazar Hakkında", "1998 yılında Ankara", "Ankara'da yaşayan", "Ankara’da yaşayan", "edebiyat dünyasına ilk adımını"]
CIKTI = []
HATA = []


def yaz(s=""):
    print(s); CIKTI.append(s)


def kontrol(ad, ok, ayrinti=""):
    yaz(f"{'✓' if ok else '✗'} {ad}" + (f" — {ayrinti}" if ayrinti else ""))
    if not ok:
        HATA.append(ad)


def tok(s):
    s = re.sub("\u00ad?\u2010\\s+", "", s)  # satır sonu heceleme tiresi (Chromium U+2010)
    s = s.replace("\u00ad\n", "").replace("\u00ad", "")
    return TOK.findall(s)


def roman_tok():
    t = KANON.read_text(encoding="utf-8")
    govde = re.sub(r"^#.*$", "", t, flags=re.M).replace("* * *", "")
    return tok(govde), re.findall(r"^# (\d+)\. (.+)$", t, flags=re.M)


def altdizi(W, T):
    """W, T'nin alt dizisi mi? Değilse ilk eşleşmeyen konumu ve çevresini döndürür."""
    j = 0
    for i, w in enumerate(W):
        while j < len(T) and T[j] != w:
            j += 1
        if j == len(T):
            return False, i
        j += 1
    return True, None


def pdf_metin(p, ilk=None, son=None):
    a = ["pdftotext"] + (["-f", str(ilk)] if ilk else []) + (["-l", str(son)] if son else []) + [str(p), "-"]
    return subprocess.run(a, capture_output=True, text=True).stdout


def docx_metin(p):
    z = zipfile.ZipFile(p)
    x = z.read("word/document.xml").decode("utf-8")
    for n in z.namelist():
        if n.endswith(".xml"):
            minidom.parseString(z.read(n))
    paras = re.findall(r"<w:p[ >].*?</w:p>", x, flags=re.S)
    out = []
    for pp in paras:
        out.append("".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", pp)))
    import html
    return html.unescape("\n".join(out)), z


def epub_metin(p):
    z = zipfile.ZipFile(p)
    opf = z.read("EPUB/content.opf").decode()
    spine = re.findall(r'<itemref idref="([^"]+)"', opf)
    man = dict(re.findall(r'<item id="([^"]+)" href="([^"]+)"', opf))
    import html
    parcalar = []
    for idref in spine:
        h = z.read("EPUB/" + man[idref]).decode()
        h = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", h, flags=re.S)
        parcalar.append(html.unescape(re.sub(r"<[^>]+>", " ", h)))
    return "\n".join(parcalar), z, opf, man


def ekstra(W, T):
    c = collections.Counter(T); c.subtract(collections.Counter(W))
    return {k: v for k, v in c.items() if v > 0}


def bolum_baslik_kontrol(ad, metin, basliklar):
    t = metin.replace("­", "")
    eksik = [b for _, b in basliklar if b not in t]
    kontrol(f"{ad}: 20 bölüm başlığı", not eksik and len(basliklar) == 20, f"eksik: {eksik}" if eksik else "")


def pdf_ic_denetim(ad, yol, onsozlu):
    yaz(f"\n== {ad}: {yol.relative_to(ROOT)}")
    r = PdfReader(str(yol))
    n = len(r.pages)
    boy = {(round(float(p.mediabox.width) / MM, 2), round(float(p.mediabox.height) / MM, 2)) for p in r.pages}
    kontrol(f"{ad}: bütün sayfalar 135 × 210 mm", boy == {(135.0, 210.0)}, f"{n} sayfa, {boy}")
    f = subprocess.run(["pdffonts", str(yol)], capture_output=True, text=True).stdout.splitlines()[2:]
    adlar = {l.split()[0].split("+")[-1] for l in f}
    gomulu = all(l.split()[-5] == "yes" for l in f)
    kontrol(f"{ad}: yazı tipleri gömülü ve yalnızca EB Garamond", gomulu and all(a.startswith("EBGaramond") for a in adlar), ", ".join(sorted(adlar)))
    r_ = PdfReader(str(yol))
    sayfa_m = []
    for k in range(1, len(r_.pages) + 1):
        sat = pdf_metin(yol, k, k).replace("\f", "").split("\n")
        sat = [x for x in sat if x.strip() and x.replace("\u00ad", "").strip() not in ("İkinci Çekmece", "Durmuş Ali Dal") and not x.strip().isdigit()] if k > 6 else sat
        sayfa_m.append("\n".join(sat))
    metin = "\n".join(sayfa_m)
    W, basliklar = roman_tok()
    ROMA = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]
    ilk_ac = 9 if onsozlu else 7
    akis = "".join(tok("\n".join(sayfa_m[ilk_ac - 1:])))
    kt = KANON.read_text(encoding="utf-8")
    parcalar = re.split(r"^# (\d+)\. (.+)$", kt, flags=re.M)
    bek = ""
    for i in range(1, len(parcalar), 3):
        bek += "BÖLÜM" + ROMA[int(parcalar[i])] + "".join(tok(parcalar[i + 1])) + "".join(tok(parcalar[i + 2].replace("* * *", "")))
    esit = akis == bek
    fark = next((i for i, (x, y) in enumerate(zip(akis, bek)) if x != y), min(len(akis), len(bek)))
    kontrol(f"{ad}: roman harf akışı (bölüm başlıklarıyla) kanonik metinle birebir aynı ({len(bek)} harf)", esit,
            "" if esit else f"ilk fark {fark}: PDF …{akis[max(0, fark - 30):fark + 30]}… / MD …{bek[max(0, fark - 30):fark + 30]}…")
    on_akis = "".join(tok("\n".join(sayfa_m[:ilk_ac - 1])))
    bek_on = "İkinciÇekmece" + "DurmuşAliDalİkinciÇekmeceROMAN" + "".join(tok(" ".join(l for l in (ONAY / "KUNYE_TASLAK.md").read_text(encoding="utf-8").splitlines() if not l.startswith("<!--")))) + "".join(tok((ONAY / "ITHAF.md").read_text(encoding="utf-8")))
    if onsozlu:
        bek_on += "Önsöz" + "".join(tok((U / "kaynak/ONSOZ_TASLAK.md").read_text(encoding="utf-8")))
    kontrol(f"{ad}: ön sayfaların harf akışı (yarım başlık, iç kapak, künye, ithaf{', önsöz' if onsozlu else ''}) birebir", on_akis.replace(" ", "") == bek_on, on_akis[:120] if on_akis != bek_on else "")
    bolum_baslik_kontrol(ad, metin, basliklar)
    kontrol(f"{ad}: Yazar Hakkında / biyografi yok", not any(b in metin.replace("­", "") for b in BIO_IZ))
    # ön sayfalar
    s = [pdf_metin(yol, k, k).replace("­", "").strip() for k in range(1, 9)]
    kontrol(f"{ad}: s.1 yarım başlık yalnızca kitap adı", s[0] == "İkinci Çekmece", repr(s[0]))
    kontrol(f"{ad}: s.2 boş", s[1] == "")
    kontrol(f"{ad}: s.3 iç kapak (yazar, ad, ROMAN)", "Durmuş Ali Dal" in s[2] and "İkinci" in s[2] and "Çekmece" in s[2] and re.search(r"R\s*O\s*M\s*A\s*N", s[2]) is not None)
    kontrol(f"{ad}: s.4 künye onaylı metin", all(x in " ".join(s[3].split()) for x in ["Bu eser kurgusaldır.", "Yayın bilgileri ve telif künyesi baskı öncesinde kesinleştirilecektir."]))
    kontrol(f"{ad}: s.5 ithaf aynen", s[4] == (ONAY / "ITHAF.md").read_text(encoding="utf-8").strip(), repr(s[4]))
    kontrol(f"{ad}: s.6 boş", s[5] == "")
    if onsozlu:
        kontrol(f"{ad}: s.7 önsöz, s.8 boş", s[6].startswith("Önsöz") and s[7] == "")
        ons = tok((U / "kaynak/ONSOZ_TASLAK.md").read_text(encoding="utf-8"))
        ok2, _ = altdizi(ons, tok(s[6]))
        kontrol(f"{ad}: önsöz metni eksiksiz (s.7)", ok2)
    # sayfa düzeyi denetimler
    pl = pdfplumber.open(str(yol))
    H = 210 * MM; Wd = 135 * MM
    sol, sag = 17 * MM, Wd - 17 * MM
    folyo_hata, bas_hata, tasma, bos, acilis = [], [], [], [], []
    bosluk_kayit, dul, yetim = [], [], []
    ilk_acilis = 9 if onsozlu else 7
    for k, pg in enumerate(pl.pages, start=1):
        ws = pg.extract_words(keep_blank_chars=False, use_text_flow=False, extra_attrs=["size"])
        if not ws:
            bos.append(k); continue
        for c in pg.chars:
            if c["x0"] < 10 * MM - 0.5 or c["x1"] > Wd - 10 * MM + 0.5 or c["top"] < 8 * MM or c["bottom"] > H - 6 * MM:
                tasma.append(k); break
        if k < ilk_acilis:
            continue
        txt = " ".join(w["text"] for w in ws)
        acilis_mi = re.search(r"B\s*Ö\s*L\s*Ü\s*M", txt.replace("­", "")) is not None and any(w["top"] > 40 * MM for w in ws if w["text"].startswith("B"))
        alt = [w for w in ws if w["top"] > H - 16 * MM]
        ust = [w for w in ws if w["bottom"] < 16 * MM]
        if not alt or alt[-1]["text"] != str(k):
            folyo_hata.append((k, [w["text"] for w in alt]))
        ust_t = " ".join(w["text"] for w in ust)
        if re.search(r"B\s*Ö\s*L\s*Ü\s*M\s+[IVX]+", txt) and not ust:
            acilis.append(k)
            if k % 2 == 0:
                bas_hata.append((k, "bölüm sol sayfada"))
        else:
            bek = "Durmuş Ali Dal" if k % 2 == 0 else "İkinci Çekmece"
            if ust_t.replace("­", "") != bek:
                bas_hata.append((k, ust_t))
        # gövde satırları
        govde = [w for w in ws if 16 * MM < w["top"] < H - 16 * MM]
        satirlar = collections.OrderedDict()
        for w in govde:
            key = round(w["top"] / 2)
            satirlar.setdefault(key, []).append(w)
        sl = [sorted(v, key=lambda w: w["x0"]) for v in satirlar.values()]
        sl = [l for l in sl if l and l[0]["size"] > 9.5]
        for l in sl:
            if len(l) < 4 or l[-1]["x1"] < sag - 1.5:
                continue
            gaps = [b["x0"] - a["x1"] for a, b in zip(l, l[1:])]
            fs = l[0]["size"]
            g = max(gaps) / fs
            if g > 0.75:
                bosluk_kayit.append((k, round(g, 2), " ".join(w["text"] for w in l)[:70]))
        if sl and not acilis_mi:
            ilk_s, son_s = sl[0], sl[-1]
            girinti = lambda l: l[0]["x0"] > sol + 2.5
            kisa = lambda l: l[-1]["x1"] < sag - 6
            if not girinti(ilk_s) and kisa(ilk_s) and len(sl) > 1 and not ilk_s[0]["text"].startswith("—"):
                dul.append((k, " ".join(w["text"] for w in ilk_s)[:60]))
            if girinti(son_s) and not kisa(son_s):
                yetim.append((k, " ".join(w["text"] for w in son_s)[:60]))
    kontrol(f"{ad}: sayfa numaraları fiziksel sayfa sırasıyla birebir (s.{ilk_acilis}–)", not folyo_hata, str(folyo_hata[:5]))
    kontrol(f"{ad}: üst bilgi (çift: yazar, tek: kitap adı); bölüm açılışlarında üst bilgi yok; bölümler sağ sayfada", not bas_hata, str(bas_hata[:5]))
    kontrol(f"{ad}: 20 bölüm açılışı", len(acilis) == 20, str(acilis))
    kontrol(f"{ad}: sayfa sınırına taşan karakter yok", not tasma, str(tasma[:10]))
    yaz(f"  boş sayfalar: {bos}")
    yaz(f"  aşırı kelime boşluğu (satırdaki en geniş boşluk > 0,75 em): {len(bosluk_kayit)} satır")
    for b in sorted(bosluk_kayit, key=lambda x: -x[1])[:8]:
        yaz(f"    s.{b[0]} {b[1]} em: {b[2]}")
    sys.path.insert(0, str(ROOT / "araclar"))
    import uretim_mizanpaj as mz
    dul = [(k, m) for k, m, _ in mz.duller(mz.analiz(yol), ilk_acilis)]
    yaz(f"  dul satır (sayfa başında önceki sayfadan taşan paragrafın kısa son satırı; sahne ayracı sonrası hariç): {len(dul)} {dul}")
    yaz(f"  yetim satır adayı (sayfa sonunda paragrafın ilk satırı): {len(yetim)} {yetim}")
    return n, acilis, bos, bosluk_kayit, dul, yetim


def main():
    yaz("# Kitap üretimi doğrulama çıktısı")
    sha = hashlib.sha256(KANON.read_bytes()).hexdigest()
    kontrol("Kanonik roman metni V4 FINAL ile aynı (SHA-256)", sha == KANON_SHA, sha[:16])
    d = subprocess.run(["git", "diff", "--stat", "d5e38b5", "--", "bolumler", "teslim/IKINCI_CEKMECE_FINAL.md"], capture_output=True, text=True, cwd=ROOT).stdout.strip()
    kontrol("bolumler/ ve kanonik metin V4 FINAL commit'inden beri değişmedi (git diff)", d == "", d)
    W, basliklar = roman_tok()
    t = KANON.read_text(encoding="utf-8")
    kontrol("Kanonik metin: 20 bölüm, 1–20 sırayla", [int(n) for n, _ in basliklar] == list(range(1, 21)))
    yaz(f"  roman sözcük sayısı (Yöntem A): {len(TOK.findall(re.sub(r'^#.*$', '', t, flags=re.M).replace('* * *', '')))}")

    sonuc = {}
    sonuc["ic"] = pdf_ic_denetim("İç blok (önsözlü)", U / "02_MATBAA/IKINCI_CEKMECE_BASKI_IC_BLOK.pdf", True)
    sonuc["os"] = pdf_ic_denetim("Önsözsüz PDF", U / "01_TAM_KITAP/IKINCI_CEKMECE_ONSOZSUZ.pdf", False)

    # tam kitap
    yaz("\n== Tam kitap PDF")
    tk = U / "01_TAM_KITAP/IKINCI_CEKMECE_TAM_KITAP.pdf"
    r = PdfReader(str(tk)); ic = PdfReader(str(U / "02_MATBAA/IKINCI_CEKMECE_BASKI_IC_BLOK.pdf"))
    kontrol("Tam kitap: sayfa sayısı = iç blok + 4 (ön kapak, kapak içi, kapak içi, arka kapak)", len(r.pages) == len(ic.pages) + 4, f"{len(r.pages)} = {len(ic.pages)} + 4")
    boy = {(round(float(p.mediabox.width) / MM, 1), round(float(p.mediabox.height) / MM, 1)) for p in r.pages}
    kontrol("Tam kitap: bütün sayfalar 135 × 210 mm", boy == {(135.0, 210.0)}, str(boy))
    im1 = r.pages[0]["/Resources"].get("/XObject", {}); imz = r.pages[-1]["/Resources"].get("/XObject", {})
    kontrol("Tam kitap: ilk ve son sayfa renkli kapak görseli", len(im1) == 1 and len(imz) == 1)
    kontrol("Tam kitap: 2. ve sondan 2. sayfa boş kapak içi", pdf_metin(tk, 2, 2).strip() == "" and pdf_metin(tk, len(r.pages) - 1, len(r.pages) - 1).strip() == "")
    ayni = all(pdf_metin(tk, k + 2, k + 2) == pdf_metin(U / "02_MATBAA/IKINCI_CEKMECE_BASKI_IC_BLOK.pdf", k, k) for k in (1, 5, 7, 9, 100, len(ic.pages) - 1))
    kontrol("Tam kitap: iç sayfalar iç blokla aynı (örnek 6 sayfa metin karşılaştırması)", ayni)
    f = subprocess.run(["pdffonts", str(tk)], capture_output=True, text=True).stdout.splitlines()[2:]
    kontrol("Tam kitap: bütün yazı tipleri gömülü EB Garamond", all(l.split()[-5] == "yes" and "EBGaramond" in l for l in f))
    kontrol("Tam kitap: /PageLayout TwoPageRight", str(r.trailer["/Root"].get("/PageLayout")) == "/TwoPageRight")

    # EPUB
    yaz("\n== EPUB")
    ep = U / "01_TAM_KITAP/IKINCI_CEKMECE.epub"
    ec = subprocess.run([sys.executable, "-m", "epubcheck", str(ep)], capture_output=True, text=True)
    kontrol("EPUB: epubcheck hatasız", ec.returncode == 0, (ec.stdout + ec.stderr).strip()[:300])
    metin, z, opf, man = epub_metin(ep)
    ok, i = altdizi(W, tok(metin))
    kontrol(f"EPUB: roman metninin bütün sözcükleri sırasıyla", ok, "" if ok else f"konum {i}")
    bolum_baslik_kontrol("EPUB", metin, basliklar)
    tum = "".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist() if n.endswith((".xhtml", ".opf", ".ncx")))
    kontrol("EPUB: Yazar Hakkında / biyografi yok (bütün XHTML, OPF, NCX)", not any(b in tum for b in BIO_IZ))
    kontrol("EPUB: dil tr, başlık ve yazar metaverisi", "<dc:language>tr</dc:language>" in opf and "İkinci Çekmece</dc:title>" in opf and "Durmuş Ali Dal</dc:creator>" in opf)
    kontrol("EPUB: kapak görseli (cover-image)", 'properties="cover-image"' in opf)
    nav = z.read("EPUB/nav.xhtml").decode()
    linkler = re.findall(r'href="([^"]+)"', nav)
    kirik = []
    for l in linkler:
        dosya, _, frag = l.partition("#")
        yolu = "EPUB/" + (dosya or "nav.xhtml")
        if yolu not in z.namelist():
            kirik.append(l); continue
        if frag and f'id="{frag}"' not in z.read(yolu).decode():
            kirik.append(l)
    toc = re.search(r'<nav epub:type="toc".*?</nav>', nav, flags=re.S).group(0)
    kontrol(f"EPUB: nav bağlantıları çalışıyor ({len(linkler)} bağlantı)", not kirik, str(kirik[:5]))
    kontrol("EPUB: içindekiler = Önsöz + 20 bölüm", toc.count("<li") == 21 and "Önsöz" in toc, f"{toc.count('<li')} öğe")
    css = "".join(z.read(n).decode() for n in z.namelist() if n.endswith(".css"))
    kontrol("EPUB: CSS metin rengi, arka plan ve px/pt ölçüsü dayatmıyor", not re.search(r"(^|[;{\s])(color|background)\s*:", css) and not re.search(r"\d(px|pt)\b", css))
    kontrol("EPUB: ithaf, künye, önsöz ön kısım (frontmatter)", tum.count('epub:type="frontmatter"') >= 3 and 'epub:type="dedication"' in tum and 'epub:type="preface"' in tum)

    # DOCX
    yaz("\n== DOCX")
    for ad, yol, onsozlu in (("Kitap DOCX", U / "01_TAM_KITAP/IKINCI_CEKMECE_KITAP.docx", True), ("Müsvedde DOCX", U / "01_TAM_KITAP/IKINCI_CEKMECE_MUSVEDDE.docx", False)):
        m, z = docx_metin(yol)
        kontrol(f"{ad}: XML parçaları iyi biçimli", True)
        ok, i = altdizi(W, tok(m))
        kontrol(f"{ad}: roman metninin bütün sözcükleri sırasıyla", ok, "" if ok else f"konum {i}: {' '.join(W[max(0,i-5):i+5])}")
        bolum_baslik_kontrol(ad, m, basliklar)
        kontrol(f"{ad}: Yazar Hakkında / biyografi yok", not any(b in m for b in BIO_IZ))
        kontrol(f"{ad}: önsöz {'var' if onsozlu else 'yok'}", ("Önsöz" in m) == onsozlu)

    # MD
    yaz("\n== Markdown")
    km = (U / "01_TAM_KITAP/IKINCI_CEKMECE_KITAP.md").read_text(encoding="utf-8")
    kontrol("Kitap MD: kanonik roman metniyle bitiyor (birebir)", km.endswith(KANON.read_text(encoding="utf-8")))
    kontrol("Kitap MD: Yazar Hakkında / biyografi yok", not any(b in km for b in BIO_IZ))

    # kapak
    yaz("\n== Kapak")
    kp = U / "02_MATBAA/TAM_KAPAK_FINAL.pdf"
    kr = PdfReader(str(kp)).pages[0]
    w_mm, h_mm = float(kr.mediabox.width) / MM, float(kr.mediabox.height) / MM
    trim = [round(float(v) / MM, 2) for v in kr.trimbox]
    sirt = round(w_mm - 6 - 270, 2)
    kontrol("Tam kapak PDF: yükseklik 216 mm (210 + 2 × 3 mm taşma)", abs(h_mm - 216) < 0.05, f"{w_mm:.2f} × {h_mm:.2f} mm, sırt {sirt} mm")
    kontrol("Tam kapak PDF: TrimBox 3 mm içeride", trim[0] == 3.0 and trim[1] == 3.0 and abs(trim[3] - 213) < 0.05, str(trim))
    kt = " ".join(pdf_metin(kp).split())
    paragraflar = [" ".join(p.split()) for p in (ONAY / "ARKA_KAPAK.md").read_text(encoding="utf-8").split("\n\n") if p.strip()]
    eks = [p for p in paragraflar if p.replace("'", "’") not in kt]
    kontrol("Arka kapak: onaylı metnin 5 paragrafı eksiksiz ve birebir", not eks and len(paragraflar) == 5, str(eks))
    kontrol("Arka kapak: slogan tırnaksız (roman alıntısı gibi sunulmuyor)", "Bazı gerçekler saklanmaz," in kt and "“Bazı" not in kt and '"Bazı' not in kt)
    kontrol("Sırt: yazar adı ve kitap adı gerçek yazı katmanında", "Durmuş Ali Dal" in kt and "İkinci Çekmece" in kt)
    kontrol("Kapak: ISBN, barkod, yayınevi ve biyografi metni yok", not re.search(r"ISBN|Yayınları|Yayınevi|barkod", kt, re.I) and not any(b in kt for b in BIO_IZ))
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    for ad, bek in (("TAM_KAPAK_FINAL.png", (w_mm, 216)), ("ON_KAPAK_FINAL.png", (138, 216)), ("ARKA_KAPAK_FINAL.png", (138, 216)), ("KITAP_SIRTI_FINAL.png", (sirt, 216))):
        im = Image.open(U / "02_MATBAA" / ad)
        mm = (im.width / 300 * 25.4, im.height / 300 * 25.4)
        kontrol(f"{ad}: {im.width} × {im.height} px = {mm[0]:.1f} × {mm[1]:.1f} mm @300 ppi", abs(mm[0] - bek[0]) < 0.3 and abs(mm[1] - bek[1]) < 0.3)
    ek = Image.open(U / "01_TAM_KITAP/E_KITAP_KAPAGI.jpg")
    kontrol("E_KITAP_KAPAGI.jpg: 1600 × 2400 px, RGB", ek.size == (1600, 2400) and ek.mode == "RGB")

    # uydurma yayın bilgisi taraması (kitap çıktıları)
    yaz("\n== Uydurma yayın bilgisi taraması")
    hepsi = pdf_metin(U / "02_MATBAA/IKINCI_CEKMECE_BASKI_IC_BLOK.pdf") + docx_metin(U / "01_TAM_KITAP/IKINCI_CEKMECE_KITAP.docx")[0] + epub_metin(ep)[0] + km
    bul = sorted(set(re.findall(r"ISBN[^\n]{0,20}|[A-ZÇĞİÖŞÜ][a-zçğıöşü]+ Yayınları|Baskı:[^\n]{0,20}|Matbaa[^\n]{0,20}|Sertifika No[^\n]{0,10}|©[^\n]{0,30}", hepsi)))
    kontrol("Kitap çıktılarında ISBN, yayınevi, baskı, matbaa, sertifika no ya da © ibaresi yok", not bul, str(bul))

    yaz("\n" + ("SONUÇ: GEÇTİ" if not HATA else f"SONUÇ: {len(HATA)} HATA: {HATA}"))
    (ROOT / "editor/uretim").mkdir(parents=True, exist_ok=True)
    (ROOT / "editor/uretim/DOGRULAMA_CIKTISI.txt").write_text("\n".join(CIKTI) + "\n", encoding="utf-8")
    sys.exit(1 if HATA else 0)


if __name__ == "__main__":
    main()
