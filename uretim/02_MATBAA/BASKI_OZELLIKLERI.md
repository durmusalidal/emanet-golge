# İkinci Çekmece: Baskı Özellikleri (çalışma varsayımları)

**Durum:** Bu belge matbaa teklifinden önce hazırlanmış bir teknik özettir. Kâğıt, cilt ve renk profili henüz seçilmedi; aşağıdaki sırt ölçüsü bir **varsayımdır**. Dosyalar PDF/X, CMYK ya da belirli bir matbaa profiline göre doğrulanmadı.

## 1. Kitap bloğu
| Özellik | Değer | Kaynak / not |
|---|---|---|
| Net (kesilmiş) boyut | 135 × 210 mm | Kesinleşmiş karar |
| İç blok dosyası | `IKINCI_CEKMECE_BASKI_IC_BLOK.pdf` | Önsözlü sürüm |
| Sayfa sayısı | **212** (önsözlü) · 210 (önsözsüz) | Gerçek derleme; boş sayfalar dâhil |
| Sayfa düzeni | 1 yarım başlık, 2 boş, 3 iç kapak, 4 künye, 5 ithaf, 6 boş, 7 önsöz, 8 boş, 9–211 roman, 212 boş | Bölümler hep sağ (tek) sayfada açılır |
| Yazı tipi | EB Garamond 12 (Regular, Italic), gömülü ve alt kümeli; kalın ve kalın italik kesimler gömülü değil, çünkü metinde kullanılmıyor | `pdffonts` |
| Gövde | 11,2 pt, satır aralığı 1,42 (≈ 15,9 pt), iki yana yaslı, girinti 1,3 em, Türkçe hece bölme | `araclar/uretim_pdf.py` |
| Kenar boşlukları | üst 19, alt 21, iç 17, dış 17 mm (sayfa başına simetrik) | Bkz. §4, cilt payı notu |
| Renk | Siyah-beyaz içerik; mürekkep rengi koyu kahve-siyah (#2b2620, RGB) | Matbaada tek renk siyaha (K) çevrilmeli |
| Zemin | Saf beyaz (bütün iç sayfalarda kenar pikselleri 255,255,255 olarak ölçüldü) | Kâğıt beyaz olmalı |
| Taşma | İç blokta görsel yok; taşma payı gerekmez | — |

**Forma notu:** 212 sayfa, 16 sayfalık formalarla 13,25 forma eder. Matbaa 16'nın katını isterse sona 4 boş sayfa eklenerek 216'ya ya da 224'e tamamlanabilir. Bu karar matbaanın forma düzenine bağlıdır.

## 2. Sırt kalınlığı: örnek hesaplar
Formül: `sırt ≈ (sayfa sayısı ÷ 2) × yaprak kalınlığı + kapak payı`. 212 sayfa = 106 yaprak. Kapak payı, iki kat 300–350 g kapak kartonu için yaklaşık 0,6 mm olarak varsayıldı.

| Kâğıt (beyaz) | Varsayılan yaprak kalınlığı | Blok | Kapak payıyla sırt |
|---|---:|---:|---:|
| 1. hamur 60 g/m² | 0,075 mm | 7,95 mm | ≈ 8,5 mm |
| **1. hamur 70 g/m²** | **0,090 mm** | **9,54 mm** | **≈ 10,1 mm** |
| 1. hamur 80 g/m² | 0,100 mm | 10,60 mm | ≈ 11,2 mm |
| 1. hamur 90 g/m² | 0,110 mm | 11,66 mm | ≈ 12,3 mm |
| Hacimli beyaz kitap kâğıdı 70 g/m² (hacim ≈ 1,6) | 0,112 mm | 11,87 mm | ≈ 12,5 mm |

- Yaprak kalınlıkları kâğıt türleri için **tipik değerlerdir**, bir üreticinin teknik föyünden alınmadı. Aynı gramajda kalınlık üreticiye göre ±%10 değişebilir.
- Krem kitap kâğıtları (ivory/creamy) dışarıda bırakıldı, çünkü onaylı karar **saf beyaz sayfadır**.
- **Teslim edilen kapak dosyaları 10,0 mm sırtla kuruldu** (70 g varsayımı). Kâğıt seçildikten sonra sırt yeniden hesaplanmalı ve kapak tek komutla yeniden üretilmelidir: `bash araclar/uretim_derle.sh <sırt_mm>`. Betik sırtı, tam kapak genişliğini ve kapaklı PDF'i birlikte günceller.
- Kesin sırt ölçüsü için matbaadan seçilen kâğıtla **boş maket (dummy)** ya da teknik föy istenmelidir.

## 3. Kapak
| Özellik | Değer |
|---|---|
| Tam kapak | 286,0 × 216,0 mm = 3 + 135 + **10,0 (sırt)** + 135 + 3 mm; yükseklik 3 + 210 + 3 mm |
| Taşma | Her dış kenarda 3 mm (başlangıç varsayımı; matbaaya göre 3–5 mm olabilir) |
| PDF kutuları | `TAM_KAPAK_FINAL.pdf`: MediaBox = BleedBox 286 × 216 mm, TrimBox 3 mm içeride |
| Dosyalar | `TAM_KAPAK_FINAL.pdf` (yazılar vektör), `TAM_KAPAK_FINAL.png`, `ON_KAPAK_FINAL.png`, `ARKA_KAPAK_FINAL.png`, `KITAP_SIRTI_FINAL.png` (300 ppi tuval) |
| Renk | RGB (sRGB varsayımı). CMYK dönüşümü yapılmadı. |
| ISBN / barkod | Yok. Arka kapakta sağ alt bölge (yaklaşık 50 × 30 mm) boş tutuldu; barkod yeri matbaa ve yayınevi şablonuna göre ayrıca belirlenmeli. |
| Cilt önerisi | Amerikan cilt (tutkallı), mat selefon. Karar verilmedi. |

## 4. Gerçek çözünürlük
| Görsel katman | Kaynak piksel | Baskıdaki boyut | Etkin çözünürlük |
|---|---|---|---|
| Ön kapak görseli | 1024 × 1536 | ≈ 144 × 218,5 mm | **≈ 178–180 ppi** |
| Arka kapak ve sırt dokusu | Onaylı tam kapağın 1024 piksel yüksekliğinden | 216 mm | **≈ 120 ppi** |
| Arka kapak ve sırttaki yazılar | Vektör (PDF) | — | Çözünürlükten bağımsız |

Kapak PNG'leri 300 ppi tuvalde üretildi, ama görsel katmanlar **büyütüldü**. Büyütme yeni ayrıntı eklemez. Baskı kalitesi için onaylı tasarımın daha yüksek çözünürlüklü bir kaynağı ya da bir tasarımcının yeniden üretimi gerekir (`MATBAA_BRIEF.md`).

## 5. Ayraç
| Özellik | Değer |
|---|---|
| Net boyut | 50 × 180 mm, çift taraflı |
| Taşma | Her kenarda 3 mm → 56 × 186 mm |
| Dosyalar | `04_TANITIM/ayrac/AYRAC_FINAL.pdf` (2 sayfa: ön, arka; TrimBox tanımlı), `AYRAC_ON_YUZ_FINAL.png`, `AYRAC_ARKA_YUZ_FINAL.png` |
| Etkin çözünürlük | Görsel katman ≈ 195 ppi kaynaktan büyütüldü; arka yüz yazıları vektör |
| Öneri | 350 g bristol karton, iki yüz mat selefon. Köşe yuvarlatma ve kesim matbaa şablonuyla. |
