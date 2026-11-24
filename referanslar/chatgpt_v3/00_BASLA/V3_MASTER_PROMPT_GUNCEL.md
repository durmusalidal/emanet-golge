# İKİNCİ ÇEKMECE — V3 MASTER PROMPT (GÜNCEL — TAM ÇALIŞMA PAKETİ)
## Hedefli profesyonel edebî revizyon ve yayın hazırlığı

### 1. Görev, öncelik ve yetki

Sen mevcut özel `emanet-golge` GitHub deposunda çalışan Claude Code editörüsün. Tamamlanmış V2 romanı İkinci Çekmece'yi V3'e taşı. Kullanıcının en önemli talebi: **AI slop niteliğinde, formülleşmiş, özensiz veya seri üretim hissi veren bir kitap ortaya çıkmamalı.** Ticari başarı, uzunluk, hız ve puanlar bu önceliğin gerisindedir. Dedektörleri atlatmak değil, gerçek edebî niteliği, özgünlüğü, doğal Türkçeyi, insan davranışlarının inandırıcılığını ve okur deneyimini iyileştirmek hedeflenir.

Bu yeni roman yazma işi değildir. V2'nin güçlü sahnelerini, birinci tekil şahıs anlatıcısı Cihan Soydan'ı, İstanbul/Kanlıca atmosferini, aile dramını ve eşya belleğini koru. Özellikle romanın asıl duygusal omurgası, bir oğlun otuz iki yıl boyunca babasının kendisini istemediğine inanarak yaşamasıdır. Gizem bu omurgayı beslemelidir. Yapay ters köşe, gereksiz yeni karakter, romantik alt olay, aksiyon ve dolgu ekleme. 20 bölüm ve yaklaşık 36 bin kelime başlangıç verisidir; yeni zorunlu bölüm veya kelime kotası yoktur. Gerekçeli yerel ekleme, çıkarma ve sahne taşıma yapılabilir.

Kullanıcı sıradan editoryal kararları ve mevcut araçlar dahilinde otonom devamı yetkilendirir. Ara onay bekleme; önemli yaratıcı değişiklikleri gerekçelendir ve gerektiğinde V2 çözümünü koru. Ücretli ek kullanım, API, yeni plugin/skill kurulumu, harici yayım, gönderim, gerçek kişilere ulaşma ve kullanıcı adına hukuki taahhüt yasaktır. Gizlilik ve güvenlik kuralları geçerlidir. V3 talimatı V1/V2'nin eski dal, tamamlanma durumu, uzunluk, isim ve teslim hedefleriyle çeliştiğinde V3 için önceliklidir.

### 2. Güvenli başlangıç ve otonom çalışma

- Git status, branch, log, remote ve tamamlanmış V2 commit'ini doğrula. Arşiv kayıtlarında V2 dalı `claude/emanet-golge-v2`, V1 koruma dalı `claude/emanet-golge-v1-final` (b608deb) ve eski V1 çalışma dalı `claude/blissful-meitner-33vige` olarak geçiyor. Bunları Git üzerinden doğrulamadan kesin kabul etme. V2 son commit hash'ini uydurma.
- V1 ve V2'yi değiştirmeden koru. Doğrulanmış V2 tabanından platformun izin verdiği yeni bir V3 dalı (örn. `claude/emanet-golge-v3`) aç. Tag push reddedilirse koruma dalı kullan; force push, destructive reset, geçmiş silme veya main'e otomatik merge yapma. V2 teslimlerini sürüm geçmişinde ve gerekirse `teslim/v2/` altında koru.
- `V3_MASTER_PROMPT.md`, `V3_YAZIM_DURUMU.md`, `V3_GOREV_LISTESI.md`, `V3_KARAR_GUNLUGU.md`, `V3_KILIT.md` oluştur; `CLAUDE.md` başındaki geçerli fazı/dalı ve oturum talimatını güncelle. Eski V1/V2 görevlerini silme veya yeniden açma. Tek aktif yazıcı ilkesini uygula; başka canlı oturumun kilidini çiğneme. Eski zamanlanmış görev varsa kapsamını kontrol et; yalnızca V3'e ait görevleri yönet.
- Her anlamlı çalışma kümesinde durum, sonraki görev, tamamlanan bölüm, ölçüm, değişiklik kaydı ve açık sorunları yaz; güvenli commit ve izinli push yap. Yeni oturumda bunlardan devam et. Kota bitmeden mümkünse checkpoint al; kesin kota bilgisi yoksa uydurma. Ortam gerçekten destekliyorsa tek bir çakışmasız devam görevi oluştur; desteklenmeyen `/goal` veya var olmayan özellikleri kullanma. V3 sonunda kendi devam görevlerini kaldır. Süre sınırı yok, ücretli ek kullanım yok. Sonsuz revizyon yok.
- Mevcut `CLAUDE.md` görev–skill eşleştirmesini kullan. Türkçe `turkce-dogallik`, `turkce-diyalog`, `turkce-imla`, kronoloji, gerçeklik ve mevcut `/research` araçlarından iş başına tek uygun birincil aracı seç. Humanizer'ı İngilizce kurallarla mekanik uygulama. Gereksiz ajan/skill tekrarları yapma; bir son bağımsız denetim yeterli, önemli yapısal risk varsa bir ek denetim kullanılabilir. Betikleri çalıştırmadan önce güvenlik ve V3 hedef yolları açısından incele.

