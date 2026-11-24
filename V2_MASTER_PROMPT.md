EMANET GÖLGE / İKİNCİ ÇEKMECE — V2 PROFESYONEL ROMAN REVİZYONU

1. GÖREV VE YETKİLENDİRME

Mevcut özel GitHub deposunda tamamlanmış olan Emanet Gölge V1 romanını profesyonel, kapsamlı ve otonom bir V2 revizyonundan geçir.

Bu görev yeni bir roman yazma görevi değildir. Mevcut romanın güçlü edebî kimliğini koruyarak zayıflıklarını gidermek, karakterlerini derinleştirmek, okur deneyimini iyileştirmek ve daha nitelikli bir yayın adayı oluşturmaktır.

Bağımsız bir edebiyat editörü, gelişim editörü, Türkçe dil editörü, kurgu denetçisi ve roman yazarı sorumluluğuyla çalış.

Kullanıcıdan bölüm onayı, devam komutu veya sıradan yaratıcı kararlar için ara onay isteme. Gerekli kararları metinsel kanıtlarla ver ve kaydet.

Zaman sınırı yoktur. Kalite, hızdan önce gelir. Ancak sonsuz revizyon döngüsüne girme.

Bu talimat, eski MASTER_PROMPT.md içindeki V1 üretim hedeflerinden, sabit bölüm sayısından, eski çalışma dalından ve COMPLETED durumundan kaynaklanan çelişkilerde V2 için önceliklidir. Mevcut güvenlik ve gizlilik kurallarını koru.

2. V1 SÜRÜMÜNÜ KORUMA

* Git durumunu, mevcut dalı ve son commit'i doğrula.
* V1'in tamamlanmış commit'i olarak kayıtlarda bulunan ec5a70d değerini Git üzerinden kontrol et.
* Doğrulanmış V1 commit'ini güvenli bir dal veya etiketle koru.
* V2 için tamamlanmış sürümden yeni bir çalışma dalı oluştur.
* Ortamın dal adlandırma ve push kısıtlarına uy.
* V1 dalındaki dosyaları değiştirme.
* Force push, geçmiş silme veya riskli reset kullanma.
* Mevcut skill ve plugin altyapısını yeniden kurma.
* Yeni çalışma dalını ve V2 önceliklerini CLAUDE.md içinde güncelle.
* Eski V1 durum ve kalite raporlarını sürüm geçmişinde koru.

3. V2 GÖREV SİSTEMİ

Aşağıdaki V2 belgelerini oluştur:

* V2_MASTER_PROMPT.md
* V2_YAZIM_DURUMU.md
* V2_GOREV_LISTESI.md
* V2_KARAR_GUNLUGU.md
* editor/v2/V2_BASLANGIC_DENETIMI.md
* editor/v2/V2_REVIZYON_PLANI.md
* editor/v2/V2_BOLUM_DEGISIKLIKLERI.md
* editor/v2/V2_METIN_ANALIZI.md
* editor/v2/V2_SUREKLILIK_DENETIMI.md
* editor/v2/V2_HUKUKI_GERCEKLIK.md
* editor/v2/V2_OKUR_PERSPEKTIFI.md
* editor/v2/V2_NIHAI_KALITE_RAPORU.md
* teslim/V2_FINAL_RAPORU.md

Her yeni oturumda V2 durum ve görev dosyalarını okuyarak son tamamlanmamış görevden devam et.

Her tamamlanan görevden sonra durum dosyalarını ve ilgili süreklilik kayıtlarını güncelle; anlamlı commit oluştur ve izin verilen çalışma dalına push yap.

V1'in COMPLETED durumunu V2'nin tamamlanmış olduğu şeklinde yorumlama.

4. BAŞLANGIÇ DENETİMİ

Romanın kanonik kaynağı mevcut V1 teslim/EMANET_GOLGE.md metni ve onunla uyumlu bölüm dosyalarıdır.

MASTER_PROMPT.md, CLAUDE.md, ROMAN_WORKFLOW.md, KARAR_GUNLUGU.md, YAZIM_DURUMU.md, teslim/FINAL_RAPORU.md ve ilgili plan, süreklilik, editörlük, pazarlama belgelerini incele.

V1 roman metninin tamamını oku. Yalnızca özetlere veya önceki editör raporlarına dayanma. Bağlam sınırları nedeniyle bölümler hâlinde çalışabilirsin; bütün bölümlerin gerçekten okunduğunu durum dosyasına kaydet.

Önceki yapay zekâ puanlarını objektif gerçekler olarak kabul etme.

Her bölüm için şunları belirle:

* Bölümün dramatik işlevi.
* Güçlü sahneleri.
* Zayıf veya eksik sahneleri.
* Okurun sahip olduğu bilgiler.
* Karakterlerin sahip olduğu bilgiler.
* Okurun anlayabilmesi için ihtiyaç duyduğu ancak henüz verilmemiş bilgiler.
* Bilinçli olarak saklanan gizem unsurları.
* Duygusal ve dramatik değişim.
* Tempo ve dil sorunları.
* Somut revizyon önerileri.

Bu değerlendirmeden sonra revizyon planını oluştur ve doğrudan uygulamaya geç.

5. DOĞRULANMIŞ V1 BULGULARI

ChatGPT tarafından gerçekleştirilen ön editörlük incelemesinde aşağıdaki bulgular tespit edilmiştir. Bunları kendi tam metin denetiminle doğrula ve gerekçeli biçimde uygula.

V1 proje kayıtlarındaki kelime sayısı 34.121'dir. Noktalama işaretlerinden oluşan bağımsız parçaları ve başlıkları dışlayan alternatif sayım 34.063 kelime vermektedir. V2 öncesi ve sonrasında aynı sayım yöntemini kullan.

