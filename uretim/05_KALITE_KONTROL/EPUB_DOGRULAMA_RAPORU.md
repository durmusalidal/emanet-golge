# EPUB Doğrulama Raporu

Dosya: `01_TAM_KITAP/IKINCI_CEKMECE.epub` · Tarih: 25.11.2026

## 1. epubcheck
- Araç: `epubcheck` Python paketi 5.4.0 (W3C EPUBCheck'i çalıştırır), komut `python3 -m epubcheck`.
- Sonuç: **hata ve uyarı yok** (çıkış kodu 0).
- Not: Derleme sırasında pandoc 3.1.3, kendi Türkçe çeviri dosyasındaki bir sorun yüzünden ("Abstract" terimi) uyarı veriyor. Bu uyarı EPUB içeriğini etkilemiyor; epubcheck temiz.

## 2. Yapı
| Özellik | Değer |
|---|---|
| Sürüm | EPUB 3, yeniden akışkan (reflowable) |
| Dil | `dc:language` = tr; bütün XHTML dosyalarında `lang="tr"` |
| Metaveri | Başlık *İkinci Çekmece* (alt başlık: Roman), yazar Durmuş Ali Dal, konu Roman, haklar "Yayın bilgileri ve telif künyesi baskı öncesinde kesinleştirilecektir." |
| Kapak | Onaylı ön kapak (`cover-image`), görsel değiştirilmedi |
| Sıra | Kapak → başlık sayfası → künye → ithaf → önsöz → 20 bölüm |
| Ön kısım | Künye (`copyright-page`), ithaf (`dedication`), önsöz (`preface`) → `epub:type="frontmatter"` |
| İçindekiler | Önsöz + 20 bölüm (21 öğe). Künye ve ithaf listede yok. **Yazar Hakkında yok.** |
| Bağlantılar | nav.xhtml'deki 25 bağlantının hepsi var olan dosya ve kimliğe gidiyor ✓ |
| Metin | Romanın bütün sözcükleri sırasıyla; 20 bölüm başlığı ("BÖLÜM I … Mühür Sökümü") ✓ |

## 3. Okur ayarları
- CSS metin rengi ve arka plan **vermiyor**. Gece, sepya ve diğer temalar okuyucu cihazın kendi renklerini kullanır.
- Ölçüler `em` ile; sabit `px`/`pt` yok. Okur yazı boyutunu serbestçe değiştirebilir.
- EB Garamond gömülü ama yalnızca varsayılandır (`font-family: "EB Garamond", Georgia, serif`). Apple Books ve diğer okuyucularda okur başka yazı tipi seçebilir.
- Paragraflar iki yana yaslı, Türkçe otomatik heceleme (`hyphens: auto`, `lang="tr"`); dul/yetim tercihi 2.
- Bölüm başlıkları italik, "BÖLÜM I" aralıklı küçük satır; sahne geçişleri ❦ süsüyle.
- İthaf ve künye sayfalarında görünen bir "İthaf"/"Künye" başlığı yok (başlık yalnızca navigasyon için, gizli).

## 4. Denenmeyenler
- Gerçek cihazlarda (Apple Books/iPad, iPhone, Kindle, Kobo, Android okuyucular) **denenmedi**; bu ortamda o cihazlar yok. Yapı ve CSS standarda uygun, ama yayımdan önce en az Apple Books ve bir Android okuyucuda görsel kontrol önerilir.
- Kindle için KDP EPUB'u kendisi dönüştürür; KDP Previewer ile kontrol önerilir.
- Erişilebilirlik metaverisi (`schema:accessibilityFeature` vb.) eklenmedi. Yayınevi ya da dağıtımcı isterse eklenmelidir.
