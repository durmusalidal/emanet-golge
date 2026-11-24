#!/usr/bin/env python3
"""Teslim dosyalarının açılabildiğini ve 18 bölümü içerdiğini doğrular."""
import subprocess, zipfile, re, pathlib, sys
T = pathlib.Path(__file__).resolve().parent.parent / "teslim"
ok = True
md = (T/"EMANET_GOLGE.md").read_text(encoding="utf-8")
heads = re.findall(r"^# (\d+)\. ", md, flags=re.M)
print("MD  :", len(heads), "bölüm", "✓" if heads == [str(i) for i in range(1,19)] else "✗"); ok &= heads == [str(i) for i in range(1,19)]
# DOCX
z = zipfile.ZipFile(T/"EMANET_GOLGE.docx"); xml = z.read("word/document.xml").decode()
txt = subprocess.run(["pandoc", str(T/"EMANET_GOLGE.docx"), "-t", "plain"], capture_output=True, text=True).stdout
dn = len(re.findall(r'w:val="Heading1"', xml))
print("DOCX:", dn, "bölüm başlığı,", "Türkçe karakter ✓" if all(c in txt for c in "ğışİçöüÇŞÖÜ") else "Türkçe karakter ✗"); ok &= dn == 18
# PDF
info = subprocess.run(["pdfinfo", str(T/"EMANET_GOLGE.pdf")], capture_output=True, text=True).stdout
pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
fonts = subprocess.run(["pdffonts", str(T/"EMANET_GOLGE.pdf")], capture_output=True, text=True).stdout
pt = subprocess.run(["pdftotext", str(T/"EMANET_GOLGE.pdf"), "-"], capture_output=True, text=True).stdout
emb = all(l.split()[-5] == "yes" for l in fonts.splitlines()[2:] if l.strip())
norm = re.sub(r"\s+", " ", pt)
last_ok = "sıcakken içtim" in norm and "Köpek bana değil" in norm
print("PDF :", pages, "sayfa, gömülü yazı tipi", "✓" if emb else "✗", "| son paragraf", "✓" if last_ok else "✗", "| İçindekiler", "✓" if "İçindekiler" in pt else "✗")
ok &= emb and "İçindekiler" in pt
# EPUB
e = zipfile.ZipFile(T/"EMANET_GOLGE.epub"); names = e.namelist()
chap = [n for n in names if re.search(r"ch\d+\.xhtml$", n)]
print("EPUB:", len(chap), "içerik dosyası,", "mimetype ✓" if e.read("mimetype") == b"application/epub+zip" else "mimetype ✗")
# kelime sayısı tutarlılığı
w = lambda s: len(re.findall(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû'’]+", s))
print("Kelime (MD, başlıklar hariç):", w(re.sub(r"^#.*$", "", md, flags=re.M).replace("* * *", "")))
sys.exit(0 if ok else 1)
