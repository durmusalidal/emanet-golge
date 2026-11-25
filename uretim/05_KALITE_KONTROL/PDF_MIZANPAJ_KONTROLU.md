# PDF Mizanpaj Kontrolü

Tarih: 25.11.2026 · Dosyalar: `02_MATBAA/IKINCI_CEKMECE_BASKI_IC_BLOK.pdf` (212 s.), `01_TAM_KITAP/IKINCI_CEKMECE_ONSOZSUZ.pdf` (210 s.), `01_TAM_KITAP/IKINCI_CEKMECE_TAM_KITAP.pdf` (216 s.)

## 1. Sayfa mimarisi (iç blok)
| Sayfa | İçerik |
|---|---|
| 1 | Yarım başlık: yalnızca *İkinci Çekmece* (italik, küçük süs) |
| 2 | Boş |
| 3 | İç kapak: Durmuş Ali Dal / *İkinci Çekmece* / ROMAN, onaylı çift çerçeve ve köşe süsleri |
| 4 | Künye (küçük punto, sayfa altında) |
| 5 | İthaf (ortalı, italik) |
| 6 | Boş |
| 7 | Önsöz (taslak) |
| 8 | Boş |
| 9–211 | 20 bölüm; açılışlar: 9, 21, 31, 41, 51, 63, 73, 83, 93, 103, 113, 125, 137, 147, 157, 165, 173, 185, 193, 201 |
| 212 | Boş (son yaprağın arkası) |

Kitap romanın son cümlesiyle bitiyor. SON/BİTTİ ibaresi, biyografi, reklam ve kitap önerisi yok.

Tam kitap PDF'inde sıra şöyle: renkli ön kapak, ön kapak içi (boş), 212 iç sayfa, arka kapak içi (boş), renkli arka kapak. Kapak içleri, PDF okuyucunun "kapaklı iki sayfa" görünümünde sol ve sağ sayfaların doğru eşleşmesi için eklendi (`/PageLayout /TwoPageRight`).

## 2. Otomatik denetimler (`uretim_dogrula.py`)
| Kontrol | İç blok | Önsözsüz |
|---|---|---|
| Bütün sayfalar 135 × 210 mm | ✓ | ✓ |
| Yazı tipleri gömülü, yalnızca EB Garamond (Regular, Italic) | ✓ | ✓ |
| Sayfa numaraları fiziksel sayfa sırasıyla birebir (ilk bölümden sona) | ✓ | ✓ |
| Üst bilgi: çift sayfada yazar adı, tek sayfada kitap adı; bölüm açılışlarında üst bilgi yok | ✓ | ✓ |
| Bölümler sağ (tek) sayfada | ✓ (20/20) | ✓ |
| Sayfa sınırına ya da kenar boşluğu dışına taşan karakter | yok ✓ | yok ✓ |
| Beyaz zemin: iç sayfaların kenar pikselleri saf beyaz (216 sayfalık tam kitapta kapaklar hariç ölçüldü) | ✓ | ✓ |
| Boş sayfalar | 2, 6, 8, 20, 62, 124, 156, 184, 212 | 2, 6, 18, 60, 122, 154, 182, 210 |

Ara boş sayfalar (20, 62, 124, 156, 184), bir sonraki bölümün sağ sayfada açılması için gerekli olanlardır. Gereksiz boş sayfa yok.

