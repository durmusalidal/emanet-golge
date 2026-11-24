#!/usr/bin/env python3
"""Bölüm kelime sayılarını hesaplar ve YAZIM_DURUMU.md'deki tabloyu günceller.
Kullanım: python3 araclar/durum.py   (repo kökünden)"""
import re, pathlib, subprocess, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
B = ROOT / "bolumler"
PLAN = ["01_Muhur_Sokumu","02_Kilitli_Konsol","03_Cihazin_Sesi","04_Evdeki_Sandik","05_Itiraz_ve_Tehdit",
"06_Gizli_Atolye","07_Gecmisin_Parcalari","08_Kayip_Tablo","09_Resmi_Yalan","10_Sessizlik_Anlasmasi",
"11_Kayitlarin_Devami","12_Kusatma","13_Duvarin_Ardi","14_Kemikler_ve_Esyalar","15_Buyuk_Itiraf",
"16_Anneyle_Hesaplasma","17_Envanterin_Sonu","18_Emanetin_Iadesi"]
def words(t):
    t = re.sub(r"^#.*$", "", t, flags=re.M)      # başlık satırları sayılmaz
    t = t.replace("* * *", "")
    return len(re.findall(r"[0-9A-Za-zÇĞİÖŞÜçğıöşüÂâÎîÛû'’]+", t))
rows, total, done = [], 0, 0
for p in PLAN:
    f = B / f"{p}.md"
    n = words(f.read_text(encoding="utf-8")) if f.exists() else 0
    st = "tamam" if n >= 1500 else ("yarım" if n else "yazılmadı")
    done += st == "tamam"; total += n
    rows.append(f"| {p[:2]} | {p[3:].replace('_',' ')} | {n} | {st} |")
table = "| No | Bölüm | Kelime | Durum |\n|---|---|---|---|\n" + "\n".join(rows) + f"\n| | **Toplam** | **{total}** | **{done}/18** |"
d = ROOT / "YAZIM_DURUMU.md"; s = d.read_text(encoding="utf-8")
s = re.sub(r"<!-- TABLO -->.*?<!-- /TABLO -->", f"<!-- TABLO -->\n{table}\n<!-- /TABLO -->", s, flags=re.S)
d.write_text(s, encoding="utf-8")
print(f"{done}/18 bölüm tamam, toplam {total} kelime")
