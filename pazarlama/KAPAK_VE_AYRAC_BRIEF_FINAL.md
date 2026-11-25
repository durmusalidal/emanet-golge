# Kapak ve Ayraç Brief'i (final)

**Kural:** Yeni kapak üretilmez. Tek geçerli görsel kimlik kullanıcının onayladığı dosyalardır (`referanslar/chatgpt_v3/01_ONAYLI_TASARIM/`). `90_ARSIV` ve 3D maketler kullanılmaz. Bu brief, onaylı tasarımın baskıya hazırlanması için bir tasarımcıya / matbaaya verilecek iş tanımıdır. **Şu anki dosyalar baskıya hazır değildir.**

## 1. Onaylı kimlik
- **Ön kapak** (`02_ON_KAPAK.png`):
  - Hafif eskitilmiş koyu petrol yeşili zemin, ceviz çekmece.
  - Çekmecede kaset, anahtar, kırmızı ceketli tahta asker ve mektuplar.
  - Sağda pencereden Boğaz ve İstanbul.
  - Altın ve krem tipografiyle "Durmuş Ali Dal" ve "İkinci Çekmece".
- **Tam kapak** (`01_TAM_KAPAK.png`):
  - Sırtta yazar, kitap adı, anahtar ve yalı simgesi.
  - Arka yüzde eski yalı fotoğrafı ve defne dalı.
- **Arka kapak metni:** Onaylı metin, `teslim/ARKA_KAPAK_FINAL.md`. Görseldeki eski yazı finali açık ettiği için kullanılmaz.
- **Slogan:** "Bazı gerçekler saklanmaz, sadece başka bir çekmeceye kaldırılır." Roman alıntısı değildir.
- **ISBN, barkod, yayınevi logosu:** Şimdilik yok. Arka kapakta barkod için 50 × 30 mm'lik boş alan bırakılması önerilir.

## 2. V3 ön izlemesi
`teslim/gorsel/TAM_KAPAK_ONIZLEME_FINAL.png`:
- Onaylı tam kapağın arka yüzündeki eski yazı, aynı zemin dokusuyla örtüldü.
- Slogan ve onaylı arka kapak metni EB Garamond ile dizildi.
- Ön kapağa ve sırta dokunulmadı.
- Bu dosya yalnızca bir ön izlemedir. Tasarımcı metni vektörel ya da düzenlenebilir tipografiyle kurmalıdır.

## 3. Baskı için eksikler (ölçülerle)
| Konu | Durum | Gerekli |
|---|---|---|
| Ön kapak çözünürlüğü | 1024 × 1536 px: 13,5 × 21 cm'de yaklaşık 193 dpi | 300 dpi için en az 1594 × 2480 px. Taşma payıyla (3 mm) 1665 × 2551 px. |
| Tam kapak çözünürlüğü | 1536 × 1024 px: yaklaşık 287 × 216 mm tam yayılımda yaklaşık 136 dpi | Taşma payıyla en az 3390 × 2551 px (300 dpi). Sırt kesinleşince yeniden hesaplanır. |
| Sırt kalınlığı | Bilinmiyor | Yaklaşık hesap, FINAL PDF sayfa sayısıyla (FINAL_RAPORU): sayfa ÷ 2 = yaprak. 70 g/m² kitap kâğıdında yaklaşık 9,5–10,5 mm. 80 g/m² ya da hacimli (bulk) kâğıtta 12–14 mm. Matbaanın kâğıt mikron değeriyle kesinleşir. |
| Renk profili | RGB, profil yok | Matbaanın istediği CMYK profili (çoğunlukla ISO Coated v2 / FOGRA39 ya da matbaanın kendi profili). Koyu petrol yeşili zeminde toplam mürekkep sınırı kontrol edilmeli. |
| Tipografi | Görselin içine raster olarak gömülü | Kitap adı, yazar adı, sırt yazısı ve arka kapak metni ayrı katmanda, vektör olarak kurulmalı. "İ" ve "Ç" noktaları ile kuyrukları kontrol edilmeli. |
| Cilt | Bilinmiyor | Amerikan cilt (karton kapak) varsayımıyla. Kapak 300–350 g bristol, mat selefon önerilir. |

## 4. Ayraç (`04_CIFT_TARAFLI_AYRAC.png`)
- **Ölçü:** 5 × 18 cm, çift taraflı. Taşma payıyla 56 × 186 mm.
- **Ön yüz:** kitap kapağı. **Arka yüz:** yalı fotoğrafı, defne ve slogan.
- **Malzeme önerisi:** 350 g karton, iki yüz mat selefon, yuvarlak köşe (r = 3 mm).
- **Mevcut görsel:** 935 × 1683 px, iki yüz tek dosyada. Yüz başına yaklaşık 212 × 237 dpi.
- **Baskı için:** her yüz ayrı dosya, en az 661 × 2197 px (300 dpi, taşma payıyla).
- Slogan ayraçta "romandan" etiketi olmadan kullanılır.

## 5. Yapılmayanlar
- Yeni kapak, yeni ayraç ve 3D maket üretilmedi.
- Matbaa, kâğıt ve renk profili bilgisi yok. Baskıya hazır dosya iddiası yoktur.

## Final eki
- **Ayraç yüzleri:** Onaylı görsel iki ayrı düz yüze ayrıldı: `teslim/gorsel/AYRAC_ON_YUZ_REFERANS.png` (384 × 1480 px) ve `AYRAC_ARKA_YUZ_REFERANS.png` (380 × 1480 px). Maketteki gölge, krem zemin ve yuvarlatılmış köşe dışarıda bırakıldı. Bunlar **referanstır**: çözünürlükleri baskı için yetersiz (5 cm genişlikte yaklaşık 195 dpi). Gerçek kesim çizgisi, taşma payı ve köşe yarıçapı matbaa şablonunda kurulmalı.
- **Arka yüzdeki slogan** tırnak içinde yazılmış. Roman alıntısı gibi okunmasın diye nihai tasarımda tırnakların kaldırılması önerilir. Onaylı sanata bu çalışmada dokunulmadı.
- **Leyla kartı:** `teslim/gorsel/tanitim/08_Karakter_Leyla_FINAL.png`. Unvan satırı Lato Bold ile "SANAT TARİHÇİSİ VE RESİM BİLİRKİŞİSİ" olarak yeniden dizildi. Kartın geri kalanı özgün.