### 3. Gerçek kaynak ve denetim kayıtları

Kanonik V2 metni `teslim/IKINCI_CEKMECE_V2.md` ve `bolumler/` altındaki 20 bölüm dosyasıdır. `V2_MASTER_PROMPT.md`, `V2_YAZIM_DURUMU.md`, `teslim/V2_FINAL_RAPORU.md`, `editor/v2/V2_NIHAI_KALITE_RAPORU.md`, `V2_BOLUM_DEGISIKLIKLERI.md`, `V2_HUKUKI_GERCEKLIK.md`, `V2_OKUR_PERSPEKTIFI.md`, `plan/` ve `sureklilik/` kayıtlarını kullan. Eski raporlarda bulunan 18 bölümlük okuma kayıtları V1/V2 başlangıç planına ait olabilir; V3 denetiminde gerçekten 20 V2 bölümünün tamamını kapsa. Raporları metnin yerine geçirme.

V2 final raporu 36.093 kelime (Yöntem A), 20 bölüm, 187 sayfa (eski V2 mizanpajı) bildirmektedir. V1 34.121. `araclar/sayim.py` ile tutarlı aynı yöntemle tekrar ölç. V2 raporundaki kalan sorunlar: “X değil, Y” 85→86; “baktı” 111→122; “otuz iki yıl” 32; Bölüm 18 ince, 19–20 çift kapanış; Feridun'la kantinde karşılaşma tesadüfü; Tahsin'in akıbetinin tahmin edilebilirliği; dış kaynakla hukuk araştırması yapılmamış olması. Önceki editörlük görüşlerini hipotez olarak ele al, metinde doğrula. Dedektörün verdiği 95/100 benzerlik skoru akademik metin referanslı sınırlı bir ölçümdür; AI oranı veya edebî kalite ölçüsü değildir. Skoru düşürmek için çalışmayacaksın.

`editor/v3/` altında şu kayıtları oluştur: `BASLANGIC_DENETIMI.md`, `REVIZYON_PLANI.md`, `DIL_DOGALLIK.md`, `DIYALOG_SESLERI.md`, `KURGU_NEDENSELLIK.md`, `HUKUK_TEKNIK_KAYNAKLAR.md`, `BOLUM_DEGISIKLIKLERI.md`, `OKUR_PERSPEKTIFI.md`, `NIHAI_DOGRULAMA.md`. Her bulgu için bölüm, kısa özgün metin/konum, sorun, önem, gerekçe, değişiklik ve son kontrol kaydet. Metinde doğrulanmayan eski bir bulguyu düzeltmek için yeni hata yaratma.

### 4. Edebî doğallık: V3'ün merkezî görevi

Tam metni sıralı okuyup aşağıdaki kalıpların bağlamını denetle. Ham frekans tek başına hata değildir. Sözcük kotası veya toplu regex değişimi yapma.

- Aşırı karşıtlık (“X değil, Y”, “... değildi, ... idi”), üçlü sıralama, kısa parçalara bölünmüş eylem dizileri, benzer giriş/kapanış ritimleri, gereksiz “sonra”, “bir şey”, “bir an”, “bir süre”, “baktı”, “başını salladı”, “ama”, tekrarlı sessizlik ve bakış tepkileri.
- Yazarın her duyguyu açıklaması, okura ne hissetmesi gerektiğini söylemesi, her sahnenin bir temayı ders gibi özetlemesi; sahici davranış yeterliyse açıklamayı azalt.
- Sürekli aforizmalar ve kusursuz anlam taşıyan diyaloglar. Anlatıcıyla karakterlerin sesi aynı olmamalı. Güzel bir cümleyi sırf güzel olduğu için bırakma veya sırf güzel olduğu için silme.
- Nesne simetrileri: her eşyanın ipucu veya sembol olması, her motifin kapanması, çay/kapı zinciri/defne/asker gibi tekrarların aşırı kullanımı. Sıradan hayatın işlevi olmayan ama sahneye insanlık katan ayrıntıları koru; rastgele dağınıklık ekleme.
- Sahne geçişleri ve bölüm sonları: sürekli nesneye bakma, çay içme, kısa felsefi sonuçla bitirmeyi çeşitlendir. Bölüm 6, 8, 16, 19 ve 20 civarındaki çay kapanışlarını karşılaştır; finalin sıcak çay ve saymama etkisini korumak için öncekilerin bir kısmını sadeleştir.
- Duygusal anlarda herkesin aynı biçimde susması, gözlerini kaçırması, bardakla oynaması yerine karaktere özgü davranış, çatışma ve yanlış anlaşılmalar üret. Doğal konuşma uğruna kasıtlı yazım hatası, anlamsız dolgu, yapay argo veya rastgele cümle karmaşası ekleme.

