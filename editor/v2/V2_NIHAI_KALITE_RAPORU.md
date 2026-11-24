# V2 Nihai Kalite Raporu

**Not:** Puanlar öznel editör değerlendirmesidir (1–10). Hedef bir puana göre ayarlanmadı. Gerçek okur testi, insan editör okuması, yapay zekâ tespit taraması ya da intihal taraması **yapılmadı**. Ajan denetimleri (Ajan 1 kurgu, Ajan 2 dil ve ilk okuma simülasyonu) yapay zekâ değerlendirmesidir; gerçek okur verisinin yerini tutmaz.

## 1. Ölçümler (aynı yöntem: `araclar/sayim.py`, `araclar/v2_karsilastir.py`)
| Ölçüm | V1 | V2 | Fark |
|---|---|---|---|
| Kelime (Yöntem A) | 34121 | 36093 | +1972 |
| Kelime (Yöntem B) | 34063 | 36032 | +1969 |
| Bölüm sayısı | 18 | 20 | +2 |
| Bölüm uzunluğu (en kısa–en uzun) | 1623–2543 | 1226–2287 | |
| Ortalama bölüm uzunluğu | 1895 | 1804 | |
| "sonra" | 317 | 224 | -93 |
| "bir şey" | 207 | 140 | -67 |
| "belki" | 80 | 61 | -19 |
| "bir süre" | 63 | 32 | -31 |
| "bilmiyorum" | 50 | 54 | +4 |
| "bir an" | 22 | 29 | +7 |
| "defterime yazdım" | 12 | 12 | +0 |
| "bir şey söylemedi" | 18 | 4 | -14 |
| "başını salladı" | 16 | 16 | +0 |
| "baktı" | 111 | 122 | +11 |
| "sustu" | 9 | 10 | +1 |
| "çay" | 46 | 50 | +4 |

| V2 bölüm | Kelime |
|---|---|
| 1. Mühür Sökümü | 2287 |
| 2. Kilitli Konsol | 1932 |
| 3. Cihazın Sesi | 1882 |
| 4. Evdeki Sandık | 1811 |
| 5. İtiraz ve Tehdit | 2113 |
| 6. Gizli Atölye | 1848 |
| 7. Geçmişin Parçaları | 1887 |
| 8. Kayıp Tablo ve Sahtecilik | 1900 |
| 9. Resmî Yalanın Çöküşü | 1889 |
| 10. Sessizlik Anlaşması | 1789 |
| 11. Kayıtların Devamı | 1989 |
| 12. Kuşatma | 2160 |
| 13. Doksan Santim | 1702 |
| 14. Karne Hediyesi | 1616 |
| 15. Kireç Kokusu | 1313 |
| 16. Kapı Aralığı | 1341 |
| 17. Anneyle Hesaplaşma | 1886 |
| 18. Misafir | 1226 |
| 19. Resmî Envanterin Sonu | 1665 |
| 20. Emanetin İadesi | 1857 |

Ek kalıp sayımları (geçici betik, aynı regex):
| Kalıp | V1 | V2 |
|---|---|---|
| Cümle başı "Sonra" | 173 | 75 |
| "X değil, Y" (virgüllü karşıtlık) | 85 | 86 |
| "otuz iki yıl" | 33 | 32 |
| "Bir şey diyemedim/söyleyemedim" | 8 | 8 |

**Dürüst not:** "sonra", "bir şey", "bir süre" belirgin azaldı. "X değil, Y" karşıtlığı toplamda azalmadı. Aforizmatik olanlar silindi, ama yeni sahnelerde yenileri doğdu. "baktı" 111'den 122'ye çıktı (yeni sahneler). "otuz iki yıl" ancak Bölüm 17'de azaltıldı. Bu üçü kalan zayıflıklar listesindedir.

