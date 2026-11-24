---
name: turkce-dogallik
description: Türkçe roman metnindeki yapay zekâ izlerini ve çeviri kokan yapıları temizler; anlatıcı sesini, edebî ritmi ve anlamı korur. humanizer ve avoid-ai-writing kurallarını Türkçeye uyarlanmış biçimde uygular. "Doğallaştır", "yapay duruyor", "çeviri gibi", "AI kokuyor", "sesini koru", "ritmi düzelt" denildiğinde ya da bir bölüm taslağı oturduktan sonra kullan.
---

# Türkçe doğallık ve ses koruma geçişi

Bu skill, `humanizer` (proje skill'i) ile `author-toolkit:avoid-ai-writing` skill'inin **Türkçe ön işlemcisi ve sınırlayıcısıdır**. Türkçe metinde bu ikisini doğrudan çağırma; önce bu dosyadaki uyarlama tablosunu uygula. Gerekirse yalnızca ilgili bölümlerini oku (humanizer'da §1–§5 yapı kalıpları; avoid-ai-writing'de yapı ve biçim bölümleri). Kelime listeleri İngilizcedir, Türkçeye çevirerek uygulama.

## Altın kurallar

1. **Anlam ve olay değişmez.** Sahneye yeni bilgi, imge, duygu ya da olay ekleme. Yalnızca söyleyiş değişir.
2. **Anlatıcının sesi metnin sahibidir.** Önce `style-sheet.md` ve `wiki/reports/voice-profile.md` (varsa) oku. Bilinçli üslup tercihlerini (devrik cümle, uzun cümle, ağız, tekrar, -mış'lı anlatım) "hata" diye düzeltme.
3. **Diyalog çizgisi (—) dokunulmazdır.** humanizer'ın "dash" kuralı yalnızca anlatıdaki İngilizce tarzı ara söz çizgilerine uygulanır; Türkçede konuşma çizgisi ve ara söz çizgisi meşru noktalamadır.
4. **Önce teşhis, sonra onay, sonra düzeltme.** Bir bölümde 10'dan fazla değişiklik gerekiyorsa listeyi göster ve kullanıcıdan onay al.
5. **Tek geçiş.** Aynı pasajı humanizer, avoid-ai-writing ve bu skill ile ayrı ayrı işleme. Bu skill tek başına yeterlidir; diğerlerini ancak kullanıcı isterse çağır.

## Türkçede yapay zekâ ve çeviri izleri (öncelik sırasıyla)

### A. Yapı kalıpları (tek görülmede düzelt)
- **"X değil, Y" sahnelemesi:** "Bu bir veda değildi; bir başlangıçtı." / "Sadece X değil, aynı zamanda Y."
- **Tek satırlık vecize kapanışlar:** Paragrafı ya da bölümü "Ve o an anladı ki..." / "Bazı şeyler asla değişmezdi." gibi özdeyişle kapatmak.
- **Sahnelenmiş giriş:** "İşin aslı şuydu:", "Gerçek şu ki", "Asıl mesele...".
- **Zorlama üçlemeler:** Her betimlemeyi üç sıfat ya da üç cümleyle kurmak.
- **Boşluğa itiraz:** "Bunun bir korku olduğunu söyleyemezdi ama..." diye kimsenin iddia etmediği şeyi reddetmek.

### B. Çeviri kokan dilbilgisi (Türkçeye özgü)
- **Gereksiz özne zamiri:** Türkçe öznesiz kurulabilir. "O kapıyı açtı. O içeri girdi." → "Kapıyı açıp içeri girdi."
- **İyelik zamiri fazlası:** "Onun elini onun cebine soktu" → "Elini cebine soktu."
- **"Bir" fazlası** (a/an çevirisi): "Bir kadın bir masada bir kahve içiyordu."
- **"Sahip olmak":** "Mavi gözlere sahipti" → "Gözleri maviydi."
- **"Tarafından" edilgeni:** "Mektup Ayşe tarafından yazılmıştı" → "Mektubu Ayşe yazmıştı." (Genel özneli edilgen ise doğaldır: "Kapı çalındı.")
- **Filtre fiilleri:** "...-dığını gördü / duydu / hissetti / fark etti" zinciri. Algıyı doğrudan ver: "Kapının aralık olduğunu fark etti" → "Kapı aralıktı."
- **"-mekte olan", "gerçekleştirmek", "sağlamak"** gibi resmî ve şişkin yapılar anlatıya sızmışsa.
- **Anglisizm kalıpları:** "mantıklı gelmek", "bir fark yaratmak", "günün sonunda", "şans vermek", "bunu yapalım", "sana geri döneceğim", "iyi iş çıkardın", "bir an için", "bir şekilde", "kendine iyi bak". Karakterin sosyolojisi gerektiriyorsa (genç, plaza dili) bilinçli kullanım olabilir; sor.
- **"Olan" fazlası:** "Kırmızı olan araba" → "kırmızı araba".

### C. Söz varlığı (aşırı ve yerinde olmayan kullanım)
"adeta", "sanki" zincirleri; "derin bir nefes aldı"; "kalbi küt küt atıyordu"; "gözleri doldu" yığılması; "yolculuk" (mecaz), "dönüştürücü", "eşsiz", "büyüleyici", "ahenk", "zengin bir doku", "karmaşık bir ağ", "derinlemesine", "paha biçilemez", "hiç şüphesiz", "unutulmamalıdır ki", "gerçekten de", "kesinlikle", "tamamen". Tek kullanım sorun değildir; **yoğunluk** sorundur.

### D. Ritim
- **Aynı ekle biten cümle dizisi:** "Geldi. Oturdu. Baktı. Sustu." bilinçli değilse tekdüzedir. "-ip", "-ince", "-ken", "-erek" ile birleştir ya da cümle boyunu değiştir.
- **Cümle boyu tekdüzeliği:** Sesli okunduğunda hep aynı nefes uzunluğu.
- **Devrik cümle** edebî bir araçtır. Gerilim ve vurgu için kullanılmışsa koru, rastgele kullanılmışsa işaretle.
- **İkilemeler** ("ağır ağır", "yavaş yavaş", "usul usul") Türkçenin doğal zenginliğidir; İngilizcedeki "-ly zarf yasağını" bunlara uygulama.
- **Ses ve ahenk:** Art arda gelen aynı hece ya da ek tekrarları ("-ların-ların", "-ndan-ndan") için sesli okuma testi yap.

## İngilizce kurallardan uygulanmayacak olanlar
| İngilizce kural | Türkçede |
|---|---|
| Em-dash'i azalt veya virgüle çevir | Diyalog çizgisine dokunma; yalnızca anlatıdaki ritmik çizgi fazlasını azalt |
| "said" görünmezdir, hep "said" kullan | "dedi" tekrarı Türkçede göze batar. Konuşma çizgisiyle çoğu zaman etiket gerekmez; eylem cümlesiyle konuşanı belirt |
| -ly zarflarını sil | İkileme ve -ca/-ce zarfları doğaldır; yalnızca fazlasını azalt |
| Edilgen çatıdan kaçın | Genel özneli edilgen doğaldır; yalnızca "tarafından" çevirisini düzelt |
| Title case, Oxford comma, contractions, British/American spelling | Geçersiz |
| Flesch ve benzeri okunabilirlik puanları | Kullanma; İngilizceye göre ayarlıdır |
| Kelime sayısı normları | Türkçe eklemeli bir dildir; aynı içerik belirgin biçimde daha az kelime tutar. Karakter veya sayfa sayısıyla da izle |

## Çalışma sırası
1. Hedef metni ve `style-sheet.md` dosyasını oku.
2. Bulguları A→D kategorilerine göre satır alıntısıyla listele (en fazla 25 madde, önce en güçlü izler).
3. Kullanıcı onayından sonra düzenle. Her düzenlemede yalnızca ilgili cümleyi değiştir.
4. Değişen cümleleri "önce → sonra" biçiminde kısa bir özetle bildir.
5. Kalıcı bir üslup kararı çıktıysa (ör. "anlatıda devrik cümle yalnızca bölüm sonlarında") `style-sheet.md` dosyasına eklemeyi öner.