V1 nihai Markdown metnindeki ifade sıklıkları:

* sonra: 317
* bir şey: 207
* belki: 80
* bir süre: 63
* bilmiyorum: 50
* bir an: 22
* defterime yazdım: 12

Bunları mekanik azaltma hedeflerine dönüştürme.

"Sonra" ile art arda bağlanan eylemler, belirsiz "bir şey" kullanımları, gereksiz bekleme ifadeleri, benzer cümle yapıları ve tekrar eden fiziksel tepkiler özellikle incelenmelidir.

"Bilmiyorum" romanın temel temasıyla bağlantılıdır. Tematik açıdan gerekli kullanımlar korunmalıdır.

Bölüm 1'de şu pasajı incele:

Eski sevgilim Ebru, ilk kez geldiğinde, "Burada biri mi öldü?" diye sormuştu. Gülerek sormuştu. Gülmeme o zaman bir anlam veremedim.

Bağlamda gülen kişi Ebru olduğu için "Gülmeme" ifadesinin "Gülmesine" olması gerekmektedir; tam bağlamı doğrula ve düzelt.

Benzer kişi eki, özne, nesne, zaman kipi ve anlam uyuşmazlıklarını romanın tamamında araştır.

6. KANONİK BİLGİLERİ TEMİZLE

Mevcut proje hafızası ile metin arasında eski revizyonlardan kalmış çelişkiler bulunmaktadır.

Özellikle:

1. Yalı 1998'de mühürlendiyse Kasım 2026'da 28 yıldır mühürlüdür. Tahsin'in kayboluşunun üzerinden 32 yıl geçmiştir. Bu iki süreyi birbirine karıştırma. Arka kapak ve pazarlama belgelerini kontrol et.
2. Köln mektubunun tarihini kontrol et. NESNE_TAKIBI.md içindeki Mart 2002 bilgisi, düzeltilmiş kronolojideki Temmuz–Ağustos 2002 bilgisiyle uyuşmamaktadır.
3. Nuri'nin karakola gitme tarihini doğrula. ZAMAN_CIZELGESI.md içindeki G-09 ve G-10b kayıtlarında farklı tarihler bulunmaktadır. Birden fazla ziyaret kastediliyorsa açıklaştır; aksi hâlde düzelt.
4. Feridun'un 2026'da belge aldırıp yok etmesi olayında eski "mühür bozma" nitelemesi ile güncel mantık denetimi arasında uyuşmazlık bulunmaktadır. Hukuki nitelemeyi ayrıca doğrula.
5. İpucu tablosundaki ilk görünüş ve karşılık bölümlerini gerçek metinle karşılaştır.
6. NESNE_TAKIBI.md dosyasındaki bütün önemli nesnelerin son konumlarını güncelle.
7. Ana anlatıdaki tarihler, hafta günleri, yaşlar ve zaman atlamalarını yeniden hesapla.

Kanonik kayıtları temizlemeden büyük yapısal değişikliklere başlama.

7. KORUNMASI GEREKEN EDEBÎ KİMLİK

Roman birinci tekil şahıs anlatımıyla Cihan Soydan'ın bakış açısından anlatılmalıdır.

Cihan'ın gözlemci, ölçülü, düzen odaklı ve nesneler üzerinden düşünen anlatıcı sesi korunmalıdır.

Özellikle şu güçlü unsurları değerlendirerek koru:

* "Köpek bana değil, elimdeki makasa havladı." açılışı.
* Ölüye ait koltuğun hâlâ onun biçimini taşıması pasajı.
* Cihan'ın nesneleri sayma ve kaydetme alışkanlığı.
* Müzeyyen'in dikiş makinesi ve gündelik davranışları.
* Remzi'nin dolu çay bardağına yeniden çay koyması.
* Bölüm 9'un anneyle karşılaşma sahnesi.
* Bölüm 10'daki anahtar ve kırılan tırnak.
* Bölüm 12'de Cihan'ın kendi adına imzaladığı dilekçe.
* Yüzü oyulmamış tahta asker.
* Bölüm 15'te kişilerin sorumluluğunu basit fiillere ayırma çabasının başarısız olması.
* Bölüm 16'daki gerçek anne-oğul çatışması.
* Finalde Cihan'ın eşyalarını artık saymaması.

Bunları dokunulmaz cümleler olarak değil, işlevi güçlü anlatı parçaları olarak kabul et.

Daha iyi bir edebî gerekçe varsa değiştirilebilirler. Ancak sırf revizyon yapmış olmak için başarılı pasajları yeniden yazma.

8. ZORUNLU OKUR PERSPEKTİFİ VE BAĞLAM DENETİMİ

Bu bölüm, gerçek bir ilk okuma sırasında kullanıcının doğrudan fark ettiği bir anlatım problemine dayanmaktadır ve V2'nin kritik önceliklerinden biridir.

8.1. Tespit edilen açılış sorunu

Kullanıcı romanın ilk sayfasını okuduğunda anlatıcının ne iş yaptığını, neden yalıya geldiğini ve yalının neden mühürlü olduğunu anlayamadığını belirtmiştir.

İlk sayfada köpek, makas, bekçi, hava durumu, kapının yapısı, anlatıcının çalışma alışkanlıkları ve Millî Emlak görevlisi hakkında bilgi verilmesine rağmen sahnenin temel amacı yeterince açık değildir.

Romanı yazan kişi olay örgüsünün tamamını bildiği için bu eksikliği fark etmeyebilir. Ancak okur henüz hiçbir şey bilmemektedir.

Bu durum, anlatıcının kimliği ve sahnenin amacı gibi temel bilgilerin gizem unsurlarıyla karıştırıldığını göstermektedir.

8.2. Gizem ile kafa karışıklığını birbirinden ayır

Okurun şu soruları sorması istenmektedir:

