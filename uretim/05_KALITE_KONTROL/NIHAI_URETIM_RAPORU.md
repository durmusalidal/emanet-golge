# İkinci Çekmece: Nihai Üretim Raporu

Durmuş Ali Dal · 25.11.2026 · Dal: `claude/ikinci-cekmece-kitap-uretim` (taban: V4 FINAL, d5e38b5)

**Durum: BOOK_PRODUCTION_COMPLETED.** Kitabın dijital ve matbaa dosyaları üretildi ve doğrulandı. Bu durum hukuken ya da ticari olarak kesin yayıma hazır olmak anlamına gelmez: insan editörlüğü, uzman doğrulaması, telif değerlendirmesi, ISBN ve matbaa işleri bekliyor (`YAYIN_ONCESI_KALAN_ISLER.md`).

## 1. Ne yapıldı
| İş | Sonuç |
|---|---|
| Roman metni | Değiştirilmedi (SHA-256 ve `git diff` ile doğrulandı) |
| Yazar Hakkında | Bütün kitap çıktılarından, navigasyondan, kapaktan, sunum belgelerinden ve tanıtım afişinden kaldırıldı. Eski dosyalar yalnızca arşivde. |
| Sayfa mimarisi | Yarım başlık → iç kapak (onaylı çift çerçeve) → künye → ithaf → önsöz (taslak) → 20 bölüm |
| Önsöz | 167 kelimelik taslak, ayrı dosyada "onay bekliyor" işaretli. Editoryal öneri: önsözsüz yayım. Önsözsüz PDF hazırlandı. |
| İç tasarım | Onaylı Vintage White korundu: saf beyaz zemin, EB Garamond, Roma rakamlı bölüm numaraları, italik başlıklar, süs ayraçlar, iki yana yaslı metin, Türkçe heceleme, sol/sağ üst bilgi, bölüm açılışlarında üst bilgi yok |
| Dizgi | Dul satırlar 8 → 3 (otomatik kelime/harf aralığı düzeltmesi, 16 paragraf). Kalan 3 dul satır raporlandı. |
| Kapak | Onaylı ön kapak korundu. Arka kapak eski metinden temizlenip onaylı metinle yeniden dizildi. Sırt gerçek 10 mm'ye göre yeniden kuruldu. Tam kapak PDF'i TrimBox/BleedBox tanımlı. |
| E-kitap | EPUB 3, epubcheck temiz, okur ayarlarına açık CSS |
| DOCX | Kitap tasarımına yakın (önsözlü) ve müsvedde (A4, önsözsüz) |
| Ayraç | 50 × 180 mm + 3 mm taşma, iki ayrı yüz. Arka yüzde slogan tırnaksız, vektör yazı. |
| Maketler | Gerçek kapak ve iç sayfalardan üç yeni maket; eski 3D maketler kullanılmadı |
| Tanıtım | Alıntılar ve karakter bilgileri doğrulandı; afişteki biyografik ifade kaldırıldı |
| Künye ve AI beyanı | Uydurma ISBN, yayınevi ya da © ibaresi yok. Platform beyan gereklilikleri ayrı raporda. |

## 2. Ölçümler
| | Değer |
|---|---|
| Roman | 20 bölüm, 35.809 sözcük (Yöntem A) |
| Baskı iç bloğu | 212 sayfa (önsözlü), 135 × 210 mm |
| Önsözsüz PDF | 210 sayfa |
| Tam kitap PDF | 216 sayfa (2 kapak + 2 kapak içi + 212) |
| Tam kapak | 286 × 216 mm, sırt 10,0 mm (70 g/m² 1. hamur varsayımı) |
| Doğrulayıcı | 78/78 kontrol geçti |

