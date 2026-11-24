# V3 Başlangıç Denetimi (Faz A)

Kaynak: `bolumler/` altındaki 20 V2 bölümü, sırayla ve tam okundu (Read aracıyla). Önem: **Y** yüksek (okur ya da mantık sorunu), **O** orta (doğallık, tekrar, aşırı açıklama), **D** düşük (cila). Master prompt §7'deki her madde metinde kontrol edildi; geçersiz bulunanların gerekçesi yazıldı. "Koru" sütunu, değiştirilmemesi gereken güçlü pasajları işaretler.

Ölçüm (yeniden doğrulandı, `araclar/sayim.py`): V2 birleşik dosya 36.093 (Yöntem A) / 36.032 (Yöntem B); bölüm dosyaları toplamı aynı.

## Bölüm 1 · Mühür Sökümü
| # | Konum (özgün metin) | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 1.1 | "Çağrıları açmadım." | Cevapsız arama "açılmaz"; anlam kayıyor | Y | "Geri aramadım." |
| 1.2 | "Dosya iki hafta önce masama gelmişti… Muhtar açılışa tanık olarak imza atacaktı. Yaşar Usta da açılmayan kilitler için." | Bağlam V2'de tek blokta toplanmış; rollerin üçü zaten sahnede gösteriliyor (Okan Bey'in "Hazine adına ben imza atarım" telefonu, Yaşar Usta'nın "adliyenin çağırdığı kapıları açan" tanımı) | O | Bloğu ikiye böl: dosya ve miras paragrafta kalsın; muhtarın tanıklığı muhtarın paragrafına, Okan ve Yaşar'ın açıklaması çıkarılsın (sahnede zaten var) |
| 1.3 | "Bunu yazarken içimde bir rahatsızlık olmadı. Mühürler kâğıttır… Göstermeyenlerin evine de zaten bizden önce başkaları girmiş olur." | Mühürsüz deniz kapısına bir kâtibin tepkisi gerekçesiz; ardından aforizma zinciri | Y | Meslekî gerekçe: 1998 tutanağında yalnızca kara kapısı geçiyor. "Mühürler kâğıttır… söylerler." kalsın (tanıtımda kullanıldı, ses için güçlü); "Asıl iş… girmiş olur" çıksın |
| 1.4 | "Bazıları onu ölüm kokusu sanır, ama değildir. Ahşabın yavaş yavaş kendini bırakmasının kokusudur." | "X değil, Y" kalıbı; ölüm imâsı erken ve göz kırpan | O | Karşıtlığı kaldır, gözlemi tut |
| 1.5 | "Alışkanlıklar defterde yer tutmaz." | Paragraf sonu özdeyiş | O | Sil; "Bir alışkanlıktı." ile bit |
| 1.6 | "Bu da benim işim değildi. Benim işim, kime kalacağı belli olmayan şeylerin ne olduğunu yazmaktı." + sondaki "Benim işim, gördüğümü yazmaktı." | Aynı nakarat aynı bölümde iki kez | O | Birincisini çıkar |
| 1.7 | Koltuk pasajı, açılış cümlesi, tabak sayma, ilaç kutusu | — | Koru | — |

## Bölüm 2 · Kilitli Konsol
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 2.1 | "*…anahtar bulunamadı.*" / "Satırın sonuna nokta koymadım." | İlk satırda nokta var (master prompt §7.2, doğrulandı) | Y | Satırdaki noktayı kaldır |
| 2.2 | "Alt çekmecenin derinliği: 38 santim. / On dört santim eksikti." | Farkın neden gizli bölmeye işaret ettiği yazılmamış | O | Bir cümle: radyo dolaplarında arkada havalandırma payı birkaç parmaktır, on dört santim değil |
| 2.3 | "Mühür bir yüzü örtmüş, öbür yüzü açıkta bırakmıştı." | Paragraf sonu özdeyiş | O | Sil |
| 2.4 | "Vitrin camının arkasındaki eşyalara bakılmaz zaten. Onlar bakılmak için değil, orada durmak için konmuştur." | "X değil, Y" ve genelleme | O | Somut, anneye özgü gözlem |
| 2.5 | Plak ve kadran listesi | Mekânsal anlatım uzun ama dokulu | D | Hafif kısaltma (şehir adları kalabilir) |
| 2.6 | "Bu not doğruydu. Yazdığım her şey doğrudur." · hâkimin kapısı sahnesi | — | Koru | — |

