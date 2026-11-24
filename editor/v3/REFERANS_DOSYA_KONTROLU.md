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

## Yayın tasarımı kontrol tablosu
(Faz E sonunda doldurulur.)
