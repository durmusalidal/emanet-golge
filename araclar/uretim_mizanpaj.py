#!/usr/bin/env python3
"""Dul satır düzeltme döngüsü (iç blok).

Dul satır: önceki sayfadan taşan paragrafın tek son satırının yeni sayfanın başında kalması.
Chromium `widows:2; orphans:2` kuralını üç satırlık paragraflarda (2+1) uygulayamıyor. Klasik dizgi
çözümü uygulanır: dul satırın önceki sayfasında son satırı kısa olan bir paragraf çok hafif sıkıştırılır
(kelime aralığı -0,04 em, harf aralığı -0,008 em), paragraf bir satır kısalır, içerik yukarı kayar.
Metin değişmez. Seçimler uretim/kaynak/MIZANPAJ_AYAR.json dosyasına yazılır.
Kullanım: python3 araclar/uretim_mizanpaj.py [tur_sayisi]
"""
import json, pathlib, re, subprocess, sys
import pdfplumber

ROOT = pathlib.Path(__file__).resolve().parent.parent
AYAR = ROOT / "uretim/kaynak/MIZANPAJ_AYAR.json"
KANON = ROOT / "teslim/IKINCI_CEKMECE_FINAL.md"
ONSOZ = ROOT / "uretim/kaynak/ONSOZ_TASLAK.md"
CIKTI = ROOT / "uretim/02_MATBAA/IKINCI_CEKMECE_BASKI_IC_BLOK.pdf"
TOK = re.compile(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû]+")
MM = 72 / 25.4
H, W = 210 * MM, 135 * MM
SOL, SAG = 17 * MM, W - 17 * MM


def paragraflar():
    t = KANON.read_text(encoding="utf-8")
    return [" ".join(b.split()) for b in t.split("\n\n") if b.strip() and not b.startswith("#") and b.strip() != "* * *"]


def satirlar(pg):
    govde = [c for c in pg.chars if 16 * MM < c["top"] < H - 16 * MM and c["size"] > 9.5]
    gr = {}
    for c in govde:
        gr.setdefault(round(c["top"] / 2), []).append(c)
    out = []
    for k in sorted(gr):
        cs = sorted(gr[k], key=lambda c: c["x0"])
        s, onceki = "", None
        for c in cs:
            if onceki is not None and c["x0"] - onceki["x1"] > 0.18 * c["size"]:
                s += " "
            s += c["text"]; onceki = c
        s = s.replace("­", "").rstrip("‐")
        out.append({"top": cs[0]["top"], "bottom": max(c["bottom"] for c in cs), "x0": cs[0]["x0"], "x1": cs[-1]["x1"], "metin": s})
    return out


def susler(pg):
    return [o for o in (pg.curves + pg.lines) if 16 * MM < o["top"] < H - 16 * MM]


def analiz(pdf):
    pl = pdfplumber.open(str(pdf))
    sayfalar = []
    for k, pg in enumerate(pl.pages, start=1):
        txt = pg.extract_text() or ""
        acilis = re.search(r"B\s*Ö\s*L\s*Ü\s*M\s+[IVX]+", txt) is not None and not [w for w in pg.extract_words() if w["bottom"] < 16 * MM]
        sayfalar.append({"k": k, "satir": satirlar(pg), "sus": susler(pg), "acilis": acilis})
    return sayfalar


def duller(sayfalar, ilk):
    sonuc = []
    for i, s in enumerate(sayfalar):
        if s["k"] < ilk or s["acilis"] or not s["satir"]:
            continue
        on = sayfalar[i - 1]
        if not on["satir"]:
            continue
        a = s["satir"][0]
        girintili = a["x0"] > SOL + 2.5
        kisa = a["x1"] < SAG - 6
        sus_ustte = any(o["bottom"] <= a["top"] for o in s["sus"])
        on_sus_sonda = any(o["top"] >= on["satir"][-1]["bottom"] for o in on["sus"])
        tek_satir_para = len(s["satir"]) > 1 and s["satir"][1]["x0"] > SOL + 2.5
        if not girintili and kisa and not sus_ustte and not on_sus_sonda:
            sonuc.append((s["k"], a["metin"], tek_satir_para))
    return sonuc


