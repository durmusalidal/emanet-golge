# V3 Yazım Durumu

**Genel durum:** V3_COMPLETED (editoryal teslim; yayın onayı değildir) · 2026-11-24
**Çalışma dalı:** `claude/emanet-golge-v3` (taban: V2 son commit `822d115`, Git ile doğrulandı)
**Korunan dallar:** V2 `claude/emanet-golge-v2` (822d115) · V1 koruma `claude/emanet-golge-v1-final` (b608deb) · V1 çalışma `claude/blissful-meitner-33vige` (b608deb). Hiçbirine yazılmaz.
**Talimat:** `V3_MASTER_PROMPT.md` (kullanıcının yüklediği güncel master prompt; paketteki `00_BASLA/V3_MASTER_PROMPT_GUNCEL.md` ile birebir aynı).
**Kilit:** `V3_KILIT.md`

## Her oturumun başında
1. `V3_KILIT.md` → bu dosya → `V3_GOREV_LISTESI.md`.
2. "Sıradaki görev"den devam et. Tamamlanan bölümleri yeniden yazma.
3. Ölçüm: `python3 araclar/sayim.py <dosya>`; commit: `araclar/v3_commit.sh "mesaj"`.

## Sıradaki görev
Yok. V3 tamamlandı. Rapor: `teslim/V3_FINAL_RAPORU.md`; son kapı: `editor/v3/NIHAI_DOGRULAMA.md`. Otomatik devam görevi silindi. Sonraki adımlar insan denetimleridir (rapor §9) ve kullanıcının kararına bağlıdır.

## Fazlar
| Faz | İçerik | Durum |
|---|---|---|
| 0 | Güvenli başlangıç, referans paketi, görev sistemi | tamamlandı |
| A | Ölçüm, tam okuma, önceliklendirilmiş bulgular | tamamlandı |
| B | Bölüm 1/17 örnek geçişi, hukuk/teknik araştırma, nedensellik | tamamlandı |
| C | Hedefli sahne/diyalog revizyonu ve kitap geneli doğallık geçişi | tamamlandı |
| D | Ön bilgisiz okur simülasyonu ve son bağımsız denetim, hedefli düzeltme | tamamlandı |
| E | Teslim dosyaları (MD/DOCX/PDF/EPUB; vintage iç tasarım) ve testler | tamamlandı |
| F | Yayın ve tanıtım belgeleri | tamamlandı |
| G | V3 final raporu | tamamlandı |

## Tam okuma kaydı (Faz A)
| Bölüm | Okundu | Not |
|---|---|---|
| 1 | evet (tam metin, Read) | BASLANGIC_DENETIMI §1 |
| 2 | evet (tam metin, Read) | BASLANGIC_DENETIMI §2 |
| 3 | evet (tam metin, Read) | BASLANGIC_DENETIMI §3 |
| 4 | evet (tam metin, Read) | BASLANGIC_DENETIMI §4 |
| 5 | evet (tam metin, Read) | BASLANGIC_DENETIMI §5 |
| 6 | evet (tam metin, Read) | BASLANGIC_DENETIMI §6 |
| 7 | evet (tam metin, Read) | BASLANGIC_DENETIMI §7 |
| 8 | evet (tam metin, Read) | BASLANGIC_DENETIMI §8 |
| 9 | evet (tam metin, Read) | BASLANGIC_DENETIMI §9 |
| 10 | evet (tam metin, Read) | BASLANGIC_DENETIMI §10 |
| 11 | evet (tam metin, Read) | BASLANGIC_DENETIMI §11 |
| 12 | evet (tam metin, Read) | BASLANGIC_DENETIMI §12 |
| 13 | evet (tam metin, Read) | BASLANGIC_DENETIMI §13 |
| 14 | evet (tam metin, Read) | BASLANGIC_DENETIMI §14 |
| 15 | evet (tam metin, Read) | BASLANGIC_DENETIMI §15 |
| 16 | evet (tam metin, Read) | BASLANGIC_DENETIMI §16 |
| 17 | evet (tam metin, Read) | BASLANGIC_DENETIMI §17 |
| 18 | evet (tam metin, Read) | BASLANGIC_DENETIMI §18 |
| 19 | evet (tam metin, Read) | BASLANGIC_DENETIMI §19 |
| 20 | evet (tam metin, Read) | BASLANGIC_DENETIMI §20 |

## Ölçümler
- V2 (yeniden ölçüm, `araclar/sayim.py`): Yöntem A 36.093 · Yöntem B 36.032 · sonra 224 · bir şey 140 · belki 61 · bir süre 32 · bilmiyorum 54 · bir an 29 · baktı 122 · çay 50. Bölüm dosyaları toplamı birleşik dosyayla aynı.

## Otonom devam
- `trig_01Qzbqk29Ahdh3XxAMYPwu5A` ("İkinci Çekmece V3 devam (3 saatte bir)", cron `17 */3 * * *`, bu oturuma bağlı). V3 kapanınca silinecek. Oturum o sırada çalışıyorsa mesaj sıraya girer.
- `/goal` bu ortamda yok.
- Ortam kurulum betiğine EB Garamond kurulumu eklendi (2026-11-24). Yeni bir container'da henüz denenmedi; bu oturumda aynı komut çalıştırılıp doğrulandı.