## Bölüm 3 · Cihazın Sesi
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 3.1 | "Bir de yayınevi avans vermiyor. Bilirkişi ücretiyle yazıyorum…" + babanın telefonu + bakıcı | Leyla'nın yükleri tek karşılaşmada (master prompt §7.3, doğrulandı) | O | Avans/ücret cümlesini çıkar (8. bölümdeki katalog teklifi parayı zaten taşıyor); telefon ve bakıcı kalsın, gösteriyorlar |
| 3.2 | "Bilirkişi huzurunda, sen tutanak tutarak… — Kasetleri kim aktaracak?" → Hikmet Bey | Ses aktarımını yapan kişinin hukuki sıfatı yok; bir resim bilirkişisinin ses kaydı içerik tespitinde "bilirkişi" sayılması zayıf | Y | Hâkim aktarım için teknik bilirkişi atamasını söyler; Hikmet Bey'in görevlendirilmesi gerekçeli olur (kaynak araştırmasına bağlı: HUKUK_TEKNIK_KAYNAKLAR) |
| 3.3 | "Dün hâkimin kapısından dönmüştüm; o, söylemediğim bir şeydi. Bu, söylediğim bir şeydi." | V2'de eklenen simetrik formül | O | Düz anlatıma çevir |
| 3.4 | "Doksan yıl Boğaz'ın neminde" | Master prompt §7.3 notu: Bölüm 5'te tablo "otuzlarda" alınmış; 1930'lar → 2026 yaklaşık 90 yıl | — | Hata değil |
| 3.5 | "Siz sayıyorsunuz, ben bakıyorum." · babanın sesini tanıması · "Sirkeydi." | — | Koru | — |

## Bölüm 4 · Evdeki Sandık
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 4.1 | Fikriye'nin aşağıda, arabanın yanında kendiliğinden perdeleri anlatması | Bilgi tam zamanında ve tesadüfen geliyor (master prompt §7.4, doğrulandı) | Y | Cihan'ın sorusu tetiklesin: "Annem hiç Kanlıca'dan bahsetti mi?" Fikriye'nin anlattığı aynı kalır, ama artık Cihan'ın kararıyla gelir |
| 4.2 | "Ceketimin cebine koyduğumu fark etmemiştim, ama oradaydı." ↔ merdivende "hep cebimde taşıdığımı unutmuştum" | Aynı akşam içinde önce fark edip sonra unutmuş olması tutarsız | O | Merdivendeki cümleyi "Bütün akşam cebimde durmuştu." diye değiştir |
| 4.3 | "Korku değildi. Yorgunluktu belki. Ya da birinin, çok uzun süredir taşıdığı…" | Duygu teşhisi ("X değil, Y") ve açıklayıcı benzetme | O | Adlandırmayı bırak, anlatıcının adını koyamadığını söyle |
| 4.4 | "Annemin dünyasında her şey bir yoldan geçer. Kestirmeden gidilmez." | Bölüm 2'deki "annemin dünyasında konuşma…" çerçevesinin tekrarı; özdeyiş | O | Sil |
| 4.5 | *Her işe bir ikinci çekmece koyacaksın…* | Master prompt §7.4: başlığı zorla açıklamasın. Metin cümleyi "Belki hiç söylememişti" diye zaten şüpheye açıyor | D | Kalsın; Bölüm 11 ve 14'teki tekrarlar azaltılsın |
| 4.6 | Diş kutusu diyaloğu ("Senin dişin, benim kutum"), kapı zinciri kapanışı, nişan elbisesi | — | Koru | — |

