---
name: turkce-diyalog
description: Türkçe roman diyaloglarını doğallık, karakter sesi, hitap, sen/siz düzeyi, alt metin ve noktalama açısından denetler ve yazar. "Diyalog yapay", "konuşmalar doğal değil", "karakterler aynı konuşuyor", "hitap", "ağız/şive", "diyalog yaz" denildiğinde ya da diyalog ağırlıklı bir sahne yazılırken kullan.
---

# Türkçe diyalog

Sahne yazımında `story-skills:scene-craft` ve `story-skills:chapter-writing` ana araçtır. Bu skill onların **diyalog katmanını** Türkçeye göre tamamlar. Konuşma noktalaması için `turkce-imla` skill'ine, karakter ses kayıtları için `story-skills:character-management` skill'ine bak.

## Denetim ekseni

### 1. Karakter sesi
- Her ana karakter için `characters/<ad>.md` içinde bir **konuşma kartı** bulunmalı: söz varlığı, cümle uzunluğu, hitap alışkanlıkları, yemin ve ünlemleri, sustuğu konular, sınıf, eğitim ve bölgenin dile yansıması.
- Test: Konuşma etiketlerini sildiğinde konuşanı tanıyabiliyor musun? Tanıyamıyorsan sesler birbirine benziyor demektir.

### 2. Hitap ve sen/siz düzeyi
- Hitap sosyal ilişkiyi gösterir: abi, abla, hocam, amca, teyze, yenge, enişte, efendim, beyefendi, hanımefendi, "Ali Bey", "Ayşe Hanım", "oğlum", "kızım", "yavrum", "kardeşim".
- **Sen/siz geçişi bir olaydır.** Sizden sene geçiş ya da öfkeyle sene inme anlatıda karşılık bulmalıdır. Tutarsız geçişleri işaretle.
- İngilizce alışkanlığıyla her repliğe isimle hitap ekleme ("Ahmet, bunu bilmiyordum Ahmet").
- Büyük–küçük ilişkisi (yaş, akrabalık, iş hiyerarşisi) söz alma sırasını, söz kesmeyi ve kaçınılan konuları belirler.

### 3. Doğal konuşma
- Gerçek konuşmada eksiltili cümle, yarım bırakma, söz kesme, konudan sapma, tekrar ve geçiştirme vardır ("Neyse...", "Boş ver.", "Hadi canım!", "Yok artık.").
- Ünlem ve dolgular dönem ve karaktere uygun olmalıdır: "Vallahi", "Allah Allah", "Haydi", "Eyvah", "Ay!", "Yuh", "Oha". Hepsi karakterin yaşına, dönemine ve sınıfına uymalıdır.
- **Bilgi aktarmak için konuşma kurma.** "Biliyorsun ki on yıldır kardeşiz" türü cümleler ("as you know, Bob") yapaydır.
- "Seni seviyorum", "Özür dilerim", "Teşekkür ederim" Türkçe günlük konuşmada İngilizcedeki kadar sık ve doğrudan söylenmez. Duygu çoğu zaman eylemle, ikramla ya da sitemle gösterilir.
- Duygusal doruklarda kısa replik ve suskunluk, uzun açıklamadan güçlüdür.

### 4. Alt metin
- Her diyalog sahnesi için şu soruları sor: Karakter ne istiyor? Ne söylüyor? Ne saklıyor? Asıl konuşma çoğu zaman söylenmeyenin etrafında döner.
- "Ayıp", "elalem", "mahremiyet" gibi kavramlar Türkçe diyalogda dolaylılığı artırır. Dolaylılık yerindeyse koru.

### 5. Ağız ve şive
- Bölgesel ağızı abartıp karikatürleştirme. Birkaç işaret kelime ve tutarlı bir ses özelliği yeterlidir.
- Ağız özelliklerini konuşma kartına yaz ve tüm kitap boyunca tutarlı uygula.

### 6. Konuşma etiketi ve eylem
- Konuşma çizgisiyle (—) yazılmış diyalogda konuşan belliyse etiket gerekmez.
- "dedi" tekrarlanıyorsa etiketi eylem cümlesiyle değiştir. "Diye haykırdı", "diye fısıldadı" gibi süslü etiketleri azalt.
- Etiket ile zarf yığılmasından kaçın ("öfkeyle bağırdı").

## Çıktı biçimi
Denetimde her bulgu için şunları ver: alıntı, sorun (eksen numarası), önerilen yeni hâl. En fazla 20 bulgu, önce en etkili olanlar. Yazım modunda ise diyaloğu sahne hedefine hizmet edecek biçimde yaz ve konuşma kartlarına uy.