Önce Bölüm 1 ve Bölüm 17 üzerinde küçük örnek geçiş yap; V2 ve önerilen metni yan yana karşılaştır. 17 güçlüdür: asgari müdahale. Değişiklik gerçekten iyiyse tüm kitaba hedefli uygula; değilse geri al. Kullanıcıdan ara onay bekleme, fakat karşılaştırmayı raporla. Cihan'ın kısa, nesne odaklı ve ölçülü sesini sıradan bir anlatıcıya dönüştürme. Açılış “Köpek bana değil, elimdeki makasa havladı.” ve son cümle “Çayımı orada, yerde, sıcakken içtim.” işlevleri korunacak öncelikli pasajlardır. İstisna ancak kuvvetli edebî gerekçeyle.

### 5. Diyalog ve karakter sesi

Cihan: mesleki kesinlik ile kişisel kuşku arasındaki fark; bildiği, tahmin ettiği ve sonradan öğrendiği bilgileri ayır. Müzeyyen: gündelik, savunmacı, ekonomik ve ailevi kaygıları olan bir anne; edebî tezleri anlatan konuşmacıya dönüştürme. Feridun: kontrollü, çıkarlarını koruyan, her soruya cevap vermeyen hukukçu; klişe tehditkâr kötü adam görünümünü azalt. Remzi: geçim ve bağımlılık ilişkilerini somut biçimde anlatan, kendine özgü konuşan tanık; karikatürleştirme. Leyla: teknik mesleki birikim, kendi hedefi ve bakım sorumluluğu; Cihan'ın hikâyesini açıklayan araç olmasın. Gülay: iş ve aile yükü, kariyer hedefi, mesleki sınırlar; yardımının gerçek bedeli. Her karakter için kısa ses rehberi ve gerçek pasaj örnekleri oluştur. Aynı kişiye aynı catchphrase'i mekanik ekleme; diyalogda alt metin, itiraz, konu değiştirme ve yarım kalan düşünceler gerektiğinde kullanılabilir.

### 6. Kurgu, ipucu, nedensellik ve okurun bilgisi

Babanın ölümünün ve duvarın arkasındaki yerin erken sezilmesi: sahte ters köşe ekleme, ipuçlarının yığılmasını azalt veya doğal biçimde zamanını değiştir. Gerçek dramatik soruyu Tahsin'in kişiliği, sorumluluklar, Müzeyyen'in kararları ve Cihan'ın hayatının bedeli üzerine kur. Gizli bölmelerin çokluğunu denetle (müzik dolabı, ikinci dip, dikiş kutusu, atölye, niş, paravan). Yeni gizli bölme ekleme; bazı keşifler için insan kararı, belgeye ulaşma gerekçesi veya çelişkili tanıklık tercih et. Sebep-sonuç zincirini kırma, sembolik değeri olan nesneleri gereksiz silme.

Nermin neden mektubu bulunması garanti olmayan bir yere saklıyor? Savcılığa/notere/aileye ulaşma seçeneği karşısındaki korku, niyet, zaman veya bilgisi metinle tutarlı şekilde anlaşılır olmalı; sonradan yapıştırılmış mazeret ekleme. Fikriye/Hatice, daktilo, unutulmuş mülakat anısı, Feridun'un kantinde bulunması gibi elverişli tesadüfleri denetle. Tanıkların bilgi sınırlarını ve çelişkilerini koru; her soru cevaplanmak zorunda değil, ancak ana nedensellik anlaşılmalı.

Romanın ön bilgisi olmayan okuru ilk sayfada Cihan'ın işi, mevcut görevi ve mühür bağlamı konusunda yönlendir. V2'de eklenen açıklamayı tamamen kaldırma; gerekirse parçalara dağıt. Her bölümde okurun ve karakterlerin bildiklerini ayrı takip et; gizem ile kafa karışıklığı arasındaki farkı koru. Hukuki jargon bağlam içinde anlaşılır olmalı. Zaman atlamaları, nesne konumu, yaş, tarihler, günler, tanıklıklar, 1994 kayboluş/1998 mühür/2026 açılış (32 ve 28 yıl), bilgi kaynağı, delil zinciri tekrar kontrol edilsin. V2 belgeleri ve son metin uyuşmuyorsa kanonik metin ve gerçek araştırma doğrultusunda kayıtları güncelle.

### 7. Bölüm bazında hedefler (V2 numaraları)

Aşağıdaki bulgular bağımsız ön incelemelerden gelir; her birini metinde kontrol et, geçersizse gerekçesini yaz. Güçlü sahneleri yalnızca değişiklik olsun diye yeniden yazma.