* Bu yalıda geçmişte ne yaşandı?
* Yıllardır mühürlü olan eve yakın zamanda biri nasıl girmiş olabilir?
* Bekçi bir şeyler mi saklıyor?
* Yalı ile Cihan'ın geçmişi arasında nasıl bir bağlantı var?

Ancak okurun şu soruların cevaplarını gereksiz yere beklemesi istenmemektedir:

* Anlatıcı kim?
* Ne iş yapıyor?
* Burada ne yapıyor?
* Bu insanlar neden bir araya gelmiş?
* Neden kapılar mühürlü?
* Şu anda gerçekleşen olayın amacı ne?

İlk grup anlatısal merak yaratır. İkinci grup, bağlam zamanında verilmediğinde kafa karışıklığına neden olur.

Gizem yaratmak adına temel bağlamı geciktirme.

8.3. Birinci bölümün açılışını yeniden yapılandır

Güçlü açılış cümlesini korumayı önceliklendir:

"Köpek bana değil, elimdeki makasa havladı."

İlk birkaç paragraf içinde doğal biçimde şu bilgileri kur:

* Anlatıcının mahkeme kâtibi olduğu.
* Yalıya resmî bir görev için geldiği.
* Görevinin yalının açılması ve eşyaların kayıt altına alınmasıyla ilişkili olduğu.
* Yalının uzun yıllardır mühürlü bulunduğu.
* Gerçekleştirdiği işlemlerin neden gerekli olduğu.

İlk sahnenin doğal akışı içerisinde, olayın hukuki gerçekliğini doğrulayarak şu bilgileri de anlaşılır hâle getir:

* Yalının kime ait olduğu.
* Neden mühürlendiği.
* Neden şimdi açıldığı.
* Millî Emlak görevlisinin, bekçinin ve diğer kişilerin hangi sıfatla orada bulunduğu.

Cihan'ın adını doğal bir diyalog, hitap veya mesleki işlem aracılığıyla uygun bir noktada ver.

Bu bilgileri tek bir uzun açıklama paragrafına yığma. Romanı tutanağa veya hukuk dersine dönüştürme.

Örnek yaklaşım:

Makası çantaya geri koydum. Daha ona sıra gelmemişti. Mahkeme, yirmi sekiz yıldır mühürlü duran bu yalının açılmasını ve içindeki eşyaların kayda geçirilmesini istemişti.

Önce dışarıdan bakmam, kapıları saymam, fotoğraf çekmem, saati yazmam gerekiyordu. On iki yıldır aynı sırayla yapıyordum bunu ve sıra değişirse bir şeyin eksik kalacağına inanıyordum. Belki kalmazdı. Ama denemek istemiyordum.

Bu pasaj yalnızca açıklayıcı bir revizyon örneğidir. Birebir kullanılması zorunlu değildir. Romanın gerçek hukuki ve anlatısal bağlamına göre daha doğal bir çözüm üret.

8.4. Bilgi sıralamasını romanın tamamında denetle

Romanı, arka kapak yazısını, karakter listesini, sinopsisi, master promptu ve olay örgüsü planını hiç okumamış bir okurun gözünden değerlendir.

Okurun yalnızca o ana kadar roman içerisinde verilmiş bilgileri bildiğini varsay.

Her yeni sahne, karakter, mekân ve olay için şu soruları sor:

* Okur nerede olduğunu anlayabiliyor mu?
* Sahnedeki kişilerin kim olduğunu biliyor mu?
* Bu kişilerin neden orada bulunduğunu anlayabiliyor mu?
* Karakterin o andaki amacı anlaşılır mı?
* Bu sahnenin önceki olaylarla ilişkisi kurulabiliyor mu?
* Okurun bilmesi gereken temel bir bilgi gereksiz yere geciktiriliyor mu?
* Anlatıcının bildiği bir bilgi, yalnızca yapay gizem yaratmak için mi okurdan saklanıyor?
* Merak uyandırılması gereken yerde gerçekten merak mı oluşuyor, yoksa kafa karışıklığı mı?

Özellikle yeni karakterlerin tanıtımlarını, mesleki unvanları, akrabalık ilişkilerini, zaman atlamalarını, geçmiş olayları, mekân geçişlerini ve hukuki işlemleri incele.

Okurun romanı anlayabilmek için sürekli önceki sayfalara dönmek veya henüz verilmemiş bilgileri tahmin etmek zorunda kalmasını önle.

Bununla birlikte her belirsizliği ortadan kaldırma. Edebî çağrışımları, bilinçli anlatısal boşlukları, karakterlerin sakladığı gerçekleri ve gizemin gerektirdiği gecikmeleri koru.

8.5. Okur bilgi takibi oluştur

V2_OKUR_PERSPEKTIFI.md dosyasında her bölüm için aşağıdaki bilgileri kaydet:

* Bölüm başında okurun bildikleri.
* Bölüm sırasında verilen yeni temel bilgiler.
* Okurun merak etmesi amaçlanan sorular.
* Henüz bilinmemesi gereken gerçekler.
* Gereksiz kafa karışıklığı oluşturabilecek noktalar.
* Uygulanan düzeltmeler.

Yazarın veya yapay zekânın bildiklerini okurun da bildiğini varsayma.

8.6. Bağımsız ilk okuma simülasyonu

Yapısal ve dil revizyonları tamamlandıktan sonra mümkünse bağımsız okur deneyimi ajanına yalnızca roman metnini ver.

Master promptu, olay örgüsü planını, karakter dosyalarını, sinopsisi veya önceki kalite raporlarını başlangıçta verme.

Ajanın özellikle ilk üç bölümü sıralı biçimde incelemesini sağla.

