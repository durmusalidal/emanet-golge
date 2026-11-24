---
name: turkce-imla
description: Türkçe roman metninde TDK yazım ve noktalama kurallarını, diyalog noktalamasını ve tipografiyi denetler; kitabın style-sheet.md kararlarını uygular. "İmla", "yazım hatası", "noktalama", "TDK", "redaksiyon", "son okuma", "düzelti" denildiğinde ya da teslim öncesinde kullan.
---

# Türkçe imla, noktalama ve tipografi

`fiction:edit` ve `fiction:editor` İngilizce yazım kurallarına göre çalışır. Türkçe imla denetiminde **bu skill esastır**. Howells editörü Türkçe metinde kullanılacaksa ona bu dosyayı okut.

Temel kaynak TDK Yazım Kılavuzu'dur. Emin olmadığın bir kural uydurma; madde olarak işaretle ve kullanıcıya sor. Roman metnini doğrulama için harici servislere gönderme.

## Kitap kararları: style-sheet.md
Kitap başında `style-sheet.md` içinde şu kararlar kaydedilir ve sonraki tüm denetimler bunlara uyar:
- `language: tr` (story.md içinde)
- Diyalog biçimi: **konuşma çizgisi (—) ile yeni satır** ya da **tırnak ("...")**. Varsayılan öneri konuşma çizgisidir.
- İç ses ve düşünce: italik ya da tırnaksız serbest dolaylı anlatım
- Sayılar: yazıyla ya da rakamla (romanlarda konuşma içinde yazıyla yazmak yaygındır)
- Şapkalı harf politikası (anlam ayırt eden: kâr/kar, hâlâ/hala, âdet/adet, âlem/alem)
- Ağız ve şive yazımı
- Yabancı kelimelerin italik olup olmayacağı

## Denetim listesi

### Bitişik ve ayrı yazım
- Bağlaç olan **de/da** ayrı yazılır, hâl eki olan bitişik yazılır. Ünsüz uyumu yalnızca ekte olur (-ta/-te).
- Bağlaç olan **ki** ayrı yazılır. Kalıplaşmış olanlar bitişiktir: belki, çünkü, sanki, oysaki, hâlbuki, mademki, meğerki. İlgi eki olan **-ki** bitişik yazılır (evdeki, yarınki).
- Soru eki **mı/mi/mu/mü** ayrı yazılır, kendinden sonraki ekler ona bitişir: "Geliyor musun?"
- "her şey", "bir şey" ayrı; "hiçbir", "birçok", "birkaç", "herhangi", "herkes" bitişik yazılır.
- Birleşik fiiller: ses düşmesi ya da türemesi varsa bitişik (kaybolmak, hissetmek, affetmek), yoksa ayrı (yardım etmek, karar vermek).

### Büyük harf ve kesme işareti
- Özel adlara gelen ekler kesme işaretiyle ayrılır: İstanbul'da, Ayşe'nin. Kurum adlarına gelen ekler de ayrılır.
- Unvanlar ve hitaplar addan sonra büyük harfle yazılır: Ayşe Hanım, Ali Bey, Doktor Kemal.
- Ay ve gün adları belirli bir tarihi bildiriyorsa büyük harfle yazılır ("29 Ekim 1923 Pazartesi"), bildirmiyorsa küçük harfle ("ekimde", "her pazartesi").
- Bayram ve gece adları büyük harfle yazılır: Ramazan Bayramı, Kadir Gecesi.
- I/ı ve İ/i dönüşümü: büyük harfe çevrilen metinlerde "İ" kullanılmalıdır.

### Noktalama
- **Konuşma çizgisi:** Satır başında "—" ve ardından boşluk gelir. Etiket ayrımı: "— Yarın gelirim, dedi Ayşe."
- Tırnaklı diyalogda kitap içinde tek bir sistem kullanılmalıdır.
- Üç nokta (...) yarım bırakılan söz için kullanılır. Ünlem ve soru imlerini yığma ("?!" en fazla nadiren).
- Sıralı cümleler arasında virgül/noktalı virgül dengesi; "ve"den önce virgül konmaz (İngilizce Oxford comma alışkanlığı).
- Saat yazımı noktayla yapılır: 14.30. Sıra sayısı: 3. veya üçüncü.

### Sık karıştırılanlar
yalnız (yanlız değil), yanlış (yalnış değil), herkes (herkez değil), birkaç, kirpik, şoför, sürpriz, entelektüel, eşofman, orijinal, laboratuvar, egzoz, meyve, kompozisyon, -ebilmek (yapabilmek), "hâlâ" (still) / "hala" (aunt).

### Tipografi
- Düz tırnak yerine tipografik tırnak ya da konuşma çizgisi kullanılmalıdır (style-sheet kararına göre).
- Kısa çizgi (-), orta çizgi (–) ve uzun çizgi (—) birbirine karıştırılmamalıdır.
- Çift boşluk, satır sonu boşluğu ve bölüm başlığı biçimi kitap boyunca tutarlı olmalıdır.

## Çalışma biçimi
1. Önce `style-sheet.md` dosyasını oku.
2. Bölüm bölüm ilerle. Bulguları satır alıntısı ve kural adıyla listele.
3. Mekanik ve kesin düzeltmeler (de/da, ki, mi, kesme işareti) toplu onayla uygulanabilir. Üslup etkileyen düzeltmeler (noktalama ritmi, devrik cümle) tek tek sorulur.
4. Ağız ve şive yazımını imla hatası sayma. Yalnızca style-sheet'e aykırıysa işaretle.