## 3. Dizgi kusurları
**Dul satır** (önceki sayfadan taşan paragrafın tek son satırının sayfa başında kalması):
- İlk derlemede 8 dul satır vardı. Chromium `widows:2` kuralını 3 satırlık paragraflarda (2+1) uygulayamıyor.
- Dizgide kullanılan klasik yöntem otomatikleştirildi (`araclar/uretim_mizanpaj.py`): önceki sayfalardaki uygun paragraflarda kelime aralığı en çok −0,04/+0,05 em, harf aralığı −0,008/+0,006 em değiştirilerek içerik bir satır kaydırıldı. 16 paragrafa uygulandı (2 sıkıştırma, 14 açma); metin değişmedi.
- **Kalan 3 dul satır** (iç blok sayfa numarası; önsözsüzde 2 eksik):
  - s.119: "yapmadım. Bir gün anlarlarsa siz kurtulursunuz, ben yanarım."
  - s.159: "bir zaman da gitmedim." (Nermin'in mektubu, italik)
  - s.181: "öğle güneşinin ışığı."
  - Bu üç noktada önceki sayfalarda satır kazandıracak uygun paragraf yok; otomatik döngü 10 turda çözemedi. **İnsan dizgici** ilgili sayfa çiftini bir satır uzun ya da kısa koşturarak düzeltebilir.

**Yetim satır:** Doğrulayıcı s.188'i aday gösterdi. Gözle incelendi: son satır tek satırlık tam bir paragraf ("Kapıda, giderken, Leyla benimle merdivenin başına kadar geldi."). Kusur değil.

**Aşırı kelime boşluğu:** Satır içindeki en geniş boşluk 0,75 em'i geçen tek satır var: s.188, 0,86 em ("…hatırlamıyordu. Bir kere"). Gözle bakıldı; hafif gevşek, kabul edilebilir.

**Heceleme:** Türkçe hece kuralına göre yumuşak tire (U+00AD); bir sözcüğün iki yanında en az iki harf kalıyor. 300 dpi'lık örnek kesitte bölünmeler doğru.

**Sahne ayracı:** Bazı ayraçlar sayfa başına ya da sonuna denk geliyor. Süslü ayraç tam da bu durumda sahne geçişini görünür kılmak için kullanıldığından kusur sayılmadı.

## 4. Görsel denetim
- **216 sayfanın tamamı** (kapaklı tam kitap; iç bloğun 212 sayfasını içerir) 28 dpi'da görüntüye çevrildi ve 36'şar sayfalık 6 temas sayfasında gözle incelendi (`temas_sayfalari/`). Bu ölçekte kontrol edilenler: sayfa sırası, ön sayfalar, bölüm açılışlarının yerleşimi, boş sayfalar, üst bilgi ve folyo varlığı, taşma, kapak sayfaları.
- **Tam boyutta ya da büyütülerek okunan sayfalar** (55–110 dpi ve 300 dpi kesit): 1, 7, 45–46, 119–120, 143–144, 158–159, 180–181, 188–189, 205–212 (iç blok), s.19 (300 dpi kesit). Ön sayfalar ve kapaklar ayrıca büyük boyutta incelendi.
- Temas sayfası ölçeğinde harf düzeyindeki hatalar seçilemez. Bunlar için metin katmanının harf harf karşılaştırmasına dayanıldı (`METIN_BUTUNLUGU_RAPORU.md`). Matbaa provasında bir insan dizgicinin sayfa sayfa son okuması önerilir.

## 5. Türkçe karakter ve yazı tipi testi
`GLIF_TESTI.pdf` / `.png`: ç Ç ğ Ğ ı I i İ ö Ö ş Ş ü Ü â Â î Î û Û, Türkçe tırnaklar, kesme işareti, üç nokta ve uzun çizgi, dört biçimde (normal, italik, kalın, kalın italik) dizildi.
- Sonuç: Dört biçimde de bütün karakterler doğru; hiçbir karakter başka bir yazı tipine düşmüyor.
- **Bulunan ve giderilen sorun:** Sistemdeki `EBGaramond12-Bold.ttf` dosyasında bazı Türkçe harfler (ç, ğ, ı, İ, ş, ü) eksik; tarayıcı bunları Liberation Serif ile tamamlıyordu. Kalın ve kalın italik için açık lisanslı (SIL OFL) EB Garamond 700 kesimleri (`araclar/font/`, fontsource paketi) kullanıldı. Kitapta kalın yazı kullanılmadığı için iç bloğun yazı tipi listesinde yalnızca Regular ve Italic var.