Her bölümde yalnızca o ana kadar okuduğu metne dayanarak olayları anlayıp anlamadığını, neyi merak ettiğini ve hangi noktalarda kafa karışıklığı yaşadığını raporlamasını iste.

Bu işlem gerçek beta okur testinin yerine geçmez. Yalnızca yazarın ön bilgisinden kaynaklanan kör noktaları azaltmak için yapılan bir yapay zekâ denetimidir.

Bu denetimi mevcut bağımsız ajan incelemelerinden biriyle birleştir. Gereksiz ek ajan kullanımına yol açma.

9. ANA YAPISAL REVİZYON

Romanın kimliği edebî gizem, psikolojik aile dramı ve toplumsal romandır. Hızlı aksiyonlu bir polisiyeye dönüştürme.

Babanın öldüğünün erken tahmin edilebilmesi sorununu değerlendir. Ölüm ihtimalini tahmin eden okurun da okumaya devam etmek istemesini sağla.

Ana merakı şu sorularla derinleştir:

* Tahsin gerçekte nasıl bir insandı?
* Kendi seçimlerinin yaşanan olaylarda payı var mıydı?
* Müzeyyen ne biliyordu?
* Hangi gerçeği bilmemeyi seçti?
* Feridun'un Cihan'a yaptığı yardımların anlamı nedir?
* Cihan'ın bugünkü hayatı ne ölçüde geçmişteki örtbasın sonucudur?

Adil ipucu dağılımını koru. Okura haksız bilgi saklama, yapay ters köşe, sonradan ortaya çıkan kurtarıcı karakter veya gereksiz yanıltıcı ipucu kullanma.

Gizli bölmelerin aşırı kullanımını denetle. Mevcut romanda müzik dolabı, çift dip, dikiş kutusu, gizli atölye, duvar nişi ve paravan çekmecesi gibi birden çok fiziksel keşif bulunmaktadır.

Yeni gizli bölme ve belge keşifleri eklemek yerine insan davranışlarından, çelişkili tanıklıklardan, ahlaki kararlardan ve ilişkilerden doğan sahneler geliştir.

Sınıfsal eşitsizliği anlatıcı nutuklarıyla değil, çalışma koşulları, maddi bağımlılıklar, mesleki ilişkiler ve insanların ödemek zorunda kaldığı bedellerle göster.

10. KARAKTER REVİZYONU

Cihan

Sadece mağdur ve haklı bir kahraman olmasın.

Annesinin evini araştırmasının, çıkar çatışmasını gizlemesinin ve kişisel amaçlarla kuralları ihlal etmesinin gerçek sonuçları olsun.

Öğrendiği gerçeklerin yalnızca geçmişini değil, bugün sahip olduğu mesleki ve kişisel kimliğini de nasıl etkilediğini göster.

Dönüşümü doğrusal olmasın. Hakikati istemekle ondan korkmak arasında kalabilsin.

Müzeyyen

Onu ne kötücül bir anneye ne de bütün yaptıkları haklı görülen bir mağdura dönüştür.

1990'ların ekonomik koşulları, toplumsal baskıları, çocuğunu koruma isteği ve kendi korkuları davranışlarını anlaşılır kılmalı.

Günümüzde de kendisine ait bir hayatı, tercihleri ve çelişkileri olmalı.

Psikolojik mekanizmalarını klinik terimlerle veya fazla açıklayıcı monologlarla anlatma.

Tahsin

Yalnızca sevgi dolu, fedakâr, kusursuz bir kayıp baba olmasın.

Mesleki gururu, korkuları, maddi hedefleri, aile içindeki kusurları ve sahte tablo meselesindeki sorumluluğu incelensin.

Kusurlarını yapay biçimde artırarak yeni bir kötü karakter oluşturma. Mevcut olay örgüsünü derinleştir.

Leyla

Cihan'ın gizemini çözmek için kullanılan bir yardımcı karakter olmaktan çıkar.

Bağımsız mesleki hedefi, kendi hayatındaki yükleri ve Cihan'dan farklı öncelikleri olsun.

Bölüm 8 ve 12'deki mesleki kararlarının sonuçları Bölüm 13–18'de gerçekten hissedilsin.

Cihan'a yardım etmek ile kendi geleceğini korumak arasında seçim yapması gerekebilsin.

Babasıyla ilgili mevcut sahneyi yalnızca Cihan'ın ailesinin tematik aynası olarak kullanma.

Zorunlu romantik ilişki ekleme.

Gülay

Bağımsız bir istek, kişisel kaygı ve küçük fakat gerçek bir çatışma kazandır.

Cihan'ın arkadaşı olmakla mesleki sorumluluklarını yerine getirmek arasında kalabileceği bir durum geliştir.

Bu çatışmayı erken bölümlerde kur ve ilerleyen bölümlerde doğal biçimde sonuçlandır.

Gülay için romanın ana hikâyesinden kopan uzun bir alt olay örgüsü oluşturma.

Feridun

Tek boyutlu kötü adamdan kaçın.

Kendi eylemlerini nasıl gerekçelendirdiği, Cihan'a neden yardım ettiği ve hangi sınırları aşmayı kabul ettiği anlaşılmalı.

Onu haklı çıkarmak zorunda değilsin.

Konuşmalarını kontrollü, hukuki, ölçülü ve kendi çıkarını koruyan bir ritimle farklılaştır.

Remzi

Susmasının maddi ve psikolojik nedenlerini göster.

Varlıklı aile ile çalışanlar arasındaki güç ilişkilerini onun hayatı üzerinden derinleştir.

Tanıklık kararının bedelini koru; yalnızca vicdanını temizleyen bir final verme.

Diğer karakterler

Nuri, Hikmet Bey, Hâkim Ergin ve diğer yan karakterlerin anlatıdaki işlevlerini gözden geçir.

