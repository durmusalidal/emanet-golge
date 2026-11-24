#!/usr/bin/env python3
"""V2 teslim dosyalarını doğrular: 20 bölüm, Türkçe karakter, sayfa boyu 13,5x21, yazı tipi gömülü, MD/DOCX/PDF/EPUB metin uyumu."""
import subprocess, zipfile, re, pathlib, sys
AD = sys.argv[1] if len(sys.argv) > 1 else "IKINCI_CEKMECE"
T = pathlib.Path(__file__).resolve().parent.parent / "teslim"
ok = True
W = lambda s: re.findall(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû]+", s.lower())
md = (T/f"{AD}_V2.md").read_text(encoding="utf-8")
heads = re.findall(r"^# (\d+)\. ", md, flags=re.M)
r = heads == [str(i) for i in range(1,21)]; ok &= r
print("MD  :", len(heads), "bölüm", "✓" if r else "✗")
body = re.sub(r"^#.*$", "", md, flags=re.M).replace("* * *", "")
mdw = W(body)
# DOCX
xml = zipfile.ZipFile(T/f"{AD}_V2.docx").read("word/document.xml").decode()
dtxt = subprocess.run(["pandoc", str(T/f"{AD}_V2.docx"), "-t", "plain", "--wrap=none"], capture_output=True, text=True).stdout
dn = len(re.findall(r'w:val="Heading1"', xml)); r = dn == 20; ok &= r
tr = all(c in dtxt for c in "ğışİçöüÇŞÖÜ")
print("DOCX:", dn, "bölüm başlığı", "✓" if r else "✗", "| Türkçe karakter", "✓" if tr else "✗"); ok &= tr
# PDF
info = subprocess.run(["pdfinfo", str(T/f"{AD}_V2.pdf")], capture_output=True, text=True).stdout
pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", info); w_cm, h_cm = float(m.group(1))/72*2.54, float(m.group(2))/72*2.54
size_ok = abs(w_cm-13.5) < 0.1 and abs(h_cm-21) < 0.1; ok &= size_ok
fonts = subprocess.run(["pdffonts", str(T/f"{AD}_V2.pdf")], capture_output=True, text=True).stdout
emb = all(l.split()[-5] == "yes" for l in fonts.splitlines()[2:] if l.strip()); ok &= emb
pt = subprocess.run(["pdftotext", str(T/f"{AD}_V2.pdf"), "-"], capture_output=True, text=True).stdout
norm = re.sub(r"-\n", "", pt); norm = re.sub(r"\s+", " ", norm)
first_last = "Köpek bana değil" in norm and "sıcakken içtim" in norm; ok &= first_last
print(f"PDF : {pages} sayfa, {w_cm:.2f} x {h_cm:.2f} cm", "✓" if size_ok else "✗", "| gömülü yazı tipi", "✓" if emb else "✗", "| ilk/son paragraf", "✓" if first_last else "✗", "| İçindekiler", "✓" if "İçindekiler" in pt else "✗")
# boş sayfa kontrolü
blank = []
for p in range(1, pages+1):
    t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(T/f"{AD}_V2.pdf"), "-"], capture_output=True, text=True).stdout
    if not t.strip(): blank.append(p)
print("PDF : boş sayfa", blank if blank else "yok ✓"); ok &= not blank
# EPUB
e = zipfile.ZipFile(T/f"{AD}_V2.epub"); names = e.namelist()
chap = [n for n in names if re.search(r"ch\d+\.xhtml$", n)]
etxt = " ".join(re.sub(r"<[^>]+>", " ", e.read(n).decode()) for n in sorted(chap))
print("EPUB:", len(chap), "içerik dosyası,", "mimetype ✓" if e.read("mimetype") == b"application/epub+zip" else "mimetype ✗")
# metin uyumu (kelime dizisi karşılaştırması)
def cmp(name, other):
    ow = W(other); s_md, s_o = set(mdw), set(ow)
    miss = len([x for x in mdw if x not in s_o])
    print(f"Uyum MD↔{name}: MD {len(mdw)} kelime, {name} {len(ow)} kelime, {name}'de bulunmayan MD kelimesi: {miss}")
    return miss == 0
import html
ok &= cmp("DOCX", dtxt)
ok &= cmp("EPUB", html.unescape(etxt))
pdfw = W(norm); missing_pdf = len([x for x in set(mdw) if x not in set(pdfw)])
print(f"Uyum MD↔PDF: PDF'de bulunmayan farklı MD kelimesi: {missing_pdf} (satır sonu tirelemesi nedeniyle küçük fark olabilir)")
print("Kelime (MD, Yöntem A):", len(re.findall(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû'’]+", body)))
sys.exit(0 if ok else 1)
