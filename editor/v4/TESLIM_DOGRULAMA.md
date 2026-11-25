# V4 Teslim Doğrulama

Tarih: 25.11.2026 · Dal: `claude/ikinci-cekmece-v4-final` · Derleme: `bash araclar/v4_teslim.sh` · Doğrulayıcı: `python3 araclar/v4_dogrula.py` → **GEÇTİ**

## 1. Otomatik testler (v4_dogrula çıktısı, özet)

| Test | Sonuç |
|---|---|
| MD: 20 bölüm sırayla; açılış ve kapanış cümlesi V3 ile aynı | ✓ |
| Kelime (Yöntem A) | 35.809 (V3: 35.750) |
| PDF boyutu 13,5 × 21 cm (382,677 × 595,276 pt), 210 sayfa | ✓ |
| PDF yazı tipleri: yalnızca EB Garamond 12 Regular ve Italic, hepsi gömülü ve alt kümeli (`pdffonts`) | ✓ |
| PDF: Türkçe harfler (ç ğ ı İ ö ş ü Ç Ğ Ö Ş Ü â î û) metin katmanında | ✓ |
| PDF: açılış, kapanış, 20 bölüm açılışı, ithaf, künye, yazar hakkında | ✓ |
| PDF: MD'deki bütün sözcükler PDF metninde (eksik: yok) | ✓ |
| DOCX kitap ve müsvedde: 20 bölüm başlığı; sözcük dizisi MD ile birebir (fazlalık yalnızca ön sayfalar ve biyografi) | ✓ |
| DOCX: bütün XML parçaları iyi biçimli | ✓ |
| EPUB: mimetype, container, OPF, nav iyi biçimli; manifestteki 31 öğe arşivde; 26 XHTML iyi biçimli | ✓ |
| EPUB: onaylı ön kapak, gömülü EB Garamond, MD sözcüklerinin tamamı | ✓ |
| **epubcheck** (`python3 -m epubcheck`, PyPI paketi, içinde W3C EPUBCheck) | **Hata ve uyarı yok** (çıkış kodu 0) |

## 2. V3 EPUB'unda bulunan kusur (V3 dosyası değiştirilmedi)

`teslim/IKINCI_CEKMECE_V3.epub` epubcheck'ten geçmiyor:
`RSC-005 … content.opf:43:111 … value of attribute "id" is invalid`. Pandoc kapak dosyasının adından (`02_ON_KAPAK.png`) rakamla başlayan bir kimlik üretmiş. V4'te kapak derlemeden önce `kapak_on.png` adıyla kopyalanıyor; FINAL EPUB temiz. V3 teslimi korunduğu için düzeltilmedi; kullanılacaksa FINAL EPUB kullanılmalı.

## 3. Sayfa düzeni

- Bölüm açılışları (hepsi sağ, tek sayfa): 5, 17, 27, 37, 47, 59, 69, 79, 89, 99, 109, 121, 133, 143, 153, 161, 169, 181, 189, 197.
- Bilinçli boş sayfalar: 2, 16, 58, 120, 152, 180, 208, 210.
- Kısa sayfa taraması (5 ya da daha az satırlı metin sayfası, s. 5–209): yok.
- Üst bilgi: çift sayfada yazar adı, tek sayfada kitap adı; bölüm açılışlarında üst bilgi yok. Sayfa numarası alt ortada.

## 4. Görsel inceleme

- **Otomatik:** 210 sayfanın hepsi `pdftoppm` ile render edildi ve metin katmanı yukarıdaki testlerle denetlendi.
- **Gözle:** 210 sayfanın hepsi yedi temas sayfasında (30'ar sayfa) gözden geçirildi. Kontrol edilenler: bölüm başlığı yerleşimi, boş sayfaların yeri, üst bilgi/sayfa numarası, sahne ayracı süsü, taşma, dul/yetim satır izlenimi. Sorun görülmedi.
- Bu ölçekte harf düzeyi kusurlar (tek bir yanlış glif, tirelemede hatalı bölünme) gözle seçilemez. Bunlar için metin katmanı testlerine ve önceki oturumda tam boyutta incelenen örnek sayfalara (s. 1–8, 50, 117) dayanıldı. Tam boyutta tek tek gözle okunan sayfa sayısı bu nedenle 210 değil, onun altındadır; basım öncesi dizgici okuması önerilir.
- Glif testi: Regular, Italic ve Bold Türkçe harfleri doğru. Kitapta kalın-italik kullanılmıyor; EB Garamond'un ayrı bir Bold Italic kesimi gömülü değil, kullanılırsa sentetik olur.

## 5. Yapılmayan / yapılamayan

- PDF/X, CMYK, 300 DPI ve baskı profili denetimi yapılmadı; iç PDF ekran ve okuma kopyasıdır, matbaa PDF'i değildir.
- Kapak ve ayraç görselleri baskıya hazır değildir; ön izleme ve brief olarak etiketlendi (`pazarlama/KAPAK_VE_AYRAC_BRIEF_FINAL.md`).
- EPUB yalnızca epubcheck ve XML testleriyle denetlendi; gerçek okuyucu cihazlarda (Kindle, Kobo, Apple Books) denenmedi.