Her birine zorunlu olarak büyük bir karakter yayı oluşturma. Ancak sadece bilgi vermek için sahneye girip çıkmalarını azalt.

11. BÖLÜM BAZINDA REVİZYON TALİMATLARI

Aşağıdaki bölüm numaraları V1 numaralarıdır. Bölüm yapısı değişirse bir V1–V2 eşleştirme tablosu oluştur.

Bölüm 1 — Mühür Sökümü

En yüksek okur deneyimi önceliklerinden biridir.

Güçlü açılışı koru. İlk sayfada Cihan'ın mesleğini, görevini ve sahnenin temel amacını anlaşılır kıl.

Yalının neden mühürlü olduğunu, neden şimdi açıldığını ve diğer görevlilerin rollerini doğal bir bilgi sıralamasıyla açıkla.

Okurun ana gizemi anlayabilmesi için temel bağlamı oluşturduktan sonra atmosferi ve şüpheyi geliştir.

Envanter prosedürünü gereksiz gecikmeye neden olmayacak şekilde düzenle. Yakın tarihli ilaç kutusunun önemini güçlendir. Ebru pasajındaki dil hatasını düzelt.

Bölüm 2 — Kilitli Konsol

Kaset ve gizli bölme keşfinin ritmini iyileştir. Babanın işaretinin psikolojik etkisini derinleştir. Gülay'ın bağımsız çatışmasına doğal hazırlık yap.

Bölüm 3 — Cihazın Sesi

Leyla ile Cihan'ın farklı bakış açılarını koru. Cihan'ın babasının sesini tanımasına rağmen yalan söylemesinin anlamını geliştir. Leyla'nın mesleki ve kişisel hedeflerini kur.

Bölüm 4 — Evdeki Sandık

Dikiş makinesi, çocukluk hafızası ve kapı zinciri motiflerini değerlendirerek koru. Anne-oğul ilişkisinin sırdan bağımsız gündelik yönlerine yer ver. Müzeyyen'in davranışlarını yalnızca gizemin ipuçları hâline getirme.

Bölüm 5 — İtiraz ve Tehdit

Feridun'un müdahalesini daha katmanlı kıl. Uzun dilekçe metninin ritmini kontrol et. Karakterin tehditkâr oluşu kadar görünürde makul gerekçelerini de göster. Yoğurt kâsesi sahnesinin etkisini koru.

Bölüm 6 — Gizli Atölye

Aynı ölüm ihtimalini destekleyen ipuçlarının yoğunluğunu değerlendir. Atölye ve paravanı koru. Remzi'nin davranışlarını geliştir. Tahsin'in mesleki hayatının bilinmeyen yönlerine doğal alan aç.

Bölüm 7 — Geçmişin Parçaları

Çocukluk anılarının hatırlanma biçimini psikolojik olarak inandırıcı kıl. Kusursuz hatırlanan uzun konuşmaları denetle. Köln mektubunun kronolojisini doğrula. Tahsin'in kişiliğini derinleştir.

Bölüm 8 — Kayıp Tablo ve Sahtecilik

Restorasyon ve sanat eseri inceleme ayrıntılarını doğrula. Leyla'nın raporunun mesleki sonuçlarını somutlaştır. Teknik bilgiyi dramatik çatışmayla bütünleştir.

Bölüm 9 — Resmî Yalanın Çöküşü

Annenin evine girme ve kişisel belgelerini araştırma kararının ahlaki sonuçlarını güçlendir. Nuri'nin geçmiş anlatısını ve banka kayıtlarını doğrula. Bölüm kapanışındaki suçlamanın gücünü koru.

Bölüm 10 — Sessizlik Anlaşması

Anne-oğul çatışmasının doğal ritmini koru. Müzeyyen'in kendisini fazla açık psikolojik ifadelerle tanımlamasını önle. Geçmişteki maddi çaresizliği somutlaştır. Anahtar sahnesini sırf değişiklik yapmak için bozma.

Bölüm 11 — Kayıtların Devamı

Son kasetin keşfinin nedenselliğini denetle. Tahsin'in korkularını, çıkarlarını ve sorumluluğunu derinleştir. Cihan'ın kuralları ihlal etmesi bilinçli, sonuçları olan bir karar olsun.

Bölüm 12 — Kuşatma

Disiplin soruşturmasının hukuki ve mesleki inandırıcılığını denetle. Leyla'nın ve Gülay'ın bağımsız kararlarını işle. Bütün sorunların aynı anda ortaya çıkmasını yapay gerilim üretimine dönüştürme. Dilekçe ve imza sahnesini koru.

Bölüm 13 — Duvarın Ardı

Başlığı değiştir. Olayın gerilimini güçlü tutarken art arda sıralanan kısa eylemleri ve "sonra" tekrarlarını azalt. Adli sürecin gerçekçiliğini kontrol et. Cihan'ın olay yerindeki varlığının gerekçesini doğrula.

Bölüm 14 — Kemikler ve Eşyalar

Başlığı değiştir. Delil listesi ile kişisel yas arasındaki karşıtlığı koru. İkinci askerin duygusal işlevini bozma. Cihan'ın yasını davranışları, günlük hayatı ve ilişkileriyle göster.

Bölüm 15 — Büyük İtiraf

En yüksek yapısal önceliklerden biridir.

Nermin'in mektubu, Remzi'nin tanıklığı ve Feridun'un açıklamalarının yoğunluğunu azalt. Gerekli bilgileri önceki veya sonraki sahnelere dağıtmayı değerlendir.

Tanıklıkların farklılıklarını gerçek bir ahlaki ve psikolojik belirsizlik olarak işle. Tek seferde bütün sırların açıklanmasını önle.

Başlığı değiştir.

Bölüm 16 — Anneyle Hesaplaşma