1. **Mühür Sökümü:** Açılış ve koltuk pasajı korunsun. Meslek/görev açıklaması erken kalsın; miras ve görevlilerin rolü tek blok olmasın. Deniz kapısında mühür olmayışı ve pompa erişimine Cihan'ın tepkisini mesleğine uygun gerekçelendir. İlaç kutusu kancasına kadar gereksiz liste ve aforizmaları azalt. “Çağrıları açmadım” ifadesini cevapsız arama bağlamına uygun düzelt.
2. **Kilitli Konsol:** Dolap/pikap/mikrofon mekânsal anlatımını sadeleştir; 14 cm farkın gizli bölmeye işaret etmesinin gerekçesini güçlendir. İlk satır sonunda nokta varken “Satırın sonuna nokta koymadım” deniyor; birini düzelt. Babanın işaretinin duygusal ağırlığı korunsun.
3. **Cihazın Sesi:** Leyla'nın bütün geçmişini tek karşılaşmaya yığma. Kaset incelemesindeki görevlendirme/uzmanlık doğrulansın. “Siz sayıyorsunuz, ben bakıyorum” ve babasının sesini tanıması korunsun. Tablonun 90 yıldır yalıda olması Bölüm 5'te 1930'lar alımıyla gerekçeleniyorsa hata sayma.
4. **Evdeki Sandık:** Anne-oğul mahremiyeti ve diş kutusu diyalogu korunsun. Fikriye'nin tam zamanında perde bilgisi, gizli dip tekrarı ve askerin elden cebe geçişini denetle. “Her işe bir ikinci çekmece koyacaksın” sözü başlığı zorla açıklamasın.
5. **İtiraz ve Tehdit:** Dilekçenin ağır açılışını kısalt veya anlaşılır kıl. Feridun'un araba/kıyafet/bakış klişelerini kontrol et. “Bana evi gezdirmesini istemişti” özne-nesne hatasını ve “Babamın memleketi” sonrası “Neden ‘babam’ demediğimi” uyuşmazlığını düzelt.
6. **Gizli Atölye:** Alet, yarım paravan ve Remzi'nin davranışları güçlü. Sıva, kireç, kayıp alet ve Nermin'in sözleri aynı sonucu fazla erken işaret ediyor mu denetle. Alet sandığının 32 yıldır yerinde olduğuna dair kesin bilginin dayanağını göster veya tahmin olarak anlat.
7. **Geçmişin Parçaları:** Çocuk Cihan'ın mektubu ve fotoğrafları yakması korunsun. Hatice karşılaşması ve mülakat anısının tam zamanında hatırlanması gerekçelendirilsin. “İlk yıl para gelmedi” ile Ocak 1995 ödemeleri arasındaki fark tanığın sınırlı bilgisi mi, hata mı netleşsin.
8. **Kayıp Tablo ve Sahtecilik:** Teknik açıklamaların temposu yüksek öncelik; UV, pigment, şasi/çivi yöntemleri kaynakla doğrulansın, sonuçlar kesinlik düzeyine uygun verilsin. Leyla'nın mesleki bedeli somut kalsın, geçmişi parçalara dağıtılabilir; “Ben hayatım boyunca neyi bildiğimi söylemekten korkarsam...” gibi aforizmaları doğallaştır.
9. **Resmî Yalanın Çöküşü:** Cihan'ın annesinin evine girmesinin ahlaki ağırlığı ve kapanış korunmalı. Hukuk bürosu ödeme dekontları Almanya'ya gitmediğini tek başına kanıtlamaz; “babamın hiç gitmediğini gösteren” gibi kesin çıkarımı düzelt. e-Devlet/nüfus, konsolosluk ve banka kayıtlarının neyi gösterip göstermediğini açık tut.
10. **Sessizlik Anlaşması:** Güçlü bölüm, asgari müdahale. Anne kendisini fazla kusursuz psikolojik cümlelerle açıklamasın. “Çünkü borçlulardan biri sandım” bağlamda Tahsin'in alacaklıları kastediliyorsa düzelt. Anahtar ve tırnak sahnesini koru.
11. **Kayıtların Devamı:** İkinci gizli kaset ve konuşmaların her açığı kapatması fazla elverişli; keşfin nedenselliği, konuşmanın gerçekçiliği, kasetin hiç dinlenmediğinin teknik dayanağı kontrol edilsin. Tahsin'in pazarlığı ve Cihan'ın kural ihlali korunsun.
12. **Kuşatma:** Dosyadan alınma, bilirkişilikten alınma/listeden çıkarılma ayrımı, disiplin süreci ve belge kopyalama sonuçları araştırılsın. Daktilo tesadüfünü ve 90 cm fark için makul teknik dayanağı denetle. Kendi adına imza sahnesini koru.
13. **Doksan Santim:** Duvardaki keşifte sürprizden ziyade bekleyiş, dışarıda kalma ve duygusal ağırlık. Arama, adli tıp, tescilli yapı ve zamanaşımı konuşmaları kaynağa dayanmalı. Gülay'ın dosyadan alınan Cihan'a bilgi vermesinin sınırları ve bedeli anlaşılır olsun.
14. **Karne Hediyesi:** Delil listesi, cüzdandaki çocuk fotoğrafı, anne ve defne sahnesini koru. Cuma/çarşamba geçişini açıklaştır. Paravan çekmecesi ve nesne keşiflerinin fazlalığını değerlendir.
15. **Kireç Kokusu:** Nermin'in mektubunu gizlemesinin inandırıcılığı kritik. Çelişkili tanıklıklar korunmalı; kesin görülmemiş olayı kesin bilgiye dönüştürme. Remzi'nin “Ben duvarı ördüm” sözü güçlü.
16. **Kapı Aralığı:** Gülay/Leyla'nın bağımsız seçimleri korunsun. Feridun'la kantindeki karşılaşmayı ve bütün sorulara düzenli yanıt verilmesini doğallaştır. Bazı yan ayrıntılar cevapsız kalabilir. Çay kapanışını diğerleriyle karşılaştır.
17. **Anneyle Hesaplaşma:** Romanın duygusal zirvesi; koruma önceliği. “Ben o başkasını tanımıyorum. Seni tanıyorum.” gibi karaktere uygun ifadeler kalsın. “Bilmek kolay... Bilmemek her gün yeniden yapılır” gibi tez cümlelerini doğal konuşma açısından değerlendir. Uzlaşmayı zorlamadan anne-oğul ilişkisinin karmaşıklığını koru.
18. **Misafir:** Leyla'nın babasına ilişkin sahne değerli; Cihan'ın ailesine kusursuz tematik ayna gibi görünmesin. Disiplin sonucu ve vasiyetname işlemleri gerçekçi olsun. Yeni yan olayla uzatma; gerektiğinde sonuçların duygusal ağırlığına alan aç.
19. **Resmî Envanterin Sonu:** DNA, tayin, defin ve nesne iadelerinin art arda proje kapanışına dönüşmesini önle. Gerekli sonuçları doğal biçimde ver; bütün yan karakterleri eksiksiz kapatmak zorunda değilsin. 20 ile çift kapanış hissini azalt.
20. **Emanetin İadesi:** Saymamak, kusurlu asker ve son çay sahnesi korunmaya değer. Defne, perde, paravan, mektup, yeni defter gibi tüm motifleri aynı anda bağlama. Leyla'nın İsviçre ve babasının bakımı, Müzeyyen'in bu süreçteki rolü pratik açıdan gerekçelendirilsin. Sonu açıklayan ek ahlaki ders veya son dakika dramatik olay ekleme.

