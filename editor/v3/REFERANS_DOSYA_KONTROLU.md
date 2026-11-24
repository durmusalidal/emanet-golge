# V3 Referans Dosya Kontrolü

Paketler: `IKINCI_CEKMECE_V3_01_ANA_PAKET.zip` (zorunlu), `_02_ARSIV.zip` ve `_03_ARSIV.zip` (isteğe bağlı eski tasarımlar). Üçü de yüklendi, bağımsız açıldı, betik içermiyor. `00_BASLA/DOSYA_ENVANTERI.md`'deki 47 dosyanın SHA-256 değerleri birebir doğrulandı (47 doğru, 0 farklı, 0 eksik). Yüklenen master prompt ile paketteki `V3_MASTER_PROMPT_GUNCEL.md` birebir aynı.

Konum: ana paket `referanslar/chatgpt_v3/` (depoda, V3 dalı). Arşivler: yalnızca oturum çalışma alanı; depoya eklenmedi, çünkü nihai çıktıda kullanılmayacaklar.

| Dosya | Durum | Seçilen kullanım | Nihai çıktı eşleşmesi |
|---|---|---|---|
| `01_ONAYLI_TASARIM/01_TAM_KAPAK.png` (1536×1024, RGB) | Bulundu, onaylı | Tek geçerli tam kapak görsel referansı | Kapak brief'i ve EPUB/ön izleme için yalnızca ön yüz kırpımı kullanılmaz; ön kapak için 02 kullanılır. Arka kapaktaki eski blurb ve slogan nihai değildir (master prompt §9); nihai arka kapak metni `02_ONAYLI_METINLER/ARKA_KAPAK.md` |
| `01_ONAYLI_TASARIM/02_ON_KAPAK.png` (1024×1536, RGBA) | Bulundu, onaylı | Ön kapak görseli | EPUB kapağı ve okuma PDF'si ön izlemesi (raster konsept; matbaa dosyası değil) |
| `01_ONAYLI_TASARIM/03_VINTAGE_BEYAZ_IC_TASARIM.pdf` (26 s., 382,68×595,28 pt = 13,5×21 cm, EB Garamond 12) | Bulundu, onaylı | Mizanpaj ölçüleri ve tipografi kaynağı; örnek metni değil | V3 okuma PDF'si. Not: örnek PDF yazı tipini WinAnsi kodlamasıyla gömüyor (ğ, ş, ı, İ yok); V3'te Unicode gömülecek |
| `01_ONAYLI_TASARIM/04_CIFT_TARAFLI_AYRAC.png` | Bulundu, onaylı | Ayraç konsepti (ön: kapak; arka: yalı fotoğrafı, defne, slogan) | Ayraç brief'i. Slogan roman alıntısı olarak etiketlenmez |
| `02_ONAYLI_METINLER/ARKA_KAPAK.md` | Bulundu | Aynen | `teslim/ARKA_KAPAK_V3.md` |
| `02_ONAYLI_METINLER/ITHAF.md` | Bulundu | Aynen | `teslim/ITHAF.md`, PDF/DOCX ön sayfa |
| `02_ONAYLI_METINLER/KUNYE_TASLAK.md` | Bulundu | Geçici künye | `teslim/KUNYE_TASLAK.md`, ön sayfa |
| `02_ONAYLI_METINLER/YAZAR_HAKKINDA.md` | Bulundu | Aynen | `teslim/YAZAR_HAKKINDA.md`, kitabın sonu |
| `03_TANITIM_V2/*.png, *.jpg` (11 görsel) | Bulundu | V2 tanıtım taslakları; alıntı ve olay bilgisi V3 ile doğrulanacak | Faz F tanıtım doğrulaması |
| `03_TANITIM_V2/12_Tanitim_Metinleri_ve_Fragman.md` | Bulundu | Taslak | `pazarlama/` V3 tanıtım metinleri ve fragman |
| `04_EDITORYAL_KAYIT/01_ILK_PROJE_AKTARIMI_V1.txt`, `02_KARARLAR_VE_ACIK_ISLER.md` | Bulundu | Bağlam ve kullanıcı kararları | Karar günlüğü |
| `90_ARSIV_KULLANMA/` (16 dosya, 02 ve 03 paketleri) | Bulundu | Kullanılmaz (reddedilmiş alternatifler, hatalı 3D maketler, eski iç tasarımlar) | — |