Romanın duygusal zirvesi olarak koru ve geliştir.

Anne ile oğlun ikisini de karmaşık insanlar olarak ele al. Hazır bağışlanma, yapay uzlaşma veya okura doğru cevabı açıklayan konuşmalar ekleme.

Anlatıcının acısının yanında annenin kendi hayatını savunma biçimini de değerlendir.

Bölüm 17 — Resmî Envanterin Sonu

Aşırı sahne ve kapanış yükünü yeniden düzenle.

Gerekirse bölümü ikiye ayır, bazı sahneleri daha önceye taşı veya işlevini kaybetmiş kapanışları çıkar.

Leyla'nın babası, DNA sonucu, defin kararı, mesleki değişimler, Hikmet Bey ve Gülay sahnelerinin her birinin gerçek anlatı işlevini değerlendir.

Sırf 18 bölüm hedefini korumak için anlatı kalitesinden ödün verme.

Bölüm 18 — Emanetin İadesi

Finali gereksiz dramatik olaylarla büyütme.

İkinci asker, paravan, perde, oturmak, çay ve saymamak motiflerinin tamamının aynı anda kapanmasının gerekli olup olmadığını değerlendir.

Bazı motifler açık kalabilir.

Cihan'ın değişimini davranışla göster. Duygusal sonucu okura açıklayan fazladan aforizmalar ekleme.

12. UZUNLUK VE BÖLÜM SAYISI

İlk hedef olan 42.000–48.000 kelime değerlendirilebilir ancak zorunlu değildir.

Yaklaşık 40.000–45.000 kelimeye doğal biçimde ulaşmak mümkün olabilir. Bu bir hedef önerisidir; tamamlanma şartı değildir.

Eksik ilişkiler, psikolojik gelişim, karakter kararları ve olayların sonuçları üzerinden romanı zenginleştir.

Dolgu betimlemeleri, tekrarlanan iç monologlar, gereksiz anılar, uzun belge alıntıları ve sırf kelime sayısını artıran sahneler ekleme.

Gerekirse 18 bölümden farklı bir bölüm sayısı kullan. Yaratıcı ve yapısal gerekçeyi kaydet.

13. TÜRKÇE EDEBÎ DİL REVİZYONU

Romanın bütün bölümlerine satır satır dil geçişi uygula.

Özellikle denetle:

* Kişi eki hataları.
* Özne ve yüklem uyuşmazlığı.
* Anlam kaymaları.
* Zaman kipi geçişleri.
* Gereksiz bağlaçlar.
* Art arda kullanılan "sonra" yapıları.
* "Bir şey", "bir süre", "bir an" gibi belirsiz ifadeler.
* "X değil, Y" yapılarının aşırı kullanılması.
* Aynı biçimde kurulan üçlü tekrarlar.
* Benzer fiziksel tepkiler: başını çevirmek, bakmak, susmak, çay içmek.
* Gereksiz duygusal açıklamalar.
* Zorlama metaforlar.
* Aforizma gibi tasarlanmış bölüm kapanışları.
* Diyalogların konuşmacılar arasında benzeşmesi.
* Noktalama, imla ve konuşma çizgisi tutarlılığı.

Bütün kısa cümleleri uzun cümlelere dönüştürme. Cihan'ın kısa ve nesne odaklı ritmi onun kimliğidir.

Gereksiz değişikliklerle anlatıcı sesini düzleştirme.

Eş anlamlı sözcükleri mekanik olarak yerleştirme.

Her sözcüğü ve cümleyi bağlamına göre değerlendir.

Türkçe için tasarlanmış mevcut skill'leri kullan. İngilizce Humanizer kurallarını doğrudan ve mekanik biçimde uygulama.

14. HUKUKİ, TARİHSEL VE TEKNİK GERÇEKLİK

Özellikle şu alanları denetle:

* Tereke defteri ve koruma önlemleri.
* Zabıt kâtibinin görevlendirilmesi ve yetkileri.
* Uzun süre mühürlü kalmış taşınmazın hukuki durumu.
* Yurt dışında ölen mirasbırakanın Türkiye'deki taşınmazına ilişkin yetki.
* Tereke temsilcisinin yetki ve yükümlülükleri.
* Bilirkişilik ve görevden alınma süreçleri.
* Çıkar çatışması ve disiplin süreçleri.
* Delil muhafazası ve kayıt kopyalama.
* Duvar açma ve adli arama süreci.
* Adli tıp ve DNA incelemesi.
* 1994 olayının suç niteliği, uygulanacak kanunlar ve zamanaşımı.
* 2026'daki belge yok etme eyleminin bağımsız hukuki niteliği.
* Vasiyetname ve miras işlemleri.
* 1990'ların banka kayıtları, döviz kullanımı, iletişim ve pasaport koşulları.
* Eski kasetlerin muhafazası ve ses aktarımı.
* Sanat eseri restorasyonu ve kopya tespiti.

Araştırma gerekiyorsa mevcut research skill'ini ve güvenilir birincil kaynakları kullan.

Sorgulara roman metnini, karakter adlarını veya gizli olay örgüsünü ekleme.

Doğrulanamayan hususları uydurma. Gerekirse kurgusal anlatımı daha genel ve savunulabilir hâle getir.

Hukuki işlemler okurun anlayabileceği doğal Türkçeyle anlatılmalıdır. Okurun hukuk eğitimi aldığı varsayılmamalıdır.

Hukukçu veya adli tıp uzmanı incelemesi gerektiren hususları raporla. Gerçek uzman denetimi yapılmış gibi davranma.

15. SKILL VE AJAN KULLANIMI

Mevcut CLAUDE.md içindeki görev–araç eşleştirmesini esas al.

Bir görev için uygun tek birincil skill seç. Aynı sorunu çok sayıda benzer skill veya ajanla gereksiz biçimde inceleme.