## 2. On beş ölçüt (V1 → V2)
| Ölçüt | V1 | V2 | Dayanak (bölüm, örnek, değişiklik) |
|---|---|---|---|
| Özgünlük | 8 | 8 | Meslek (tereke kâtibi), envanter dili, ölçüyle çözülen sır V1'de zaten vardı. V2 bunu korudu, yeni bir buluş eklemedi |
| Olay örgüsü | 6 | 7 | V1'deki açıklar kapatıldı: anahtar (15), paranın kaynağı ve kasetin saklanma nedeni (16), 24. kasetin savcılıkta kalması (19), 90 cm'de temel duvarının elenmesi (12). Tesadüf olarak kalan: Feridun'un kantinde karşılaşılması (16) |
| Anlatıcı sesi | 8 | 8 | Ses korundu. Açıklayıcı cümleler silindi (11 "Yalan değildi…", 12 "uzanabileceği…") |
| Edebî üslup | 7 | 7,5 | Aforizmalar azaltıldı (1, 2, 3, 5, 10, 15, 16, 17, 20). "X değil, Y" yoğunluğu sürüyor |
| Türkçe doğallığı | 7 | 7,5 | Ajan 2'nin anlam bozuk 10 cümlesi düzeltildi ("Gülmeme", "Size Okan Bey'den duydum", "ki o sırada fark ettim"). "bir şey" −67, "sonra" −93 |
| Karakter derinliği | 6 | 7,5 | Gülay (2, 12, 13, 14, 16, 18, 19) ve Leyla (3, 8, 12, 13, 16, 18, 20) bağımsız istek ve bedel kazandı. Müzeyyen'in kendi hayatı (4). Tahsin'in sert yüzü (6, 7). Remzi'nin bağımlılığı (6, 15) |
| Psikolojik inandırıcılık | 7 | 7,5 | Cihan'ın yalanları ve tereddütleri (2 kapı, 3 Leyla, 5 "Yok efendim", 9 zil), parçalı çocukluk hatırası (7) |
| Diyaloglar | 7 | 7,5 | Leyla'nın açık konuşması somutlaştı (12). Feridun'un hukuki ritmi güçlendi (5, 16). Müzeyyen 17'de yer yer hâlâ yazınsal |
| Atmosfer | 8 | 8 | Değişmedi (Kanlıca, kayıkhane, bodrum, Kasımpaşa) |
| Tempo | 6 | 7 | V1 15 ve 17 bölündü. Kısa bölümler (15, 16, 18) ritmi değiştirdi. 19 ile 20 hâlâ çift kapanış gibi |
| Merak | 7 | 7 | Ölüm ipuçları 6'da azaltıldı, 12'deki ceset imâsı silindi. 13'te okur hâlâ büyük ölçüde emin |
| Anlaşılabilirlik ve bilgi sıralaması | 5 | 7,5 | Bölüm 1'in ilk sayfası meslek, görev, mühür, roller. İlk okuma simülasyonu: anlatıcı 3. paragrafta, bağlam 1. bölümde tek paragrafta anlaşılıyor (Ajan 2: 8/10) |
| Duygusal etki | 8 | 8 | 17 ve 20 korundu. Yeni: Remzi'nin oğlunun fotoğrafı (15), dikilmiş cep (20) |
| Süreklilik | 6 | 8 | 18 süreklilik hatası düzeltildi (V2_SUREKLILIK_DENETIMI §1). Ajan 1'in küçük bulguları (oda sayısı, Sıra 24, sofa) giderildi |
| Final | 7 | 7 | Çözümsüz bırakılan belirsizlik (Nermin/Remzi) güçlü. Motif yığını kısmen seyreltildi (ütü penceresi çıktı) |

Ajanların bağımsız puanları (V2): olay örgüsü mantığı 7, karakter derinliği 8, yapı ve tempo 7 (Ajan 1). Açılışın okuru yakalaması 8, Türkçe edebî kalite 7,5 (Ajan 2). Ajan puanları, ajan bulguları uygulanmadan önceki metne verilmiştir.

## 3. Başarısız ya da yarım kalan revizyonlar
- "X değil, Y" kalıbının toplam yoğunluğu düşürülemedi.
- "baktı" sıklığı arttı; ayrı bir geçiş yapılmadı.
- Bölüm 18 hâlâ ince (1.226 kelime). Hâkim Ergin anı eklendi, ama bölüm üç gevşek sahne olarak kalıyor.
- 19 ile 20 arasındaki çift kapanış hissi tamamen giderilmedi.
- Hedef kelime aralığına (40–45 bin) ulaşılmadı: 36.093. Bilinçli bir karar (V-08): şişirme yapılmadı.
- Hukuki ayrıntıların bir kısmı uzman okuması gerektiriyor (V2_HUKUKI_GERCEKLIK §5).
