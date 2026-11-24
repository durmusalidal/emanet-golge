---
name: kronoloji
description: Romanın kanonik zaman çizelgesini (wiki/kronoloji.md) tutar; tarih, gün, yaş, süre, mevsim, bayram ve geri dönüş (flashback) tutarlılığını hesaplayarak denetler. "Kronoloji", "zaman çizelgesi", "tarih tutuyor mu", "kaç yaşında", "hangi gün", "zaman hatası" denildiğinde, her bölüm tamamlandığında ve geri dönüşlü sahnelerde kullan.
---

# Kronoloji

Roman hafızasının sahibi novel-hint katmanıdır (`wiki/`). Bu skill o katmana **hesaplanabilir bir zaman çizelgesi** ekler.

## Tek kaynak
- **Kanonik dosya:** `<roman kökü>/wiki/kronoloji.md`
- story-skills'in `plot/timeline.md` dosyası bu dosyaya bağlantı verir ve ayrı olay listesi tutmaz. Böylece çift kaynak oluşmaz.
- `/book-bible` raporundaki zaman çizelgesi türetilmiş bir rapordur. Çelişki varsa kanonik kaynak `wiki/kronoloji.md` dosyasıdır.

## Dosya biçimi
```markdown
# Kronoloji
Hikâye şimdiki zamanı: <yıl veya göreli başlangıç "G0">

## Sabitler
| Karakter | Doğum (yıl/tarih) | Kaynak (bölüm) |

## Olaylar
| Kimlik | Tarih / göreli zaman | Gün | Bölüm-sahne | Olay | Kim biliyor | Kaynak |
| K-001 | 1998-08-17 | Pazartesi | 03-2 | ... | Ayşe | ch03 "…" |
```
- Kesin tarih yoksa göreli zaman kullan (G0, G0+3g, G0-12y).
- "Kim biliyor" sütunu bilgi tutarlılığı içindir: bir karakter öğrenmeden önce o bilgiyi kullanamaz.

## Denetimler
1. **Gün ve tarih:** Haftanın günü tarihle uyuşuyor mu? Hesapla, tahmin etme (`python3 -c "import datetime;print(datetime.date(1998,8,17).strftime('%A'))"`).
2. **Yaş:** Her bölümde geçen yaş ifadesi, doğum yılı ve hikâye tarihiyle uyumlu mu?
3. **Süre ve mesafe:** Yolculuk, iyileşme, hamilelik, resmî işlem ve mektup ulaşma süreleri gerçekçi mi?
4. **Mevsim ve ışık:** Hava, gün ışığı, okul tatili ve hasat zamanı tarihle uyumlu mu?
5. **Değişken bayramlar:** Ramazan ve Kurban bayramları her yıl yaklaşık 10–11 gün öne kayar. Belirli bir yıl söz konusuysa tarih **kesin olarak doğrulanmadan** sahneye yazılmaz. Doğrulanamıyorsa `wiki/kronoloji.md` dosyasında "doğrulanmadı" olarak işaretlenir.
6. **Geri dönüşler:** Her geri dönüşün zaman damgası ve şimdiki zamana göre farkı kayıtlı olmalıdır. Fiil kipi geçişleri (-dı / -mış / -yordu) okuru doğru taşımalıdır.
7. **Bilgi sırası:** "Kim biliyor" sütunuyla diyalog ve iç ses karşılaştırılır.

## Ne zaman çalışır
- Bölüm tamamlandığında: yalnızca o bölümün olaylarını ekle ve yalnızca o bölümü denetle (tüm kitabı yeniden okuma).
- Bir revizyon olay sırasını değiştirdiğinde: etkilenen kayıtları güncelle ve `/continuity-check` önerisinde bulun.
- Tüm kitap kronoloji denetimi yalnızca kilometre taşlarında yapılır (ROMAN_WORKFLOW.md).