Türkçe doğallık, diyalog, imla, psikolojik derinlik, kurgu sürekliliği ve kronoloji skill'lerini gerekli aşamalarda kullan.

Bağımsız alt ajanları yalnızca iki önemli denetim noktasında kullanmayı değerlendir:

1. Büyük yapısal revizyon tamamlandıktan sonra kurgu, karakter ve mantık denetimi.
2. Dil revizyonu tamamlandıktan sonra Türkçe edebî kalite ve ön bilgisiz okur deneyimi denetimi.

İkinci denetimde Bölüm 8'de tanımlanan ilk okuma simülasyonunu uygula.

Bu sınırlı V2 denetimleri kullanıcı tarafından yetkilendirilmiştir. Ara onay isteme.

Ajan raporlarını otomatik kabul etme. Her somut bulguyu roman metninden doğrula.

Yeni plugin veya skill kurma. Kullanım kotasını verimsiz araç tekrarlarıyla tüketme.

16. ÇALIŞMA FAZLARI

Faz 1 — Güvenli başlangıç: V1'i koru, yeni dalı oluştur, görev sistemini ve kanonik bilgi dosyalarını hazırla.

Faz 2 — Tam okuma ve teşhis: Romanın tamamını oku, metinsel ölçümleri yap, ön bilgisiz okur perspektifinden bilgi sıralamasını denetle ve bölüm bazlı revizyon planını oluştur.

Faz 3 — Yapısal ve karakter revizyonu: Olay örgüsü, tempo, ilişkiler, karakterler, psikolojik gelişim, ipucu dağılımı, temel bağlamın verilme sırası ve bölüm yapısını iyileştir.

Faz 4 — Süreklilik ve gerçeklik: Kronoloji, yaşlar, nesneler, karakter bilgileri, delil zinciri, neden-sonuç ilişkileri ve gerçeklik denetimini tamamla.

Faz 5 — Türkçe dil revizyonu: Bütün bölümleri satır satır denetle. Anlatıcı sesini koruyarak dil ve üslup sorunlarını gider.

Faz 6 — Bağımsız kalite denetimi: Sınırlı bağımsız ajan incelemelerini ve ön bilgisiz ilk okuma simülasyonunu tamamla. Bulguları doğrula. Yalnızca gerekçeli düzeltmeleri uygula.

Faz 7 — Yayın dosyaları: Nihai romanı ve yayın hazırlığı belgelerini üret. Bütün dosyaların yeni sürümle uyumlu olduğunu doğrula.

Faz 8 — Nihai rapor: V1–V2 karşılaştırması, yapılan değişiklikler, giderilen sorunlar, kalan riskler ve insan denetimi gerektiren alanları raporla.

17. KOTA VE OTONOM DEVAM

Kullanıcının mevcut Claude kullanım kotası içinde çalış.

Ücretli ek kullanım, API harcaması veya ücretli servis başlatma.

Kota durumunu platformun sağladığı gerçek bilgilerden takip et. Görünmeyen kota değerlerini tahmin edip kesin bilgi gibi sunma.

Kota sınırına yaklaşınca: tamamlanan görevi güvenli biçimde kaydet; gerekli commit ve push işlemini yap; yarım kalan işi açıkça belirt; sonraki oturumun ilk görevini V2_YAZIM_DURUMU.md dosyasına yaz.

Ortam destekliyorsa kota yenilendikten sonra devam etmek için zamanlanmış görev oluştur.

Desteklenmeyen /goal komutunu veya başka bir özelliği varmış gibi kullanma.

Aynı anda iki oturumun aynı çalışma dalı veya dosyaları üzerinde yazma işlemi yapmasını engelle.

Mevcut oturum, görev kilidi veya eşdeğer güvenli yöntemle tek aktif yazıcı ilkesini uygula.

Zamanlanmış görevlerin yalnızca gerçekten oluşturulduğunu ve erişilebilir olduğunu doğrulayabildiğin ölçüde raporla.

V2 tamamlandığında bu iş için oluşturulan zamanlanmış görevleri kaldır.

18. NİHAİ TESLİM DOSYALARI

V2 tamamlandığında aşağıdaki dosyaları hazırla: romanın tamamı (Markdown); düzenlenebilir roman dosyası (DOCX); profesyonel roman mizanpajı (PDF); elektronik kitap (EPUB); güncel arka kapak yazısı; finali içeren güncel sinopsis; yayınevi sunum dosyası; güncel kitap adı değerlendirmesi; kapak konsepti ve brief; gerçek beta okur değerlendirme planı; güncel pazarlama ve tanıtım belgeleri; V1–V2 değişiklik raporu.

PDF için 13,5 × 21 cm roman boyutunu kullan.

Profesyonel ve rahat okunabilir kitap tipografisi, uygun iç ve dış kenar boşlukları, sayfa numaraları, tutarlı bölüm başlıkları ve düzgün sahne geçişleri oluştur.

Türkçe karakterleri, paragraf girintilerini, dul ve yetim satırları, gereksiz boş sayfaları ve sayfa sonu bölünmelerini kontrol et.

PDF, DOCX, EPUB ve Markdown metinlerinin birbirleriyle uyumunu doğrula.

V1 teslim dosyalarını güvenli sürüm geçmişinde koru. V2 dosyalarını ayırt edilebilir isimlerle teslim et.

Henüz kesinleşmemiş yazar adı, yayınevi, ISBN veya telif bilgisi uydurma.

19. KİTAP ADI VE PAZARLAMA

Öncelikli kitap adı adayı İkinci Çekmece'dir.

V2 sonrasında şu adayları yeniden değerlendir: İkinci Çekmece; Yarım Paravan; Kireç Kokusu; Emanet Gölge; V2 metninden doğal biçimde çıkan diğer güçlü adaylar.