def para_sonlari(on, paras, harici, uzun_once):
    """Önceki sayfadaki paragraf son satırları (tam dolu olmayan, paragrafı en az 2 satır), anahtarı tekil olanlar."""
    st = on["satir"]
    c = []
    for j, l in enumerate(st):
        if j == 0 or l["x1"] >= SAG - 1.5 or l["x0"] > SOL + 2.5:
            continue
        sonraki_girinti = j + 1 < len(st) and st[j + 1]["x0"] > SOL + 2.5
        sus_arada = any(o["top"] >= l["bottom"] and (j + 1 == len(st) or o["bottom"] <= st[j + 1]["top"]) for o in on["sus"])
        if not (sonraki_girinti or sus_arada):
            continue
        anahtar = "".join(TOK.findall(l["metin"]))
        if len(anahtar) < 6 or anahtar in harici:
            continue
        if len([p for p in paras if "".join(TOK.findall(p)).endswith(anahtar)]) != 1:
            continue
        c.append((l["x1"] - l["x0"], anahtar))
    c.sort(reverse=uzun_once)
    return [a for _, a in c]


def a_sayisi(on):
    """Dul satırın paragrafının önceki sayfadaki satır sayısı (sondan geriye, girintili satıra kadar)."""
    st = on["satir"]; a = 0
    for l in reversed(st):
        a += 1
        if l["x0"] > SOL + 2.5:
            break
    return a


def derle():
    subprocess.run([sys.executable, str(ROOT / "araclar/uretim_pdf.py"), str(KANON), str(CIKTI), str(ONSOZ)], check=True, capture_output=True)


def kimlik(m):
    return "".join(TOK.findall(m))[:30]


def main():
    turlar = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    ayar = json.loads(AYAR.read_text(encoding="utf-8")) if AYAR.exists() else {}
    paras = paragraflar()
    deneme = {}      # dul kimliği -> denenmiş strateji sayısı
    son_ekleme = {}  # dul kimliği -> bu turda eklenen anahtarlar
    for tur in range(1, turlar + 1):
        AYAR.write_text(json.dumps(ayar, ensure_ascii=False, indent=1), encoding="utf-8")
        derle()
        sayfalar = analiz(CIKTI)
        d = duller(sayfalar, 9)
        print(f"tur {tur}: {len(ayar)} ayar, dul satır {len(d)}: {[(k, m[:30]) for k, m, _ in d]}", flush=True)
        if not d:
            break
        # hâlâ duran dullar için önceki denemeyi geri al
        for k, m, _ in d:
            for a in son_ekleme.pop(kimlik(m), []):
                ayar.pop(a, None)
        son_ekleme = {}
        for k, m, _ in d:
            kid = kimlik(m); n = deneme.get(kid, 0); deneme[kid] = n + 1
            on = sayfalar[k - 2]
            a = a_sayisi(on)
            geri = [sayfalar[k - 2 - g] for g in range(0, 3) if k - 2 - g >= 8 and not sayfalar[k - 2 - g]["acilis"]]
            if n % 2 == 0:   # sıkıştır: bir satır yukarı
                aday = [x for sp in geri for x in para_sonlari(sp, paras, set(ayar), uzun_once=False)][n // 2: n // 2 + 1]
                sec = [(x, "sik") for x in aday]
            else:            # aç: a>=3 ise bir, a==2 ise iki satır aşağı
                s = 1 if a >= 3 else 2
                aday = [x for sp in geri for x in para_sonlari(sp, paras, set(ayar), uzun_once=True)]
                sec = [(x, "gevsek") for x in aday[(n // 2) * s:(n // 2) * s + s]]
            for x, sinif in sec:
                ayar[x] = sinif
            son_ekleme[kid] = [x for x, _ in sec]
    AYAR.write_text(json.dumps(ayar, ensure_ascii=False, indent=1), encoding="utf-8")
    derle()
    d = duller(analiz(CIKTI), 9)
    print(f"son: {len(ayar)} ayar, dul satır {len(d)}: {[(k, m[:40]) for k, m, _ in d]}")
    print(json.dumps(ayar, ensure_ascii=False))


if __name__ == "__main__":
    main()