## Açık eksikler
- Matbaa verisi yok: kâğıt cinsi, gramaj, cilt tipi, sırt kalınlığı, renk profili, taşma payı. Tam kapak bu yüzden baskıya hazır olarak sunulamaz.
- Kapak görselleri raster konsepttir (1536×1024 ve 1024×1536 piksel). 13,5×21 cm ön yüz için 300 dpi baskı yaklaşık 1594×2480 piksel gerektirir; mevcut ön kapak bu çözünürlüğün altında.
- ISBN, yayınevi, baskı tarihi bilinmiyor (uydurulmayacak).

## Yayın tasarımı kontrol tablosu (Faz E)
| Öğe | Onaylı referans | V3 çıktısı | Durum |
|---|---|---|---|
| Sayfa boyutu | 13,5 × 21 cm (382,677 × 595,276 pt) | `IKINCI_CEKMECE_V3.pdf`: 382,677 × 595,276 pt, 210 sayfa | ✓ |
| Yazı tipi | EB Garamond 12, onaylı PDF'te WinAnsi (Türkçe glif yok) | EB Garamond 12 Regular ve Italic; Identity-H, Unicode, gömülü alt küme. Sayfa başlıkları da gömülü EB Garamond (reportlab alt kümesi). | ✓ Kutucuk sorunu yok. ğ, ş, ı, İ, Ğ, Ş, ç, ö, ü normal ve italikte render edilip metin katmanından çıkarıldı. Kalın biçim kitapta kullanılmıyor; ayrı bir testte EB Garamond Bold'da da Türkçe harfler doğru render edildi ve çıkarıldı. Kalın italik (EB Garamond 12'de yok, yapay üretiliyor) ve kalın uzun tire (yedek yazı tipine düşüyor) kullanılmamalı. |
| Başlık sayfası | Çift çerçeve, köşe süsleri, yazar, italik iki satır başlık, aralıklı "ROMAN", süs çizgileri | Aynı düzen, SVG süslerle | ✓ (süs çizimi birebir kopya değil, eşdeğer) |
| İthaf | İtalik, ortalı, ayrı sayfa | Onaylı metin aynen, s. 3 | ✓ |
| Künye | Ayrı sayfa, küçük punto | `KUNYE_TASLAK.md` görünür metni aynen, s. 4. Sahte ISBN, yayınevi ya da AI beyanı yok. | ✓ |
| Bölüm açılışı | "BÖLÜM I" aralıklı büyük harf, italik başlık, süs çizgisi, sayfa başlığı yok | Aynı. Bölümler sağ sayfadan açılır; gerektiğinde önüne boş sayfa eklenir. | ✓ |
| Sayfa başlıkları | Sol sayfada "Durmuş Ali Dal", sağ sayfada "İkinci Çekmece"; italik, altı çizgili | Aynı | ✓ |
| Folyo | Alt orta | Alt orta; ön sayfalarda ve boş sayfalarda yok | ✓ |
| Gövde | İki yana yaslı, girintili, konuşma çizgisi | Aynı. TDK hece kuralıyla yumuşak tire ve eski üslup rakamlar. | ✓ |
| Sahne geçişi | Süs | SVG süs | ✓ |
| Biyografi | Kitabın sonunda | "Yazar Hakkında", onaylı metin aynen | ✓ |
| EPUB kapağı | `02_ON_KAPAK.png` | Değiştirilmeden kapak olarak gömüldü | ✓ |
| Tam kapak | `01_TAM_KAPAK.png`; eski yazı nihai değil | `teslim/gorsel/TAM_KAPAK_ONIZLEME_V3.png`: onaylı arka kapak metni ve slogan. Ön kapak ve sırt değişmedi. | ✓ ön izleme. Baskıya hazır değil (çözünürlük, sırt, CMYK). |
| Ayraç | `04_CIFT_TARAFLI_AYRAC.png` | Kullanılmadı ve değiştirilmedi; baskı brief'i yazıldı | Brief |
| 90_ARSIV ve 3D maketler | Kullanılmaz | Kullanılmadı | ✓ |
| Dul ve yetim satır | — | Chromium widows/orphans 2. Bölüm sonunda 5 satırdan kısa sayfa yok (otomatik tarama). | ✓ |
| Sayfa görüntüleri | — | 210 sayfanın tamamı render edildi ve 7 temas sayfasında görsel olarak incelendi | ✓ |
