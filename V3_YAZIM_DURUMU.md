# V3 Yazım Durumu

**Genel durum:** IN PROGRESS (V2 COMPLETED; V3 başladı 2026-11-24)
**Çalışma dalı:** `claude/emanet-golge-v3` (taban: V2 son commit `822d115`, Git ile doğrulandı)
**Korunan dallar:** V2 `claude/emanet-golge-v2` (822d115) · V1 koruma `claude/emanet-golge-v1-final` (b608deb) · V1 çalışma `claude/blissful-meitner-33vige` (b608deb). Hiçbirine yazılmaz.
**Talimat:** `V3_MASTER_PROMPT.md` (kullanıcının yüklediği güncel master prompt; paketteki `00_BASLA/V3_MASTER_PROMPT_GUNCEL.md` ile birebir aynı).
**Kilit:** `V3_KILIT.md`

## Her oturumun başında
1. `V3_KILIT.md` → bu dosya → `V3_GOREV_LISTESI.md`.
2. "Sıradaki görev"den devam et. Tamamlanan bölümleri yeniden yazma.
3. Ölçüm: `python3 araclar/sayim.py <dosya>`; commit: `araclar/v3_commit.sh "mesaj"`.

## Sıradaki görev
Faz A: V2 ölçümünün doğrulanması, 20 bölümün sıralı tam okuması ve `editor/v3/BASLANGIC_DENETIMI.md`.

## Fazlar
| Faz | İçerik | Durum |
|---|---|---|
| 0 | Güvenli başlangıç, referans paketi, görev sistemi | tamamlandı |
| A | Ölçüm, tam okuma, önceliklendirilmiş bulgular | bekliyor |
| B | Bölüm 1/17 örnek geçişi, hukuk/teknik araştırma, nedensellik | bekliyor |
| C | Hedefli sahne/diyalog revizyonu ve kitap geneli doğallık geçişi | bekliyor |
| D | Ön bilgisiz okur simülasyonu ve son bağımsız denetim, hedefli düzeltme | bekliyor |
| E | Teslim dosyaları (MD/DOCX/PDF/EPUB; vintage iç tasarım) ve testler | bekliyor |
| F | Yayın ve tanıtım belgeleri | bekliyor |
| G | V3 final raporu | bekliyor |

## Tam okuma kaydı (Faz A)
| Bölüm | Okundu | Not |
|---|---|---|

## Ölçümler
(Faz A'da doldurulur)

## Otonom devam
- `trig_01Qzbqk29Ahdh3XxAMYPwu5A` ("İkinci Çekmece V3 devam (3 saatte bir)", cron `17 */3 * * *`, bu oturuma bağlı). V3 kapanınca silinecek. Oturum o sırada çalışıyorsa mesaj sıraya girer.
- `/goal` bu ortamda yok.
- Ortam kurulum betiğine EB Garamond kurulumu eklendi (2026-11-24). Yeni bir container'da henüz denenmedi; bu oturumda aynı komut çalıştırılıp doğrulandı.
