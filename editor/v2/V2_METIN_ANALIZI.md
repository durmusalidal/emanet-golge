# V2 Metin Analizi (V1 üzerinde, Faz 2)

Ölçüm aracı: `araclar/sayim.py` (Yöntem A = proje sayımı, Yöntem B = boşluk parçaları; ifadeler tam kelime sınırıyla). Kalıp taraması: `re` ile geçici betik (sonuçlar aşağıda; betik V2 sonunda aynı biçimde yeniden çalıştırılacak).

## 1. Bölüm başına ölçüm (V1)
|Bölüm|A|B|sonra|bir şey|belki|bir süre|bilmiyorum|bir an|defterime yazdım|bir şey söylemedi|başını salladı|baktı|sustu|çay|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|01|2201|2191|13|7|8|1|2|1|3|0|0|4|0|1|
|02|1782|1770|16|4|7|5|2|1|3|0|1|4|0|1|
|03|1840|1835|19|11|0|3|2|1|1|0|1|8|0|2|
|04|1741|1740|20|10|4|0|2|2|0|2|0|5|0|5|
|05|2040|2035|21|10|4|3|1|4|1|0|1|7|1|1|
|06|1809|1807|16|10|2|2|2|1|3|1|0|7|0|3|
|07|1822|1821|17|12|10|2|5|0|0|1|0|2|1|2|
|08|1822|1816|8|13|11|4|4|0|1|2|0|4|2|5|
|09|1867|1866|18|9|3|4|1|1|0|1|2|10|0|4|
|10|1760|1759|19|17|1|4|5|2|0|0|1|4|0|3|
|11|2007|2003|19|12|2|5|2|1|0|3|0|5|0|0|
|12|2058|2055|14|18|3|4|4|1|0|1|2|4|0|2|
|13|1653|1653|22|16|2|4|1|0|0|3|2|12|0|3|
|14|1623|1621|18|14|5|6|1|0|0|1|1|5|0|1|
|15|1801|1801|18|9|3|3|3|2|0|0|0|6|3|3|
|16|1887|1886|17|12|5|3|5|1|0|0|2|5|1|4|
|17|2543|2540|22|12|5|7|5|4|0|1|2|11|1|2|
|18|1865|1864|20|11|5|3|3|0|0|2|1|8|0|4|
|**Toplam (kitap dosyası)**|**34.121**|**34.063**|**317**|**207**|**80**|**63**|**50**|**22**|**12**|**18**|**16**|**111**|**9**|**46**|

Bölüm toplamları kitap dosyasından küçük farklarla ayrışabilir (kitap dosyasında başlık sayfası ve bölüm başlıkları biçimi). Karşılaştırmada kitap dosyası esas alınır.

