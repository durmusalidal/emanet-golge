---
name: kulturel-gerceklik
description: Türkiye ve Türkçe konuşulan coğrafyalarda geçen roman sahnelerinde kültürel, toplumsal, kurumsal ve dönemsel gerçekçiliği denetler; anakronizm ve yabancı (çeviri) kültür izlerini yakalar. "Gerçekçi mi", "o dönemde böyle mi", "anakronizm", "kültürel hata", "Türkiye'de böyle olmaz" denildiğinde ya da yeni bir mekân/dönem kurulurken kullan.
---

# Kültürel ve dönemsel gerçeklik

Dünya kurgusunun genel tutarlılığı için `fiction-skills:fiction-world`, kurulum için `story-skills:worldbuilding` kullanılır. Bu skill onlara **Türkiye'ye özgü gerçeklik katmanını** ekler.

## Gizlilik kuralı
Araştırma gerekirse novel-hint'in `/research` skill'ini kullan, ama **arama sorgusuna roman metninden cümle, karakter adı ya da olay örgüsü koyma.** Yalnızca genel konu yaz ("1999 Marmara depremi sonrası çadırkent düzeni", "1980'lerde Anadolu'da nikâh işlemleri"). Doğrulanamayan bilgiyi "doğrulanmadı" diye işaretle; uydurma.

## Denetim eksenleri

1. **Dönem ve anakronizm:** Teknoloji (telefon türü, internet, sosyal medya), para birimi ve fiyatlar (2005'te YTL'ye geçiş, enflasyon dönemleri), markalar, şarkılar, diziler, gündelik dil ("hocam", "kanka" gibi kelimelerin yaygınlaştığı dönem), giyim ve araçlar.
2. **Kurumlar ve süreçler:** Polis ile jandarma ayrımı (şehir merkezi / kırsal alan), muhtarlık, nüfus müdürlüğü, adliye ve mahkeme işleyişi, savcılık, askerlik ve yoklama, okul sistemi (dönemine göre ortaokul/lise yapısı), hastane ve SGK, tapu, belediye.
3. **Gündelik yaşam:** Öğün düzeni ve kahvaltı kültürü, misafirlik ve ikram, komşuluk, çay ve kahve ritüelleri, toplu taşıma ve ulaşım süreleri, mahalle ve semt dokusu, iklim ve mevsim.
4. **Geçiş ritüelleri:** Doğum (kırkı çıkmak), sünnet, söz–nişan–kına–düğün, askere uğurlama, cenaze (çoğunlukla hızlı defin, taziye, helva, mevlit, yedisi, kırkı, elli ikisi), bayram ziyaretleri ve el öpme.
5. **İnanç ve gelenek:** İbadet vakitleri, Ramazan, iftar ve sahur, Kadir Gecesi, kandiller. Bunlar **saygıyla ve karakterin kendi bakışıyla** işlenmelidir. İnanç pratiklerini karikatürleştirme ve yanlış aktarma.
6. **Toplumsal dokular:** Aile hiyerarşisi, akrabalık terimleri (amca/dayı, hala/teyze ayrımı, yenge, enişte, bacanak, görümce, elti), "elalem ne der" baskısı, namus ve mahremiyet kavramları (klişeye düşmeden, karakter merkezli işlenmeli), sınıf, kır–kent göçü, kuşak farkları.
7. **Coğrafya:** İlçe, semt, sokak, yön ve mesafe tutarlılığı, bölgesel mutfak, ağız ve iklim.
8. **Yabancı kültür sızıntısı:** Amerikan ya da İngiliz roman alışkanlıkları ("arka bahçedeki çit", "şerif", "lise balosu", "kahvaltıda pankek", her şeyi çözen "terapist", "dolabından iskelet çıkması" gibi deyim çevirileri). Bunlar karakterin dünyasına uymuyorsa işaretle.

## Takvim ve tarih
Dini bayramlar her yıl yaklaşık 10–11 gün öne kayar. Sahne belirli bir yıl ve bayramla eşleşiyorsa tarihi `kronoloji` skill'iyle doğrula. Doğrulayamıyorsan "doğrulanmadı" diye not düş.

## Çıktı
Bulguları üç derecede ver: **Hata** (gerçeğe aykırı), **Şüpheli** (doğrulanmalı) ve **Zenginleştirme** (sahneyi daha gerçek kılacak somut ayrıntı önerisi; yalnızca istenirse). Doğrulanmış dönem bilgisini `wiki/research/` klasörüne, kitap için verilmiş kararları `worldbuilding/` klasörüne kaydetmeyi öner.