## 3. Zorunlu kalite kontrolü (talimat §12)
| # | Koşul | Sonuç | Kanıt |
|---|---|---|---|
| 1 | 20 bölüm eksiksiz | ✓ | Bütün biçimlerde 20 başlık ve 20 açılış |
| 2 | FINAL metni yaratıcı olarak değişmedi | ✓ | SHA-256, `git diff` |
| 3 | PDF, DOCX, EPUB, MD içerikleri eşleşiyor | ✓ | Harf akışı ve sözcük dizisi karşılaştırması |
| 4 | Yazar Hakkında kaldırıldı | ✓ | Bütün çıktılarda metin taraması |
| 5 | Ön ve arka kapak doğru | ✓ | Gözle ve otomatik |
| 6 | Arka kapak metni eksiksiz ve hatasız | ✓ | PDF metin katmanı birebir |
| 7 | Türkçe karakterler doğru | ✓ | Glif testi (4 biçim), metin katmanı |
| 8 | Yazı tipleri gömülü | ✓ | `pdffonts` (iç blok, tam kitap, kapak, ayraç) |
| 9 | Sayfa numaraları doğru | ✓ | Her sayfada folyo = fiziksel sayfa |
| 10 | Bölüm başlıkları tutarlı | ✓ | Otomatik ve gözle |
| 11 | Beyaz zemin | ✓ | Kenar piksel ölçümü (214 iç sayfa) |
| 12 | Kırpılmış ya da taşmış metin yok | ✓ | Karakter koordinat denetimi |
| 13 | EPUB bağlantıları çalışıyor | ✓ | 25/25 nav bağlantısı, epubcheck |
| 14 | PDF sayfa boyutları doğru | ✓ | Bütün sayfalar 135 × 210 mm; kapak 286 × 216 mm |
| 15 | ISBN ve yayınevi uydurulmadı | ✓ | Metin taraması: ISBN, yayınevi, baskı, matbaa, sertifika, © yok |

**Görsel denetim:** 216 sayfanın tamamı temas sayfası ölçeğinde gözle incelendi. Büyük boyutta okunan sayfalar `PDF_MIZANPAJ_KONTROLU.md` §4'te tek tek sayıldı. Temas sayfası ölçeğinde incelenen sayfa, harf düzeyinde incelenmiş gibi raporlanmadı.

## 4. Bilinen sınırlamalar
- 3 dul satır (s.119, 159, 181).
- Kapak görsellerinin etkin çözünürlüğü baskı için düşük (≈120–180 ppi). Büyütme yeni ayrıntı eklemez.
- RGB dosyalar; CMYK, PDF/X ve prova yok.
- Sırt ölçüsü varsayım.
- EPUB gerçek cihazlarda denenmedi.
- Kitapta kalın yazı kullanılmıyor. Kalın ve kalın italik kesimler yalnızca glif testinde doğrulandı.

## 5. Araçlar
- İç blok: `araclar/uretim_pdf.py` (HTML/CSS → Chromium/Playwright PDF; pypdf ve reportlab ile üst bilgi ve folyo katmanı; Türkçe hece bölme).
- Dizgi düzeltmesi: `araclar/uretim_mizanpaj.py` (pdfplumber ile dul satır tespiti).
- Kapak: `araclar/uretim_kapak.py` (Pillow ve numpy ile temizleme ve kompozisyon; reportlab ile vektör yazı; pypdf ile TrimBox/BleedBox).
- Tam kitap: `araclar/uretim_tam_kitap.py`. EPUB: `araclar/uretim_epub.sh` (pandoc 3.1.3). DOCX: `araclar/uretim_docx.js` (docx). MD: `araclar/uretim_md.py`.
- Ayraç: `araclar/uretim_ayrac.py`. Maketler: `araclar/uretim_maket.py`.
- Doğrulama: `araclar/uretim_dogrula.py`, epubcheck 5.4.0 (PyPI), poppler (`pdffonts`, `pdfinfo`, `pdftotext`, `pdftoppm`), LibreOffice (DOCX görsel kontrol), ImageMagick (temas sayfaları).
- Tek komut: `bash araclar/uretim_derle.sh [sırt_mm]`.
- Yazı tipleri: EB Garamond 12 (sistem paketi); kalın ve kalın italik için EB Garamond 700 (SIL OFL, fontsource paketi, `araclar/font/`). Ücretli araç, API ya da görsel üretici kullanılmadı. Roman ve görseller hiçbir dış servise yüklenmedi.
- Araştırma: yapay zekâ beyanı ve telif konusunda üç genel web araması; sorgulara roman bilgisi yazılmadı.

## 6. Korunanlar
V1, V2, V3 ve V4 dalları değiştirilmedi. `teslim/` altındaki V3 ve V4 teslim dosyaları yerinde duruyor. Bu aşamanın bütün çıktıları `uretim/` altında.