## 2. Kalıp taraması (V1)
| Kalıp | Toplam | En yoğun bölümler |
|---|---|---|
| Cümle başı "Sonra" | 173 | 13 (17), 17 (17), 11 (14), 14 (13), 9–10 (12) |
| Üç cümle içinde art arda "Sonra" başlangıcı | 14 kez | 13, 17 |
| "X değil, Y" karşıtlığı (virgüllü) | 85 | 12 (11), 10 (7), 16 (7) |
| "… değil. …" iki cümlelik karşıtlık | 32 | 17 (5), 12 (4) |
| "gibi" | 95 | dağınık; 2 ve 7'de 9'ar |
| "sanki" | 10 | 10 (4) |
| Aynı paragrafta "Belki … Belki" | 20 | 8 (4), 7 (3) |
| "Otuz iki yıl" | 33 | 16 (7), 9 (6) |
| "On iki yıl(dır)" | 23 | 17 (6) |
| "Hoşça kal demeden" | 5 | 7, 12, 13, 17, 18 (bilinçli motif; 3'e indirilecek) |
| "Bir şey diyemedim / söyleyemedim" | 8 | 14, 17 |
| "Bir şey söylemedi(m)" (büyük-küçük harf dahil) | 29 | 6, 11, 13, 16 |

## 3. Nitel bulgular
1. **"sonra" ve "bir şey":** İki ifade 524 kez geçiyor. "sonra"nın yarısından fazlası cümle başında ve eylem dizilerini bağlıyor (kalktı. Sonra… Sonra…). Hedef: sonra ≤ 200, bir şey ≤ 130. Yöntem: eylem dizilerinde bağlacı düşürmek, zarf-fiil (-ip, -ince, -dikten sonra) ile birleştirmek, belirsiz "bir şey"i somut nesne/sözle değiştirmek. Anlam taşıyan "bir şey" (ör. "Bir şey var. Ne olduğunu söyleyemem.") korunur.
2. **"X değil, Y" ve aforizmalar:** Anlatıcının imza kalıbı, ama yoğunluk yer yer vaaz tonuna dönüşüyor. Silinecek/sadeleşecek örnekler: Bölüm 1 "Şimdi verebiliyorum: …", Bölüm 2 "Çilingirler, kâtipler kadar suskundur.", Bölüm 3 "Dürüst adam bu kadar gülmez.", Bölüm 5 "Tutanakta aynı görünür, ama aynı olmaz.", Bölüm 10 "İnanmak istemeyi bıraktım. Arada fark var.", "Beklemek, gelmemesinden daha zor.", Bölüm 15 "Ailem bir tabloyu sattı ve yerine bir yalan astı…", "Kanunun ironisi…", Bölüm 16 "'bilmiyorum'un bazen bir kapıyı kapatmak değil, açık tutmak olduğunu", Bölüm 17 "Eşyalar konuşmuyor. İnsanlar konuşuyor…", Bölüm 18 "Kimse bir şey çalmadı. Yalnızca yalan söyledi." Korunacak (hak edilmiş): "Yarım olduğu için eksik değildir.", "Bu, kendi adıma imzaladığım ilk kâğıttı." (sadeleştirilerek), "Ama bilmemeyi çok iyi becerdi.", "Ben o başkasını tanımıyorum. Seni tanıyorum."
3. **"belki" kümeleri:** Bölüm 1 (dörtlü Belki), 7, 8 ve 18'de üç-dört "belki" art arda. Her kümede en fazla iki.
4. **Sahne sonları:** 18 bölümde 107 sahne sonu tarandı. Büyük çoğunluğu somut eylem/nesneyle kapanıyor (iyi). Aforizmayla kapanan 6 sahne (yukarıdaki listede) somut kapanışa çevrilecek.
5. **Anlatıcının açıklama refleksi:** Okurun gördüğü şeyi bir cümleyle yeniden söyleme (ör. Bölüm 11 "Yalan değildi. Tam olarak değil."; Bölüm 13 "Otuz iki yıl önce o duvarın örülüşünü izlemiş olabilecek biri olarak"; Bölüm 12 "Bir insanın uzanabileceği kadar değil…"). Bu cümleler silinecek ya da yarım cümleye indirilecek.
6. **Tekrar eden imgeler:** "Ellerini dizlerinin üstüne koydu" (Müzeyyen), "gözlüğünü çıkardı, kızının kalemliğinin yanına bıraktı" (Ergin), "Hoşça kal demeden", "ipleri üç kere kontrol etti. Sonra bir kere daha" (17 ve 18'de aynen). Motif olarak bilinçli kullanılanlar korunur; aynen tekrarlar (ip kontrolü) birinden çıkarılır.
7. **Dil hataları (tespit edilenler):** Bölüm 1 "Gülmeme" → "Gülmesine"; Bölüm 10 "Bunları bilmediğinden değil, sormadığım için sormadım." (anlamsız); Bölüm 15 "Ben o gece bir kaza olduğunu söylediler, dedim." (bozuk); Bölüm 2 "Kabanını çıkarmadan" tekrar. Satır satır geçişte tüm bölümlerde ayrıca taranacak.
8. **Süreklilik hataları (metinden):** Bölüm 15 "ağabeyim" (Kerem küçük kardeş); Bölüm 12 "Kasımın son günlerinde" (2 Aralık) ve "Yirmi yedi yıl" (32); Bölüm 11 "o sabah" (mühür pazartesi takıldı, sahne salı); Bölüm 15 Remzi "mühür yoktu daha o zaman" (yalı 1998'den beri mühürlü; yan kapıda mühür yok); Bölüm 18 Köln mektubunun çekmecede olması (savcılığa delil verilmişti; iade cümlesi gerekli); Bölüm 9 Nuri "pasaportunu bile kaybederdi" (pasaport hep cebindeydi, Bölüm 16); Bölüm 4 Fikriye "on beş yıldır" (2002 nişanı; 20+ yıl olmalı).