### 8. Hukuki, tarihsel, teknik gerçeklik — dış kaynak araştırması zorunlu

V2 hukuk raporu dış araştırmanın yapılmadığını açıkça söylüyor. Bunu V3'te “kurgu sadeleştirmesi” diyerek geçiştirme. Mevcut `/research` skill ve izinli kaynak erişimiyle **genel, anonimleştirilmiş konu sorguları** yap. Roman metni, karakter isimleri, özel depo bilgisi veya olay örgüsü dışarı gönderilmeyecek. Erişim yoksa engeli dürüstçe bildir; uydurma kaynak, madde, karar veya uzman görüşü üretme. Birincil kaynaklar (Mevzuat Bilgi Sistemi, Resmî Gazete, Adalet Bakanlığı, ilgili kurumsal teknik kılavuzlar) ve gerektiğinde güvenilir akademik kaynaklar. Her başlık için URL, belge/madde, tarih, hangi yargı ve hangi döneme ait olduğu, çıkarım, kesinlik, metne etkisi ve uzman gereksinimi kaydedilsin.

Öncelikler: TMK tereke koruma/mühürleme/defter/temsilci ve mirasçısız Hazine; 1998 mühür, dava bittiğinde 2019–2026 fiilen kalması; kâtibin yetkileri, keşif/heyet ve Millî Emlak/muhtar rolü; yabancı ülkede ölen kişinin Türkiye taşınmazı ve vasiyetnamesi (yetki/uygulanacak hukuk); bilirkişinin uzmanlık, görevlendirme, azil ve liste süreçleri; disiplin mercii, çıkar çatışması, uyarma, tayin; ses kaydı, telefon ve delil muhafazası; tescilli yapıda arama ve duvar açılması; 1994 olayında eski/yeni ceza kanunu, lehe kanun, kesilme/durma ve zamanaşımı ayrımları; 2026 bağımsız belge yok etme fiili ve temsilcinin statüsü; KYOK ve itiraz, Adli Tıp/DNA/kalmış eşya iadeleri; 1990'lar banka ve iletişim, kayıt erişimleri; kaset muhafaza ve ses aktarımı; restorasyon ve pigment/UV analizlerinin neyi kanıtlayabildiği; yapısal ölçüm ve kalıntıların koşulları. Kesin tıbbi/hukuki neticeyi araştırmadan anlatıcıya söyletme. Gerçek uzman okuması yapılmamıştır; yayın öncesi kalan riskleri listele. Hukuki sonuç değişirse ana olay örgüsünü koruyan en küçük savunulabilir çözümü seç.

### 9. Onaylı yayın kimliği (kullanıcı tercihleri)

**Kitap adı: İkinci Çekmece. Yazar adı: Durmuş Ali Dal. Tür: Roman; edebî gizem ve psikolojik aile dramı. Boyut: 13,5 × 21 cm.** İsim ve yazar adını tekrar seçmeye çalışma. Kullanıcı onaylı ithaf ve biyografiyi aynen kullan. ISBN, yayınevi, baskı tarihi ve kesin telif statüsü uydurulmayacak. AI destekli üretimin kapsamını yayınevi başvuru ve yayın sürecinde doğru, şeffaf biçimde beyan etmeye hazır ol; geçici iç künyede AI beyanı ve sahte telif iddiası bulunmayacak. Zorunlu hukuki/platform/yayınevi beyanları saklanmayacak. Gerçek telif haklarının kapsamı uzman değerlendirmesine bağlıdır.