## Bölüm 5 · İtiraz ve Tehdit
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 5.1 | Bölüm italik dilekçeyle açılıyor | Ağır hukuki açılış; ayrıca 2, 5, 12, 14, 19 bölümleri belgeyle açılıyor (biçim formülü) | O | 5. bölüm sahneyle açılsın; dilekçe Cihan'ın özetiyle ve kısa bir alıntıyla verilsin |
| 5.2 | "Bana evi gezdirmesini istemişti, ama evi o bana gezdirdi." | Özne-nesne hatası (doğrulandı): Feridun, Cihan'ın ona evi gezdirmesini istedi | Y | "Ona evi gezdirmemi istemişti…" |
| 5.3 | "— Babamın memleketi, dedim. Neden "babam" demediğimi sonra düşündüm." | Cümle "babam" diyor; açıklama çelişiyor (doğrulandı; V2 düzeltmesinin bıraktığı hata) | Y | "Bunu ona neden söylediğimi sonra çok düşündüm." |
| 5.4 | Siyah uzun araba, şoför, gri palto, bordo atkı, porselen çatlak benzetmesi, "Bir yükü bırakan birinin omuzları gibi" | Klişe zengin-avukat imgeleri ve açıklayıcı benzetmeler | O | Şoförü kaldır (arabayı kendisi kullanır), çatlak benzetmesini kısalt, omuz benzetmesini sil |
| 5.5 | "Hatta yalnızca ölülerin mahremiyeti vardır. Diriler kendilerini savunabilir. Ölüler savunamaz." | Özdeyiş zinciri; Feridun'u replik makinesine çeviriyor | O | İlk iki cümle kalsın, zincirin sonu çıksın |
| 5.6 | "bir okul çocuğunun öğretmeni karşısında durduğu gibi" | Klişe benzetme | D | Sil; duruş yeter |
| 5.7 | Yoğurt kâsesi, "Babanız gibi titiz bir adam mısınız?", Nermin'in tek cümlelik notu | — | Koru | — |

## Bölüm 6 · Gizli Atölye
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 6.1 | "Bu sandık otuz iki yıldır burada duruyordu." | Anlatıcı bunu bilemez (master prompt §7.6, doğrulandı) | Y | Kanıta dayalı gözlem: pas, toz; "yıllardır" |
| 6.2 | Dolap açılınca "kireç kokan bir hava" + arka duvarda kireç + boş tokmak yeri + Leyla'nın "bırakıp gitmez"i | Aynı sonuca işaret eden dört ipucu tek bölümde | O | Açılıştaki "kireç kokan"ı kaldır (koku duvarda bir kez kalsın); tokmak yeri ve Leyla kalsın |
| 6.3 | "Bir bekçinin kulübesi terekenin malı değildi." | "X terekenin malı değildi" kapanış kalıbı (5. bölüm sonuyla aynı) | O | Sil |
| 6.4 | Tornavida anısı, rende ve başparmak, paravan ve kırmızı iplik, Remzi'nin taşan çayı | — | Koru (taşan çay davranış taşıdığı için çay kapanışı olarak kalır) | — |

## Bölüm 7 · Geçmişin Parçaları
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 7.1 | Hatice Teyze'nin tam Cihan apartmanın önündeyken arkadan çıkması | Elverişli tesadüf (master prompt §7.7, doğrulandı) | O | Cihan'ın kararı: zil panelinde eski bir adı görür, elini zile götürür ama basmaz; Hatice o sırada pazardan döner. Karşılaşma yine sürpriz kalır, ama Cihan onu aramaya hazırdır |
| 7.2 | Hatice: "İlk sene hiç göndermedi… Annen kömürü bile veresiye aldı" ↔ 9. bölümdeki Ocak 1995 dekontu | Çelişki görünümü; aslında tanığın bilgisinin sınırı (Müzeyyen parayı komşudan gizlemiş olabilir) | O | 9. bölümde Cihan dekontu görünce Hatice'nin sözünü hatırlasın ve iki ihtimali ayırsın; Hatice'nin sözü değişmez |
| 7.3 | "Feridun Bey selam söyledi" anısının tam o gece dönmesi | Elverişli hatırlama | D | Tetikleyici açık: adı ilk gün dosyada okumuş, bir şey çağrıştırmamıştı; "Babanız gibi" sorusundan sonra çağrışım değişti |
| 7.4 | "Bir çocuğun hafızası, sonradan kendisine anlatılan hikâyeye göre düzenlenir." | Genelleme/özdeyiş | O | Kişiselleştir: "Benim hafızam…" |
| 7.5 | "Sanki yükü onu yormuş gibi değil, sanki bunları anlattıktan sonra benim de bir yüke ihtiyacım kalmamış gibi." | Aşırı açıklayıcı, "X değil, Y" | O | Sil |
| 7.6 | Mektup, fotoğrafların yakılması, mezura anısı, "Belki bir asker. Belki iki asker." | — | Koru | — |