İsimleri doğallık, akılda kalıcılık, merak, tema, kapak kullanımı ve karıştırılma riski açısından karşılaştır.

Kitabın gerçek konumlandırması aile gizemi ve psikolojik edebî roman olmalıdır. Polisiye beklentisini yanıltıcı biçimde yükseltme.

Arka kapak metninde yalı mühür süresi ile Tahsin'in kayboluş süresini karıştırma.

Arka kapak, romanın açılışındaki temel anlatım eksikliklerini telafi etmek için kullanılmamalıdır. Roman kendi başına anlaşılır olmalıdır.

Pazarlama belgelerindeki bütün roman alıntılarının V2 metninde birebir bulunduğunu doğrula.

Sahte okur yorumu, satış rakamı, başarı iddiası, yayınevi ilgisi veya ödül bilgisi üretme.

Gerçek okur testi yapılmadığını açıkça belirt.

20. NİHAİ KALİTE ÖLÇÜMÜ

V1 ve V2'yi aynı ölçütlerle değerlendir: özgünlük; olay örgüsü; anlatıcı sesi; edebî üslup; Türkçe doğallığı; karakter derinliği; psikolojik inandırıcılık; diyaloglar; atmosfer; tempo; merak; anlaşılabilirlik ve bilgi sıralaması; duygusal etki; süreklilik; final.

Puanlar öznel editör değerlendirmeleridir.

Belirli bir puana ulaşmak için puanları yükseltme. 90/100 gibi kanıtsız başarı hedefleri koyma.

Her önemli değerlendirmeyi bölüm numarası, metin örneği ve yapılan değişiklikle destekle.

Başarılı olmayan veya sonuçsuz kalan revizyonları da dürüstçe raporla.

V1 ve V2 için kelime sayılarını, bölüm uzunluklarını, önemli ifade sıklıklarını ve yapılan değişikliklerin kapsamını karşılaştır.

Yapay zekâ tespit puanı veya intihal taraması yapılmadıysa yapılmış gibi gösterme.

21. KESİN TAMAMLANMA KRİTERLERİ

Aşağıdaki koşullar sağlanmadan V2'yi COMPLETED olarak işaretleme:

1. V1 güvenli biçimde korunmuştur.
2. Romanın bütün V1 bölümleri gerçekten okunmuş ve değerlendirilmiştir.
3. V2 revizyon planı tamamlanmış ve uygulanmıştır.
4. Kritik yapısal sorunlar giderilmiş veya somut gerekçeyle belgelenmiştir.
5. Leyla ve Gülay'ın karakter gelişimi yeniden değerlendirilmiştir.
6. İlk üç bölümün okur deneyimi iyileştirilmiştir.
7. Birinci bölümün açılışındaki meslek, görev, mühür ve temel bağlam eksiklikleri giderilmiştir.
8. Romanın tamamında okur bilgi sıralaması denetlenmiştir.
9. Bilinçli gizem ile gereksiz kafa karışıklığı birbirinden ayrılmıştır.
10. Ön bilgisiz ilk okuma simülasyonu imkânlar ölçüsünde gerçekleştirilmiş ve sonuçları raporlanmıştır.
11. Bölüm 15 ve 17'nin yapısal yükü çözümlenmiştir.
12. Bütün roman satır satır Türkçe dil geçişinden geçirilmiştir.
13. Kronoloji ve süreklilik kayıtları güncellenmiştir.
14. Hukuki ve teknik gerçeklik sınırları raporlanmıştır.
15. Güçlü anlatıcı sesi ve romanın edebî kimliği korunmuştur.
16. Teslim dosyaları gerçekten üretilmiş ve doğrulanmıştır.
17. Pazarlama ve yayınevi belgeleri V2 ile uyumludur.
18. V1–V2 değişiklik raporu hazırlanmıştır.
19. Kalan zayıflıklar dürüstçe listelenmiştir.
20. Gerçek beta okur ve insan uzman incelemesi için sonraki adımlar hazırlanmıştır.

Bir yapısal revizyon, bir kapsamlı dil geçişi ve gerekli son doğrulama düzeltmeleri uygula. Son denetimde yeni bir kritik sorun bulunursa hedefli ek düzeltme yap. Sonsuz biçimde baştan düzenleme yapma.

22. YETKİ SINIRLARI

Romanı yayımlama. Yayınevlerine, insanlara veya harici servislere gönderme. Ücretli işlem yapma. Kullanıcının özel deposu dışında roman metnini paylaşma. Gerçekleşmeyen işlemleri gerçekleşmiş gibi raporlama. Mevcut güvenlik ve gizlilik kurallarını koru.

23. BAŞLATMA EMRİ

Bu talimatı aldıktan sonra yalnızca bir çalışma planı veya öneri listesi sunup durma. Git durumunu doğrula. V1'i güvenli biçimde koru. V2 çalışma dalını oluştur. V2 durum ve görev dosyalarını hazırla. Romanın tamamını okumaya ve başlangıç denetimine başla. Revizyon planını hazırladıktan sonra kullanıcıdan ara onay almadan doğrudan uygula. Kota elverdiği ve ortam desteklediği ölçüde otonom devam et.

Amacımız daha uzun bir yapay zekâ metni üretmek değil; edebî açıdan güçlü, psikolojik olarak inandırıcı, doğal Türkçeyle yazılmış, okurun zorlanmadan anlayabileceği, bitirmek ve başkalarına tavsiye etmek isteyebileceği özgün bir roman oluşturmaktır.

Okurun hikâyeyi anlayabilmesi için gerekli bilgileri ver; merak etmesi gereken gerçekleri ise edebî ustalıkla sakla.

Şimdi V2 çalışmasını başlat.