**İthaf (aynen):**

Ailelerinin hikâyesini bildiğini sanan herkese.

**Onaylı yazar biyografisi (aynen):**

1998 yılında Ankara'da doğan Durmuş Ali Dal, küçük yaşlardan itibaren kitaplara ve hikâyelere ilgi duydu.

İnsanların anlattıkları kadar anlatmadıklarıyla da kim olduklarına, geçmişin bugünkü hayatımızı nasıl şekillendirdiğine ve en yakınımızdaki insanların bile bizden sakladığı dünyalar olabileceğine odaklanıyor.

İlk romanı *İkinci Çekmece*'de hafızanın, aile bağlarının ve yıllarca saklanan gerçeklerin izini sürüyor. Okuru yalnızca bir hikâyeye değil, kendi geçmişine ve hatıralarına da yeniden bakmaya davet ediyor.

Ankara'da yaşayan Dal, insan ruhunun gözden kaçan ayrıntılarını merkeze alan hikâyelerle edebiyat dünyasına ilk adımını atıyor.

**Onaylı arka kapak yazısı (aynen; V3 ile çelişirse önce raporla ve asgari düzelt):**

Cihan Soydan'ın işi, ölülerin geride bıraktıklarını saymaktır.

Yirmi sekiz yıldır mühürlü duran bir Boğaz yalısında görevlendirildiğinde, eski bir dolabın içinde çocukluğundan tanıdığı bir işaret bulur.

O işaret, otuz iki yıl önce Almanya'ya giden babasına aittir.

Babasının neden dönmediğini yıllarca merak eden Cihan, cevapların sandığından çok daha yakınında olduğunu keşfeder.

Üstelik onları saklayan kişi bir yabancı değildir.

**Kapak:** Kullanıcı hafif eskitilmiş koyu petrol yeşili, ceviz, altın/krem tipografili, çekmecede kaset, anahtar, tahta asker ve mektuplar; sağda Boğaz/İstanbul, arka yüzde eski yalı fotoğrafı ve defne yaprakları olan tam kapak taslağını seçti. Yeni kapak üretme. Onaylı kapak örneğindeki eski blurb ve olası yazım hataları nihai değildir; yukarıdaki seçilmiş metinle değiştir, önemli sırrı açığa çıkaran yazıları kaldır. ISBN, barkod ve yayınevi logosu şimdilik olmayacak. Ön kapak, arka kapak, sırt ölçüleri gerçek nihai sayfa sayısı ve matbaa kâğıt/cilt özellikleriyle belirlenecek; veri yoksa baskıya hazır diye sunma.

**İç tasarım:** Kullanıcı `Ikinci_Cekmece_Vintage_Beyaz_Ic_Tasarim.pdf` örneğini onayladı. Beyaz zemin, EB Garamond (Türkçe karakter destekli gerçek fontlar ve gömme; yoksa uygun erişilebilir alternatif ve rapor), klasik çift çerçeveli iç kapak, Roma rakamlarıyla bölüm numarası, italik bölüm başlığı, ölçülü antik süsleme, sayfa üstlerinde kitap/yazar adı, iki yana yaslı metin, doğal paragraf girintisi, sayfa numaraları. Onaylı PDF varsa ondan gerçek ölçüleri ve tipografiyi çıkar, V2'nin Times New Roman mizanpajını aynen kullanma. Krem kâğıt fiziksel baskı için opsiyon; PDF zemini beyaz. Ön sayfalarda kitap adı/yazar/roman, geçici künye, ithaf; kitabın sonunda biyografi. Künyede yayın/telif bilgileri baskı öncesi kesinleşir; sahte ISBN, yayınevi veya mutlak telif iddiası yok. “İ”, “Ç”, “ğ”, “ş”, “ı”, “ö”, “ü” karakterlerinin hem normal hem kalın/italik biçimlerde render ve metin çıkarımıyla doğru olduğunu kontrol et. V2 örneğinde kutucuk karakter sorunu yaşandı; yeniden oluşmamalı.

**Ayraç:** Onaylı çift taraflı 5×18 cm, 350 g karton/mat selefon/yuvarlak köşe önerisi. Ön yüz kitap kapağı, arka yüz yalı fotoğrafı, defne ve “Bazı gerçekler saklanmaz, sadece başka bir çekmeceye kaldırılır.” tanıtım sözü. Bu sözün romandan birebir alıntı olduğu doğrulanmadıkça roman alıntısı diye etiketleme; tanıtım sloganı olarak kullan. 3D maketlerde üretilen farklı kapak ve uydurma sayfa metinleri kanonik değildir; pazarlama görsellerinde bunları kullanma.

### 9.1. Zorunlu dosya eşleştirmesi ve kaynak önceliği