## Bölüm 8 · Kayıp Tablo ve Sahtecilik
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 8.1 | Morötesi: "Bu tablonun başına hiçbir şey gelmemiş… Yüz yıllık bir tablo hiçbir şey yaşamamış olamaz." | Teknik kesinlik fazla: tek tip floresans, rötuşsuz bir özgün eserde de görülebilir; morötesi tek başına kopyayı kanıtlamaz (kaynak: HUKUK_TEKNIK_KAYNAKLAR §T) | Y | Leyla bulgunun gücünü kendisi sınırlasın ("Tek başına hiçbir şey kanıtlamaz"); asıl ağırlık pigment ve şasiye geçsin |
| 8.2 | "Ama yüzey yalan söyler, çatlak söylemez." | Özdeyiş; ayrıca bir önceki cümleyle çelişiyor (çatlak yapay) | O | Sil |
| 8.3 | Beyaz pigment: "Kesin söyleyemem, bir laboratuvar söyler" | Kesinlik düzeyi doğru; kaynakla doğrulanacak | — | Koru, kaynak kaydı |
| 8.4 | "Ben hayatım boyunca neyi bildiğimi söylemekten korkarsam, o gün geldiğinde, hatırlanacak ne kalacak, bilmiyorum." | Kurgu cümlesi, konuşma değil (master prompt §7.8, doğrulandı) | O | Daha yalın, yarım kalan bir konuşma |
| 8.5 | Rapor sonuç cümlesi "1994 yılı içinde… yapılmış bir kopya" | Tarihleme kanıtın türüne bağlanmamış | O | "şasideki tarih ve malzeme bulgularına göre" kaydı |
| 8.6 | Bölüm sonu: "Soğuk çay acı olur… Yine de bardağın dibine kadar içtim." | Çay kapanışı (6, 8, 16, 19, 20 dizisinin biri); Leyla'nın "ikimiz de bir şey yaptık" repliği daha güçlü kapanış | O | Bölümü Leyla'nın repliğiyle bitir; soğuyan çay imgesi önceki paragrafta kalsın |
| 8.7 | "Bu kadar sevgiyle bir sahtekârlık yapılmaz. Ya da yapılır. Bilmiyorum." · morötesinde avuç · çatı katındaki varyasyonlar · "Bir harfle bir ad yazılmaz." | — | Koru | — |

## Bölüm 9 · Resmî Yalanın Çöküşü
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 9.1 | "babamın hiç gitmediğini gösteren bir kutunun karşısında" | Dekontlar yalnızca paranın Almanya'dan gelmediğini gösterir (master prompt §7.9, doğrulandı) | Y | Çıkarımı daralt |
| 9.2 | "Benim bildiğim kadarıyla hiçbir ülkenin konsolosluğuna kaydı yok, hiçbir sigortaya primi yok, hiçbir bankada hesabı yok…" | Anlatıcı bunları bilemez; e-Devlet nüfus kaydı yalnızca ölüm bildirilmediğini gösterir | Y | Bilinen ile bilinemeyeni ayır: konsolosluk, Alman sosyal sigortası, banka kayıtları ancak resmî yazıyla öğrenilebilir |
| 9.3 | Ocak 1995 dekontu ↔ Hatice'nin "ilk sene hiç" sözü | Bkz. 7.2 | O | Bir cümlelik çıkarım |
| 9.4 | "Kasımpaşa'nın yokuşları… Çeliktepe'de yokuş bir yere çıkar. Kasımpaşa'da yokuş bir yere iner." | Kurulmuş simetri ile açılış | D | Sadeleştir |
| 9.5 | Kapı ve zil sahnesi, Nuri'nin fotoğrafı, "Sen benim evime… hırsız gibi mi girdin?" kapanışı | — | Koru | — |

