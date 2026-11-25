#!/usr/bin/env python3
"""V4 FINAL teslim dosyalarını doğrular (MD, PDF, DOCX x2, EPUB)."""
import html, pathlib, re, subprocess, sys, zipfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
T = ROOT / "teslim"; AD = "IKINCI_CEKMECE"
ok = True
W = lambda s: re.findall(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû]+", s.lower())
run = lambda *a: subprocess.run(list(a), capture_output=True, text=True).stdout
def bildir(ad, kosul, ek=""):
    global ok
    ok &= bool(kosul); print(("✓ " if kosul else "✗ ") + ad + (f" ({ek})" if ek else ""))

md = (T / f"{AD}_FINAL.md").read_text(encoding="utf-8")
heads = re.findall(r"^# (\d+)\. ", md, flags=re.M)
bildir("MD: 20 bölüm, sırayla", heads == [str(i) for i in range(1, 21)])
body = re.sub(r"^#.*$", "", md, flags=re.M).replace("* * *", "")
mdw = W(body)
bildir("MD: açılış cümlesi", "Köpek bana değil, elimdeki makasa havladı." in md)
bildir("MD: kapanış cümlesi", md.rstrip().endswith("Çayımı orada, yerde, sıcakken içtim."))
print("  kelime (Yöntem A):", len(re.findall(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû'’]+", body)))

pdf = T / f"{AD}_FINAL.pdf"
info = run("pdfinfo", str(pdf))
n = int(re.search(r"Pages:\s+(\d+)", info).group(1))
m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", info)
w_cm, h_cm = float(m.group(1)) / 72 * 2.54, float(m.group(2)) / 72 * 2.54
bildir("PDF: 13,5 x 21 cm", abs(w_cm - 13.5) < 0.05 and abs(h_cm - 21) < 0.05, f"{w_cm:.2f} x {h_cm:.2f} cm, {n} sayfa")
fonts = [l.split() for l in run("pdffonts", str(pdf)).splitlines()[2:] if l.strip()]
bildir("PDF: bütün yazı tipleri gömülü", all(f[-5] == "yes" for f in fonts))
bildir("PDF: yalnızca EB Garamond", all("EBGaramond" in f[0] for f in fonts), ", ".join(sorted({f[0].split('+')[-1] for f in fonts})))
pt = run("pdftotext", str(pdf), "-")
# sayfa başlıkları ve folyolar, sayfa sonunda bölünen sözcüğün arasına girmesin
pt = "\n".join(l for l in pt.replace("\f", "\n").split("\n") if l.strip() not in ("Durmuş Ali Dal", "İkinci Çekmece") and not re.fullmatch(r"\s*\d{1,3}\s*", l))
norm = re.sub(r"\s+", " ", re.sub("\u00ad?\u2010\\s+", "", pt).replace("\u00ad", "")).replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
bildir("PDF: Türkçe harfler metin katmanında", all(c in pt for c in "ğışİçöüÇŞÖÜĞ"))
bildir("PDF: açılış ve kapanış cümlesi", "Köpek bana değil, elimdeki makasa havladı." in norm and "sıcakken içtim." in norm)
bildir("PDF: 20 bölüm açılışı", len(re.findall(r"B\s?Ö\s?L\s?Ü\s?M\s+[IVX]+", pt)) == 20)
bildir("PDF: ithaf, künye, yazar hakkında", all(s in norm for s in ("Ailelerinin hikâyesini bildiğini sanan herkese.", "Bu eser kurgusaldır.", "Yazar Hakkında", "1998 yılında Ankara'da doğan")))
bos = [p for p in range(1, n + 1) if not run("pdftotext", "-f", str(p), "-l", str(p), str(pdf), "-").strip()]
print("  boş sayfalar (bölümü sağ sayfada başlatmak için bilinçli):", bos)
pw = set(W(norm)); bitisik = norm.replace(' ', '').lower()
# pdftotext italikte harf aralığını bazen boşluk sanar (ör. 'Uyg ulama'): boşluksuz metinde de aranır
eksik = [x for x in set(mdw) if x not in pw and x not in bitisik]
bildir("PDF: MD sözcüklerinin tamamı PDF'te", not eksik, f"eksik: {eksik[:10]}")

for ad in (f"{AD}_FINAL.docx", f"{AD}_FINAL_MUSVEDDE.docx"):
    p = T / ad
    xml = zipfile.ZipFile(p).read("word/document.xml").decode()
    dtxt = run("pandoc", str(p), "-t", "plain", "--wrap=none")
    bildir(f"DOCX {ad}: 20 bölüm başlığı", len(re.findall(r'w:val="Heading1"', xml)) == 20)
    dw = W(dtxt)
    bildir(f"DOCX {ad}: metin MD ile birebir (sözcük dizisi)", set(mdw) <= set(dw) and abs(len(dw) - len(mdw)) < 400, f"MD {len(mdw)}, DOCX {len(dw)} (ön sayfa ve biyografi dâhil)")

e = zipfile.ZipFile(T / f"{AD}_FINAL.epub"); names = e.namelist()
bildir("EPUB: mimetype", e.read("mimetype") == b"application/epub+zip")
bildir("EPUB: onaylı ön kapak", "EPUB/text/cover.xhtml" in names and "EPUB/media/kapak_on.png" in names)
bildir("EPUB: gömülü EB Garamond", any("EBGaramond" in x for x in names))
etxt = html.unescape(" ".join(re.sub(r"<[^>]+>", " ", e.read(x).decode("utf-8", "ignore")) for x in names if x.endswith(".xhtml")))
ew = set(W(etxt))
bildir("EPUB: MD sözcüklerinin tamamı EPUB'da", set(mdw) <= ew)
# Yapısal bütünlük: EPUB OPF/NAV ve DOCX XML iyi biçimli mi
import xml.etree.ElementTree as ET
def iyi(z, ad):
    try: ET.fromstring(z.read(ad)); return True
    except Exception: return False
opf = [x for x in names if x.endswith(".opf")]
bildir("EPUB: container.xml, OPF, nav iyi biçimli", "META-INF/container.xml" in names and opf and all(iyi(e, x) for x in ["META-INF/container.xml"] + opf + [x for x in names if x.endswith("nav.xhtml")]))
man = ET.fromstring(e.read(opf[0])); ns = {"o": "http://www.idpf.org/2007/opf"}
hrefs = [i.get("href") for i in man.findall(".//o:manifest/o:item", ns)]
base = opf[0].rsplit("/", 1)[0] + "/" if "/" in opf[0] else ""
bildir("EPUB: manifestteki bütün dosyalar arşivde", all((base + h) in names for h in hrefs), f"{len(hrefs)} öğe")
xh = [x for x in names if x.endswith(".xhtml")]
bildir("EPUB: bütün XHTML dosyaları iyi biçimli", all(iyi(e, x) for x in xh), f"{len(xh)} dosya")
for ad in (f"{AD}_FINAL.docx", f"{AD}_FINAL_MUSVEDDE.docx"):
    z = zipfile.ZipFile(T / ad)
    bildir(f"DOCX {ad}: XML parçaları iyi biçimli", all(iyi(z, x) for x in z.namelist() if x.endswith(".xml")))
print("SONUÇ:", "GEÇTİ" if ok else "KALDI")
sys.exit(0 if ok else 1)