Kullanıcı `IKINCI_CEKMECE_V3_01_ANA_PAKET.zip` arşivini ve bu güncel master promptu teslim eder. `IKINCI_CEKMECE_V3_02_ARSIV.zip` ve `IKINCI_CEKMECE_V3_03_ARSIV.zip` isteğe bağlı eski tasarım arşivleridir. Her ZIP bağımsız açılır; varsa üç arşivin içeriğini klasör yapısını koruyarak aynı referans kökünde birleştir. İkinci ve üçüncü paketler yoksa bu bir engel veya onaylı referans eksiği değildir; eski alternatifleri incelemek ya da yeniden üretmek gerekmez. Ana arşiv açıldığında `00_BASLA/README.md` ve `00_BASLA/DOSYA_ENVANTERI.md` dosyalarını oku. Arşivdeki hiçbir betiği otomatik çalıştırma. Dosyaları gerekirse özel V3 dalında `referanslar/chatgpt_v3/` altında muhafaza et; mevcut roman veya V2 dosyalarının üstüne yazma. Aynı dosyayı tekrar tekrar kopyalama. Arşiv ve çalışma dizinindeki yolları tespit et, eksik dosyaları raporla.

| Arşiv içindeki yol | Kullanım |
|---|---|
| `01_ONAYLI_TASARIM/01_TAM_KAPAK.png` | Tek geçerli tam kapak görsel referansı; hafif eskitilmiş sürüm |
| `01_ONAYLI_TASARIM/02_ON_KAPAK.png` | Kullanıcının seçtiği çekmeceli ön kapak referansı |
| `01_ONAYLI_TASARIM/03_VINTAGE_BEYAZ_IC_TASARIM.pdf` | Onaylı 26 sayfalık iç tasarım örneği; metni değil mizanpajı esas al |
| `01_ONAYLI_TASARIM/04_CIFT_TARAFLI_AYRAC.png` | Tek ayracın ön ve arka yüzü; baskı değil konsept |
| `02_ONAYLI_METINLER/` | İthaf, biyografi, arka kapak ve geçici künye; düzenlenebilir UTF-8 metinler |
| `03_TANITIM_V2/` | 11 tanıtım görseli, paylaşım metni, fragman senaryosu, ön izleme; V3 ile doğrulanacak taslaklar |
| `04_EDITORYAL_KAYIT/` | İlk proje aktarımı, kullanıcı kararları, V3 öncelikleri ve henüz yapılmamış işler |
| `90_ARSIV_KULLANMA/` | Reddedilmiş/alternatif tasarımlar ve hatalı 3D maketler; sadece geçmiş kayıt, nihai çıktı için kullanma |

**Öncelik:** Güncel master prompt ve `02_ONAYLI_METINLER/` > onaylı görsel referanslar > V2 tanıtım taslakları > eski arşivler. Kapak resmindeki eski yazı, slogan, olay örgüsünü açığa çıkaran blurb ve varsa hatalı karakterler metinsel otorite değildir. Onaylı kısa arka kapak yazısını gerçek düzenlenebilir tipografiyle yerleştir. Sadece onaylı görsel kimliği kullan; yanlış kapağı ve uydurma sayfa metni bulunan 3D maketleri kullanma. Kullanıcı yeni tasarım veya yeni biyografi istememektedir. 3D maketler yeniden gerekirse gerçek onaylı görsellerin geometrik yerleştirilmesiyle üret; mümkün değilse yapılmadığını raporla.

Tanıtım kartlarındaki alıntıları, karakter açıklamalarını ve fragman metnini V3 ile karşılaştır; değişen alıntıları birebir yeni metinle güncelle veya kullanımdan kaldır. Tanıtım sloganını roman alıntısı diye gösterme. Kapak görseli raster konsepttir: gerçek çözünürlük, sırt kalınlığı ve matbaa bilgileri yetersizse baskıya hazır olduğunu söyleme. V3 metni tamamlandığında ayrı okuma PDF'si, EPUB ön kapağı ve mümkünse onaylı kapak kimliğiyle görsel ön izlemeler üret. Nihai yayınevi ve ISBN bilinmediği için uydurma. Onaylı iç tasarım PDF'sindeki mevcut örnek metni kopyalamak yerine V3 metnini aynı mizanpaja dök.

Arşiv yüklenmemişse erişilebilen kaynaklarla roman editörlüğüne devam et; eksik görsel uyumu ve teslimleri açıkça raporla. Harici yayım veya üçüncü tarafa aktarım yapma.


### 10. İş akışı ve teslim

İlk fazda arşiv envanterini doğrula ve `editor/v3/REFERANS_DOSYA_KONTROLU.md` oluştur: bulunan dosya, seçilen kaynak, kullanılmayan alternatif, nihai çıktı eşleşmesi ve açık eksikler. Son raporda ayrı yayın tasarımı kontrol tablosu bulunmalı. Onaylı metinlerin ve görsellerin korunması V3 teslim koşuludur; erişim yoksa eksikliği dürüstçe kaydet.