## Bölüm 10 · Sessizlik Anlaşması (asgari müdahale)
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 10.1 | "Çünkü borçlulardan biri sandım." · "Pazar günü borçlu gelmez." | Kapıya gelen alacaklıdır; "borçlu" anlamı ters (master prompt §7.10, doğrulandı) | Y | "alacaklılardan biri", "Pazar günü alacaklı gelmez" |
| 10.2 | "Kapıyı açık bıraktı, açık olduğunu görmezden geldi." | Hafif özdeyiş | D | Kalabilir |
| 10.3 | Annenin anlatısı, "Hiç dönme o zaman", perdeler ve arka kapı, anahtar ve tırnak | — | Koru | — |
| 10.4 | Annenin kendini psikolojik cümlelerle açıklaması | V2'de "İnanmak istemeyi bıraktım" aforizması zaten çıkarılmış; kalan cümleler gündelik | — | Ek müdahale yok |

## Bölüm 11 · Kayıtların Devamı
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 11.1 | Hikmet: "Bu temiz… Hiç dinlenmemiş." | Teknik kesinlik: bir teknisyen bandın hiç dinlenmediğini bakarak söyleyemez; yıpranma azlığını söyleyebilir (master prompt §7.11, doğrulandı) | O | Kesinliği düşür, gözleme dayandır |
| 11.2 | Tahsin: "Bankanın adamına tabloyu gösterdiniz. Benim şasimi bankaya rehin diye gösterdiniz…" | Karakterler birbirine okur için bildiklerini anlatıyor; konuşma fazla elverişli | O | Repliği kısalt, bilgi önceki paragrafta Cihan'ın çıkarımı olarak kalsın |
| 11.3 | *Her işe bir ikinci çekmece koyacaksın.* | Başlık cümlesinin tekrarı | D | Kısa, italiksiz hatırlama |
| 11.4 | "Bilirkişi ve ses teknisyeni tarafından" | 3. bölümdeki görevlendirme düzeltmesine uyum | D | "Bilirkişiler tarafından" |
| 11.5 | Keşif nedenselliği | 3 cm ölçü farkı ve babanın alışkanlığı keşfi gerekçelendiriyor; panel kilidi makul | — | Değişiklik yok |
| 11.6 | Saat sesi, "Hele bir inelim", 27. dakika, aynadaki kıvrım, kopyalama, Remzi'nin gece bahçede durması | — | Koru | — |

