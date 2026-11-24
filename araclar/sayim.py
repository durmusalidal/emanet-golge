#!/usr/bin/env python3
"""V1/V2 metin ölçümü. Aynı yöntem her iki sürüme uygulanır.
Kullanım: python3 araclar/sayim.py <markdown_dosyası> [...]
 - Yöntem A (proje): durum.py ile aynı; başlık satırları ve '* * *' hariç, harf/rakam dizileri.
 - Yöntem B (alternatif): boşlukla bölünen parçalar; yalnızca noktalamadan oluşan parçalar ve başlıklar hariç.
"""
import re, sys, pathlib
PHR = ["sonra", "bir şey", "belki", "bir süre", "bilmiyorum", "bir an", "defterime yazdım",
       "bir şey söylemedi", "başını salladı", "baktı", "sustu", "çay"]
def olc(t):
    body = re.sub(r"^#.*$", "", t, flags=re.M).replace("* * *", "")
    a = len(re.findall(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû'’]+", body))
    b = len([x for x in body.split() if re.search(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû]", x)])
    low = body.lower()
    fr = {p: len(re.findall(r"(?<!\w)" + re.escape(p) + r"(?!\w)", low)) for p in PHR}
    return a, b, fr
for f in sys.argv[1:]:
    a, b, fr = olc(pathlib.Path(f).read_text(encoding="utf-8"))
    print(f"{f}\n  Yöntem A: {a}  Yöntem B: {b}")
    print("  " + " · ".join(f"{k}: {v}" for k, v in fr.items()))