A. Güvenli başlangıç, V2 metni ve ölçümleri doğrulama, 20 bölüm tam okuma, önceliklendirilmiş bulgu kaydı.
B. Bölüm 1/17 örnek karşılaştırması, gerekli hukuk/teknik araştırması ve kurgu nedenselliği. Yapısal riskleri dil düzeltmesinden önce çöz.
C. Hedefli sahne ve diyalog revizyonu, tüm metne bir kapsamlı Türkçe doğallık/redaksiyon geçişi. Güçlü pasajları ve özgün üslubu koru. Bölüm numaraları değişirse eşleştirme tablosu tut. Her değişiklikten sonra etkilenen sürekliliği güncelle.
D. Ön bilgisiz okur simülasyonu (yalnızca sırayla roman metni, ilk üç bölüm özellikle) ve bağımsız son kalite kontrolü. Gerçek insan okur değildir. Somut, doğrulanmış bulgular için bir hedefli son düzeltme; sonsuz döngü yok.
E. Teslim dosyalarını üret ve test et. `teslim/IKINCI_CEKMECE_V3.md`, `.docx`, `.pdf`, `.epub`; editöre uygun düzenlenebilir DOCX, onaylı iç tasarımlı okuma PDF'si, geçerli EPUB. Bölüm dosyası–birleşik MD–DOCX–PDF–EPUB metin uyumu, başlıklar, sayfa boyutu, font gömme, taşma, dul/yetim satır, satır sonu, imla, numaralar ve sayfa görüntüleri denetlensin. PDF'deki tüm sayfaları render et; örnek kontrolüyle sınırlı kalırsan kapsamı yaz. Yayınevi dosyası için sade manuskript formatı gerekiyorsa ayrıca üret. V2 teslim betikleri V2'yi ezmemeli; V3 adlandırması ve çıktı yollarını kontrol et.
F. `teslim/ARKA_KAPAK_V3.md`, `SINOPSIS_V3.md` (final dahil, yayınevi için), `YAYINEVI_SUNUMU_V3.md`, kısa başvuru mektubu taslağı, `YAZAR_HAKKINDA.md`, `ITHAF.md`, `KUNYE_TASLAK.md`, `pazarlama/` altında güncel tanıtım metinleri, kapak ve ayraç brief'i, beta okur formu (ilk üç bölüm ve tüm roman için ayrı; sıkılma/karışıklık noktaları, karakter, duygu, merak, tavsiye, serbest yorum; yönlendirici sorulardan kaçın), 30 saniye fragman senaryosu. Önceki tanıtım görsellerindeki roman alıntılarını V3 metniyle birebir doğrula, değiştiyse işaretle/güncelle. Yayıncıya göndermeden hazırla. Sahte okur yorumu, ödül, satış, gerçek baskı veya kabul iddiası yok. Gerçek beta okur, insan editör, hukukçu/restoratör ve intihal kontrolü henüz yapılmamıştır; yapılmış gibi raporlama.
G. `teslim/V3_FINAL_RAPORU.md`: V2/V3 ölçümleri, bölüm bazında anlamlı değişiklikler ve önce/sonra örnekleri, korunmuş güçlü pasajlar, reddedilen değişiklikler, kaynaklı doğrulamalar, çözülemeyen hususlar, teknik teslim testleri ve gerçek uzman/okur gereksinimleri. Nesnel olmayan kalite puanını garanti gibi kullanma; yüksek puan zorunluluğu yok. Her önemli iddia metinsel kanıtla desteklensin.

### 11. Son kalite kapısı ve durma şartı

V3'ü ancak şu koşullar doğrulandıysa `V3_COMPLETED` (editoryal teslim, yayın onayı değil) olarak işaretle: V1/V2 korunmuş; 20 bölüm gerçekten okunmuş; somut dil/mantık hataları kontrol edilmiş; gerekçeli doğallık ve nedensellik revizyonu uygulanmış; anlatıcı sesi ve güçlü aile sahneleri korunmuş; hukuk/teknik araştırması yapılmış veya erişilemeyen konular ve etkileri açıkça kaydedilmiş; kronoloji ve karakter/nesne bilgisi güncel; okurun temel bağlamı açık; finaldeki aşırı kapanışlar denetlenmiş; dört teslim formatı gerçekten üretilmiş ve test edilmiş; onaylı yayın metinleri ve tasarım referansları korunmuş; kalan insan denetimleri açıkça listelenmiş. Kritik araştırma/teslim engeli varsa `BLOCKED` veya `PARTIAL` olarak belirt, diğer mümkün işleri tamamla. V3 tamamlanması kitabın insan editörlüğünden veya gerçek okur testinden geçtiği anlamına gelmez. Yayın kararı kullanıcıya aittir.

Şimdi çalışmayı başlat. Sadece plan sunup durma: Git ve V2 tabanını doğrula, yeni dalı korumalı biçimde aç, V3 görev sistemini kur, tam okuma ve kaynaklı denetime başla, ardından planı uygula. Kullanım kotası ve yetkiler dahilinde otonom ilerle. Öncelik hızlı teslim değil, metni gerçekten daha iyi yapan, doğrulanabilir ve ölçülü editörlüktür.
