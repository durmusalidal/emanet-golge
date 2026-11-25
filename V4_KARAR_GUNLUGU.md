# V4 Karar Günlüğü

## X-01: Taban ve dal
- V4 dalı, V3'ün son commit'i b9cc916'dan `claude/ikinci-cekmece-v4-final` adıyla açıldı.
- V3_COMPLETED durumu ve V3 dosyaları değiştirilmedi. V4 teslimleri `_FINAL` adıyla ayrı üretilecek.
- `teslim/V3_FINAL_RAPORU.md` depoda mevcut ve korunuyor. V3 teslim ZIP'inde yoktu; final paketine dahil edilecek.

## X-02: Birincil hukuk kaynağına erişilemedi
- mevzuat.gov.tr önce vekil sunucuda 403 verdi. Ortama izin eklendi (kullanıcı onayıyla); istekler bu kez 60 ve 90 saniyede zaman aşımına uğradı. web-fetch aracı ENOTFOUND döndü.
- Karar: Birincil metin doğrulanmış gibi gösterilmedi. İkincil kaynaklar (madde yorumları, Resmî Gazete künyeleri) URL ve kesinlik derecesiyle `editor/v4/HUKUK_TEKNIK_KAYNAKLAR.md` içine yazıldı. Hukuk okuması uzman kontrol listesine kondu.

## X-03: Yediemin / paravan (Bölüm 20)
- V3'te Cihan, hâlâ tereke kapsamındaki paravanın kanadını Nuri'nin tezgâhında tamamlatıyordu; bu, TMK 600 ve yediemin yükümlülüğüyle çelişebiliyordu.
- Karar: Paravana dokunulmuyor; önce dükkânda bekliyor, sonra eve gidiyor. Cihan, babasının yarım kanadının ölçüsünde ayrı bir kanat yapıyor. Duygusal yük korunuyor, hukuki risk kalkıyor. Sıra 1 kaydı buna göre yeniden yazıldı.

## X-04: Kaset yönü (Bölüm 2)
- "Sırtları yukarı" dizilim, bölme yüksekliğini yaklaşık 7 cm'e düşürüyor ve Bölüm 11'deki 11 cm ile çelişiyordu.
- Karar: "sırtları bana dönük"; bölme ölçüsü "on dört santim derin, ağzı da on dört santim yüksek" olarak açık yazıldı.

## X-05: Bölüm 17'den bir vecize çıkarıldı
- "Bilmek bir kere olur, biter. Bilmemek her gün yeniden yapılır." cümlesi, annenin somut "Her sabah kalktım, seçtim…" satırlarının söylediğini soyut olarak tekrarlıyordu.
- Karar: Çıkarıldı. Somut satırlar kaldı. Bu cümleyi alıntılayan eski V2 tanıtım belgeleri kullanılmamalı (`pazarlama/ALINTI_DOGRULAMA_FINAL.md`).

## X-06: Leyla karakter kartı
- V2 kartında Leyla'nın unvanı V3 metniyle uyuşmuyordu.
- Karar: Kartın kendisi düzenlendi; alt başlık Lato Bold ile "SANAT TARİHÇİSİ VE RESİM BİLİRKİŞİSİ" olarak yeniden dizildi (`teslim/gorsel/tanitim/08_Karakter_Leyla_FINAL.png`). Eski kart final pakete konmadı.

## X-07: EPUB kapak kimliği
- V3 EPUB'u epubcheck'te RSC-005 hatası veriyordu (rakamla başlayan id). V4 derlemesi kapağı `kapak_on.png` adıyla kopyalıyor. V3 dosyası korundu; kusur raporda belirtildi.

## X-08: Bağımsız okuma bulguları
- 12 bulgu ve E maddesi: 1, 2, 3, 4, 5, 6, 11, 12 ve E uygulandı; 7, 8, 9, 10 kısmen uygulandı. Gerekçeler `editor/v4/OKUR_PERSPEKTIFI.md`.
- Reddedilen: Bölüm 17'deki fiil dizisinin ("kalktım, seçtim…") kısaltılması önerisi. Bu dizi V3'te korunması kararlaştırılmış anlatıcı sesidir.
- Kantin sahnesinin (Bl. 16) yapısal olarak bölünmesi insan editöre bırakıldı.

## X-09: Durum etiketi
- Kitap insan okuru, hukukçu ve konservatör okumasından geçmedi. Bu nedenle son durum PUBLISH_READY değil, V4_EDITORIAL_COMPLETE / PUBLICATION_CANDIDATE.