## Bölüm 12 · Kuşatma
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 12.1 | Leyla: "Bilirkişilikten çekildim… Çektirildim. Askıya alındım." | Dosyadan alınma (ret talebi, mahkemenin kararı) ile bilirkişi listesinden çıkarılma (bölge kurulunun işi) karışıyor (master prompt §7.12, doğrulandı) | Y | Leyla ayrımı kendisi yapsın: listeden çıkmadı, bu dosyadan alındı; kaynak: HUKUK_TEKNIK_KAYNAKLAR |
| 12.2 | "Ama hepsi bir gerekçeydi ve bir gerekçe, bir sözü çiğnemenin özrü olamazdı." | Özdeyişle kapanan iç ses | O | Sil |
| 12.3 | Feridun: "Bunlar soru sorarak değil, susarak ayakta durur. Siz bunu benden iyi bilirsiniz." | Tez cümlesi; Feridun'u vaiz yapıyor | O | Kısalt; ilk cümle ve soru kalsın |
| 12.4 | "Bir kardeşin, bir kuzenin, otobüs durağında bir tanıdığın sarılması gibi." · "Öfkeden. Korkudan. Belki ikisinden." | Üçlemeler | D | Sadeleştir |
| 12.5 | Leyla sahnesinin sonu: "Çayım soğumuştu." | Soğuyan içecek kapanışı (8, 12, 13, 16, 19'da da) | O | Başka bir somut kapanış |
| 12.6 | Daktilonun Feridun'un bürosunda sergilenmesi | Elverişli; ama Feridun'un daveti onun kararı, Cihan'ın dikkati 7. bölümden beri hazır | D | Değişiklik yok; 16. bölümdeki "Bunu sormadım" yeterli |
| 12.7 | 90 santim | V2'de temel duvarı ihtimali elendi; teknik dayanak makul | — | Kaynak kaydı (yapı ölçümü) |
| 12.8 | Hâkim Ergin sahnesi, Gülay'ın sözü, annenin telefonu, kendi adına imza | — | Koru | — |

## Bölüm 13 · Doksan Santim
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 13.1 | Arama kararı, kurul uzmanı, zamanaşımı konuşması | Hukuki çerçeve doğru görünüyor; kaynakla doğrulanacak | — | HUKUK_TEKNIK_KAYNAKLAR |
| 13.2 | "Pencere pervazında kahve soğuyordu. Simitler kuruyordu." | Soğuyan içecek kapanışı | O | Kahveyi çıkar, simit ve sessizlik kalsın |
| 13.3 | Gülay'ın bilgi sınırı | V2'de çözüldü ("Bahçe kimsenin dosyası değil") | — | Koru |
| 13.4 | Koridor açılışı, savcının "Kimin öldüğünü öğrenmememi söylemez", bahçedeki bekleyiş, simitler | — | Koru | — |

## Bölüm 14 · Karne Hediyesi
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 14.1 | Liste "cuma günü" okunuyor, hemen ardından "Adli tıp ekibi öğleden sonra ikide geldi" (çarşamba) | Gün geçişi belirsiz (master prompt §7.14, doğrulandı) | Y | İkinci sahneye "Çarşamba" ver; listenin cuma okunduğu açık kalsın |
| 14.2 | "Her işe bir ikinci çekmece koyacaksın, oğlum." | Başlık cümlesinin kitapta üçüncü kez anılması | D | Cihan'ın çıkarımı olarak düz anlatım |
| 14.3 | Paravan çekmecesinin bulunması | Nesne keşfi sayısı yüksek; ama burada keşif Cihan'ın bilgisine (babanın alışkanlığı) ve komiserin resmî sorusuna dayanıyor | — | Kalsın; yeni bölme yok |
| 14.4 | Liste açılışı ve "bir liste bunları yazmaz", fotoğraf, yüzsüz asker, annenin toprağa oturması, "Kendi yüzünü kendisi yapsın" | — | Koru | — |

## Bölüm 15 · Kireç Kokusu
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 15.1 | Nermin mektubu ve vasiyetnameyi bulunması garanti olmayan bir yere koyuyor | Niyet anlatılmamış (master prompt §6 ve §7.15, doğrulandı) | Y | Mektupta tek paragraf: noter ya da savcı seçeneğini bildiği, korktuğu, bulunmamasını da göze aldığı (sonradan yapıştırılmış mazeret değil, karakterin ikircikliği); Cihan'ın koridordaki okumasına tek cümle |
| 15.2 | "Bilirkişi ve ses teknisyeni tarafından" | 3/11 düzeltmesine uyum | D | "Bilirkişiler tarafından" |
| 15.3 | Tanıklıkların çelişkisi, savcının "Kayda girer", Remzi'nin "Ben duvarı ördüm", anahtar itirafı, defne | — | Koru | — |

## Bölüm 16 · Kapı Aralığı
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 16.1 | Feridun'un kantinde bulunması | Tesadüf (V2 kalan zayıflığı, doğrulandı) | O | Gerekçe: ifade tutanağının çıktısını bekliyor (savcılık kâtibinin bilgisayarı); Cihan'ı Gülay kantine göndermişti. Tesadüf kalır, ama sebebi olan bir tesadüf |
| 16.2 | Feridun'un madde madde itirafı + V2'de eklenen soru-cevap dizisi (paralar, kaset, atölye) | Bütün sorular düzenli cevaplanıyor (master prompt §7.16, doğrulandı) | O | İtiraf listesini kısalt; kasetin neden saklandığı ve bandın yapıştırılması yarım cevap kalsın; paralar ve atölye kısa cevaplı kalsın |
| 16.3 | "Daktiloyu yirmi dört yıl… Bunu sormadım." ↔ "Bunu söylerken gözlerini benden kaçırmadı." | V2 eklemesi "Bunu söylerken"in göndergesini bozdu | Y | Sırayı düzelt |
| 16.4 | "Bir avukat için ikisi de borçtur. Ödenir." | Özdeyiş | D | Sil |
| 16.5 | Bölüm sonu: "Çay sıcaktı. Gülay'ın çayı değildi, kantinin çayıydı. İçtim." | Finaldeki "sıcakken içtim"in etkisini önceden harcıyor (master prompt §4) | O | Gülay'ın işine dönen gündelik bir kapanış |
| 16.6 | Gülay'ın kâğıdı ve tanıklığı, Leyla'nın Zürih isteği ve "Hâlâ kâtipsin", "Ama bilmemeyi çok iyi becerdi", tutulamayan tutanak | — | Koru | — |

## Bölüm 17 · Anneyle Hesaplaşma (koruma önceliği; asgari müdahale)
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 17.1 | "Sen bunu bilmekle karıştırıyorsun. Aynı şey değil. Daha zor. Bilmek kolay. Bilmek bir kere olur, biter. Bilmemek her gün yeniden yapılır." | Tez zinciri; Müzeyyen'in gündelik konuşmasından uzaklaşıyor (master prompt §7.17, doğrulandı) | O | Zincirin ortasını kısalt; "Bilmemek her gün yeniden yapılır." annenin ağzında tek cümle olarak kalsın |
| 17.2 | "Ve ben, o an, annemin bu cümleyi kırk bir yıl boyunca, her kararında, her susuşunda, her kapıyı açmayışında, kendi kendine söylediğini anladım. Ben o başkasını tanımıyorum. Seni tanıyorum." | Anlatıcı okura cümlenin anlamını açıklıyor; cümle zaten yükünü taşıyor | O | Açıklamayı sil; "Bunu söylerken hiç duraksamadı. Bir an bile." yeter |
| 17.3 | "Bir şeyi almak, bir şeyi kabul etmek gibi gelecekti. Ve ben henüz hiçbir şeyi kabul etmiş değildim." | Davranışın açıklaması | D | Sil; "Annem bunu anladı." davranışı taşıyor |
| 17.4 | Dikiş kutusu, pasaport, "Hiç dönme o zaman", "Ben o başkasını tanımıyorum. Seni tanıyorum.", "Öldüğü için değil. Oraya gittiği için.", perde, "Bilmiyorum" iadesi, zincir | — | Koru | — |

## Bölüm 18 · Misafir
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 18.1 | Annem merdivenden iner → "Hâkim Ergin… Anneme baktı" | Sıra hatası (V3 okumasında bulundu): anne gittikten sonra hâkim ona bakıyor | Y | Hâkimin geçişini koridor sahnesinin başına al |
| 18.2 | "Annem on yıl önce öldü… O yüzden mutfakta." | Cihan'ın ailesine fazla düzgün bir ayna (master prompt §7.18, doğrulandı) | O | Leyla'nın tutarsızlığı: doktorun önerisi; kötü günlerinde düzeltmesi. Ayna kırılır, insan kalır |
| 18.3 | Disiplin ve vasiyetname işlemleri | "Uyarma" tanımı ve vasiyetnamenin sulh hâkimince açılması kaynakla doğrulanacak | — | HUKUK_TEKNIK_KAYNAKLAR |
| 18.4 | "Misafire çay koyulur.", S.N. müsveddesi, Okan Bey'in "Hazine bir paravana itiraz etmez", Müzeyyen–Leyla cep sahnesi | — | Koru | — |

## Bölüm 19 · Resmî Envanterin Sonu
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 19.1 | Art arda kapanışlar: DNA, defin telefonu, defterin kapanışı, sandık şerhi, Hikmet ve Tolga, paravan teslimi, mühür, Paşa'ya simit, tayin dilekçesi, Gülay'ın "İki yıl" şakası ve soğuk çay | Proje kapanışı listesine dönüşüyor; 20 ile çift son hissi (master prompt §7.19, doğrulandı) | Y | Bölümü mühürle bitir (14.17). Paşa paragrafını, tayin sahnesini ve Gülay'ın çay sahnesini çıkar; tayin 20. bölümde tek cümleyle anılsın |
| 19.2 | "Bu cümleyi… okudum. Bir önceki paragrafta ölüm nedeni yazıyordu… Adli Tıp'tan gelen yazının ikinci sayfasında, kalın harflerle değil…" | V2 eklemesi göndergeyi bozdu: "ikinci sayfasında" artık DNA cümlesine değil ölüm nedenine bağlanıyor | O | Sırayı düzelt |
| 19.3 | "Ölüm tarihi olarak ne yazılacağına mahkeme karar verir." | Nüfus kaydına ölüm işlenmesinin usulü kaynakla doğrulanacak | O | HUKUK_TEKNIK_KAYNAKLAR |
| 19.4 | "Yarım olduğu için eksik değildir.", "Tutmak yazılmaz.", sandık şerhi, Hikmet'in "Ses en önce gider" | — | Koru | — |

## Bölüm 20 · Emanetin İadesi
| # | Konum | Sorun | Önem | Öneri |
|---|---|---|---|---|
| 20.1 | Çekmece paragrafı: Köln mektubunun iadesi, F.A. zarfı, Feridun'un davası, gazete haberi, Gülay'ın haberi getirmesi | Bütün yan uçlar tek paragrafta kapanıyor (master prompt §7.20, doğrulandı) | O | Mektup ve açılmamış zarf kalsın; dava ve gazete haberi çıksın |
| 20.2 | "Yazacak şeyler vardı. İki asker, bir perde. Alet sandığı… Tespih, diş ve dikiş kutusu annemdeydi. Orada kalacaklardı." | Nesnelerin envanterle kapatılması | O | Liste çıksın; "Yazacak şeyler vardı. Yazmadım." |
| 20.3 | "Annem bakar." | Pratik gerekçe eksik (Müzeyyen Feriköy'de, astımlı; Leyla'nın babası Moda'da) | O | Bir cümlelik pratik ayrıntı |
| 20.4 | Leyla'nın Zürih yolculuğu | Masrafı ve zamanı belirsiz | D | Leyla'nın ağzından belirsizliği kabul eden bir yarım cümle |
| 20.5 | Kartal tayini | 19. bölümden taşınan tek cümle | D | Ekle |
| 20.6 | Mezar taşı, Remzi'nin defnesi, otobüs ("Ben de."), "Kardeşini yalnız bırakma", yamuk yüz, "Bitmemiştir", saymamak, son cümle | — | Koru | — |

---

## Öncelik özeti (Faz B ve C için)
1. **Mantık ve olgu hataları (Y):** 1.1, 2.1, 5.2, 5.3, 6.1, 9.1, 9.2, 10.1, 14.1, 16.3, 18.1, 19.2.
2. **Nedensellik ve tesadüf (Y/O):** 4.1 (Fikriye), 7.1 (Hatice), 15.1 (Nermin'in niyeti), 16.1 (kantin), 16.2 (düzenli cevaplar), 3.2 (ses aktarımının hukuki sıfatı), 12.1 (bilirkişi).
3. **Teknik kesinlik (Y/O):** 8.1 (morötesi), 8.5 (tarihleme), 11.1 (dinlenmemiş kaset).
4. **Final ve kapanışlar (Y/O):** 19.1, 20.1–20.3; çay ve soğuyan içecek kapanışları 8.6, 12.5, 13.2, 16.5.
5. **Doğallık (O/D):** aforizma ve "X değil, Y" kapanışları; açıklayıcı anlatıcı cümleleri (17.2, 4.3, 7.5); klişe benzetmeler (5.4, 5.6, 12.4); belgeyle açılan bölümler (5.1).

Not: Master prompt §7'deki 20 maddenin hepsi metinde kontrol edildi. Geçersiz bulunan madde: 3.4 (tablonun 90 yılı; 5. bölümdeki 1930'lar alımıyla tutarlı).
