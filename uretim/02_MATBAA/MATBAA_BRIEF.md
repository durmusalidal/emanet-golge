# İkinci Çekmece: Matbaa Brief'i

Bu belge, dosyaları bir matbaaya ya da baskı öncesi (prepress) uzmanına verirken eksikleri ve kararları tek yerde toplar. **Bu klasördeki dosyalar baskıya hazır değildir.** Baskı öncesi teknik inceleme ve aşağıdaki işler tamamlanmalıdır.

## 1. Teslim edilenler
- `IKINCI_CEKMECE_BASKI_IC_BLOK.pdf`: 135 × 210 mm, 212 sayfa, siyah-beyaz iç tasarım, fontlar gömülü.
- `TAM_KAPAK_FINAL.pdf`: 286 × 216 mm, sırt 10,0 mm (varsayım), 3 mm taşma, TrimBox tanımlı, yazılar vektör.
- `ON_KAPAK_FINAL.png`, `ARKA_KAPAK_FINAL.png`, `KITAP_SIRTI_FINAL.png`, `TAM_KAPAK_FINAL.png`: aynı kapağın 300 ppi tuvaldeki parçaları (ön ve arka panel 138 × 216 mm; dış kenarlarda taşma var, sırt tarafında yok).
- `BASKI_OZELLIKLERI.md`: ölçüler, sırt hesapları, çözünürlük tablosu.

## 2. Matbaadan istenecek bilgiler
1. Kâğıt türü, gramajı ve **yaprak kalınlığı** (teknik föy). Sırt buna göre yeniden hesaplanacak.
2. Cilt yöntemi (Amerikan cilt önerilir) ve cilt payı gereksinimi. İç kenar boşluğu şu an 17 mm'dir; matbaa daha geniş iç pay isterse iç blok yeniden derlenmelidir.
3. Forma düzeni (16'lı forma için 212 → 216/224 sayfa tamamlaması).
4. Taşma payı (3 mm varsayıldı) ve güvenli alan kuralı. Ön kapakta yazar adı kesim çizgisinden yaklaşık 6 mm içeride; matbaanın güvenli alanı daha büyükse kapak düzeni gözden geçirilmeli.
5. Renk profili (ör. ISO Coated v2 / FOGRA39 ya da matbaanın kendi profili) ve PDF standardı (PDF/X-1a, PDF/X-4).
6. Kapak kartonu ve selefon (mat önerilir).
7. Barkod yeri ve ölçüsü (ISBN alındıktan sonra).

## 3. Yapılmamış olanlar (bu dosyalar bunları içermez)
- **CMYK dönüşümü ve renk provası yapılmadı.** Bütün dosyalar RGB. Koyu petrol yeşili ve altın tonlar CMYK'da kayabilir; ıslak prova önerilir.
- **İç metin rengi RGB koyu kahve-siyahtır (#2b2620).** Baskıda dört renkli siyaha dönüşmemesi için **yalnızca K (siyah) kanalına** çevrilmelidir.
- **PDF/X doğrulaması yapılmadı.** Bu ortamda preflight aracı (ör. Acrobat Preflight, callas pdfToolbox) yok.
- **Görsel çözünürlüğü baskı için düşük.** Ön kapak görseli yaklaşık 180 ppi, arka kapak ve sırt dokusu yaklaşık 120 ppi. 300 ppi tuvale büyütme yapıldı; bu, gerçek çözünürlük artışı değildir. Onaylı tasarımın daha yüksek çözünürlüklü kaynağı ya da bir tasarımcının aynı kompozisyonu yeniden üretmesi gerekir.
- **Ön kapaktaki yazar adı ve kitap adı görselin parçasıdır** (onaylı görsel; harfler kontrol edildi, bozulma yok). Baskı keskinliği için tasarımcının bunları aynı yerleşimle vektör olarak yeniden dizmesi önerilir. Arka kapak ve sırt yazıları zaten vektördür.
- **Sırt ölçüsü kesin değil** (10,0 mm varsayım).
- ISBN, barkod, yayınevi logosu, fiyat ve bandrol yok; uydurulmadı.

## 4. Kapakta korunan onaylı öğeler
- Ön kapak: antika ahşap çekmece, eski kaset, tahta asker, anahtar ve mektuplar, İstanbul ve Boğaz manzarası, koyu petrol yeşili perdeler, krem-altın serif tipografi. Görsel değiştirilmedi; yalnızca 3 mm taşma ve güvenli alan için 2,5 mm aşağı kaydırıldı (üstteki boşluk görselin kendi kenar dokusuyla dolduruldu).
- Arka kapak: eski yalı fotoğrafı, mektuplar, defne dalı, altın ayraç süsleri. Onaylı görseldeki eski arka metin (finali açık ediyordu) temizlendi; onaylı arka kapak metni EB Garamond ile dizildi. Slogan tırnaksız: roman alıntısı değildir.
- Sırt: onaylı tasarımdaki anahtar ve yalı simgesi ile koyu yeşil doku. Onaylı görseldeki sırt yaklaşık 20 mm genişliğe göre çizilmişti; gerçek 10 mm'lik sırtta yatay yazar adı sığmadığı için yazar adı ve kitap adı yukarıdan aşağı okunan tek satıra alındı.

## 5. Yeniden üretim
```bash
bash araclar/uretim_derle.sh 10.0
```
İç blok, önsözsüz PDF, kapaklar, kapaklı PDF, EPUB, DOCX ve MD yeniden üretilir, ardından doğrulayıcı çalışır. İlk argüman sırt genişliğidir (mm).
