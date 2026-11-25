# Kitap Üretimi: Durum

**Genel durum:** BOOK_PRODUCTION_COMPLETED (25.11.2026). Bu durum yayına hazır olmak anlamına gelmez; kalan insan işleri: `uretim/05_KALITE_KONTROL/YAYIN_ONCESI_KALAN_ISLER.md`.
**Dal:** `claude/ikinci-cekmece-kitap-uretim` (taban: V4 FINAL, `claude/ikinci-cekmece-v4-final` @ d5e38b5)
**Talimat:** `KITAP_URETIM_PROMPT.md`
**Kanonik roman metni:** `teslim/IKINCI_CEKMECE_FINAL.md` (değiştirilmez; SHA-256 kontrolü üretim doğrulayıcısında)
**Korunan dallar:** V1, V2, V3, V4 dalları; bu dala yalnızca üretim dosyaları yazılır.
**Çıktılar:** `uretim/` (teslim klasörleri 01–05). Kayıtlar: `editor/uretim/`.

## Sıradaki görev
Üretim tamamlandı. Yeni iş için kullanıcı talimatı beklenir (önsöz onayı, kâğıt/sırt kararı vb.). Yeniden üretim: `bash araclar/uretim_derle.sh [sırt_mm]`.

## Son ölçüm
İç blok 212 s. (önsözsüz 210), tam kitap 216 s., tam kapak 286 × 216 mm (sırt 10,0 mm varsayım). `araclar/uretim_dogrula.py`: 78/78 GEÇTİ. epubcheck: hatasız. Kalan: 3 dul satır (s.119, 159, 181).
