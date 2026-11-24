# Tanıtım Alıntılarının V3 Doğrulaması

Kaynak: `referanslar/chatgpt_v3/03_TANITIM_V2/` (V2 tanıtım taslakları). Karşılaştırma `bolumler/` altındaki V3 metniyle yapıldı. Tablodaki pasajlar `python3 araclar/v2_alinti.py pazarlama/ALINTI_DOGRULAMA_V3.md` komutuyla birebir aranır.

## Roman alıntıları (alıntı kartları)
| # | Bölüm | Pasaj |
|---|---|---|
| 1 | 1 | Köpek bana değil, elimdeki makasa havladı. |
| 2 | 3 | Siz sayıyorsunuz, ben bakıyorum. Bunu baştan anlaşalım. |
| 3 | 4 | Çocukken annemin dikiş makinesinin sesiyle uyurdum. |

Sonuç: Üç alıntı da V3'te değişmeden duruyor. Kartlar (`03_Alinti_01`, `04_Alinti_03`, `05_Alinti_04`) olduğu gibi kullanılabilir.

## Alıntı olmayan tanıtım metinleri
| Görsel / metin | İçerik | V3 durumu |
|---|---|---|
| `06_Karakter_Cihan` | "Zabıt kâtibi. Yıllardır başkalarının eşyalarını kayda geçiriyor…" | Uyumlu |
| `07_Karakter_Müzeyyen` | "Cihan'ın annesi. Dikiş makinesi…" | Uyumlu |
| `08_Karakter_Leyla` | "Sanat tarihçisi ve restoratör" | **Güncellenmeli.** Romanda Leyla bilirkişi listesinden seçilen bir resim bilirkişisi ve Sabri Nedim monografisi yazan bir sanat tarihçisi. Restoratör değil; atölyeyi bir kâğıt restoratörüyle paylaşıyor (Bl. 8). Öneri: "Sanat tarihçisi, resim bilirkişisi". Açıklama metni uyumlu. |
| `12_Tanitim_Metinleri_ve_Fragman.md` | Karakter paylaşımında "restoratör" | Aynı düzeltme; `pazarlama/TANITIM_METINLERI_V3.md` içinde yapıldı. |
| `01_Instagram_Kapak`, `11_Tanitim_Afisi` | Onaylı ithaf | Birebir uyumlu |
| `02_Instagram_Hikaye` | "Babasının neden dönmediğini yıllarca merak etti. Cevap sandığından çok daha yakınında." | Onaylı arka kapaktan uyarlama; roman alıntısı değil. Uyumlu. |
| Tanıtım sloganı | "Bazı gerçekler saklanmaz, sadece başka bir çekmeceye kaldırılır." | Romanda geçmez (`grep` ile doğrulandı). Yalnızca **slogan** olarak kullanılmalı; "romandan" etiketi verilmemeli. |
| `09_Atmosfer`, `10_Atmosfer` | Konsept illüstrasyon | Metin içermiyor; romanın anlatısına aykırı bir ayrıntı görülmedi. |
| `11_Tanitim_Afisi` | "Edebî gizem ve psikolojik aile dramı" | Onaylı tür tanımı |

Görsellerin kendisi bu çalışmada yeniden üretilmedi. Leyla kartındaki unvan düzeltmesi, görselin kaynak dosyası (tasarım programı) üzerinden yapılmalıdır.
