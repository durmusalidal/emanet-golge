# Roman iş akışı

Bu belge hangi aşamada hangi aracın, hangi sırayla kullanılacağını tanımlar. Her aşamada **tek birincil araç** çalışır; ek araçlar yalnızca belirtilen koşulda devreye girer. Roman master promptu (`ROMAN_MASTER_PROMPT.md`) geldiğinde, buradaki aşamalar o promptun kararlarına göre uygulanır.

## 0. Proje düzeni (tek kaynak ilkesi)

Roman tek bir kök klasörde durur: `roman/` (adı master prompta göre değişebilir). story-skills yapısı esas alınır, novel-hint hafızası onun içindeki `wiki/` klasöründe tutulur.

```
roman/
├── story.md              # kitap kimliği: language: tr, tür, bakış açısı, zaman kipi, tema
├── style-sheet.md        # Türkçe üslup ve imla kararları (turkce-imla)
├── characters/           # karakter dosyaları + konuşma kartı + iç harita
├── worldbuilding/        # mekân, kurum, dönem kararları
├── plot/                 # arklar; timeline.md → ../wiki/kronoloji.md'ye yönlendirir
├── scenes/  continuity/  glossary/
├── chapters/             # chapter-01.md, chapter-02.md, ... (+ _index.md)
├── wiki/                 # novel-hint hafızası
│   ├── hints.json / hints.md   # ipucu ve sır defteri
│   ├── kronoloji.md            # KANONİK zaman çizelgesi
│   ├── reports/                # book-bible, continuity, voice-profile, dev-edit
│   └── research/               # doğrulanmış araştırma notları
├── front-matter/  back-matter/
└── teslim/               # yalnızca nihai DOCX ve PDF
```

Kurallar:
- `_index.md` registry dosyaları elle düzenlenmez; story CLI (`node <story-maintenance>/scripts/story.js reindex`) yeniden üretir.
- Aynı bilgi iki yerde tutulmaz. Kronoloji `wiki/kronoloji.md`, sırlar ve ipuçları `wiki/hints.json`, karakter gerçekleri `characters/` klasöründe durur.

## 1. Kurulum (bir kez)
1. `story-skills:story-init`: `roman/` klasörünü kur; `story.md` dosyasına `language: tr` yaz.
2. `story-skills:premise-workshop`: master prompttan öncül ve kontrol fikri çıkar. Master prompt bu kararları zaten veriyorsa adımı atla.
3. `turkce-imla`: `style-sheet.md` kararlarını kullanıcıyla tek tek belirle (diyalog biçimi, sayılar, şapka, ağız).
4. `roman/wiki/` klasörünü oluştur, `kronoloji` skill'iyle `wiki/kronoloji.md` iskeletini kur.

## 2. Planlama
| Sıra | Araç | Çıktı |
|---|---|---|
| 1 | `story-skills:plot-structure` | Arklar, ana kırılma noktaları, bölüm planı |
| 2 | `story-skills:character-management` | Karakter dosyaları |
| 3 | `psikolojik-derinlik` | Ana karakterlerin iç haritası |
| 4 | `turkce-diyalog` | Ana karakterlerin konuşma kartları |
| 5 | `story-skills:worldbuilding` ve `kulturel-gerceklik` | Mekân, kurum ve dönem kararları |
| 6 | `/hint-suggest` ve `/hint-add` | Sırlar, ipuçları ve ödeme noktaları defteri |
| 7 | `story-skills:theme-craft` ve `story-skills:genre-craft` | Yalnızca master prompt tema ya da tür konusunda açık bırakıyorsa |

Plan kilitlenmeden önce **bir kez** denetim yap: soruya göre `fiction-skills:fiction-pressure` (öngörülebilirlik ve risk) **ya da** `fiction-skills:fiction-plausibility` (mantık).

## 3. Bölüm döngüsü (her bölüm için)
1. **Hazırlık:** `/hint-plant` ile bu bölüme düşecek ipuçlarını al, `kronoloji` ile bölümün tarih aralığını belirle.
2. **Yazım:** `story-skills:chapter-writing` (sahne düzeyinde gerekiyorsa `story-skills:scene-craft`). Diyalog ağırlıklı sahnelerde `turkce-diyalog` yazım modunda kullanılır. Plan dışına çıkan keşifçi yazımda `story-skills:discovery-drafting` kullanılır.
3. **Hafıza güncellemesi:** `/hint-resolve` (çözülen ipuçları) ve `kronoloji` (yalnızca bu bölümün olayları). story CLI ile reindex.
4. **Tek düzeltme geçişi (sıra önemlidir; her adım tek araçtır):**
   1. Sorun duyguda ya da karakterdeyse `psikolojik-derinlik`.
   2. `turkce-dogallik`: yapay zekâ ve çeviri izleri, ritim.
   3. `author-toolkit:prose-mechanics`: cümle mekaniği. Yalnızca taslak oturduysa; hâlâ büyük değişiklik bekleniyorsa atla.
5. Bölüm "taslak tamam" olarak işaretlenir. **İmla ve tipografi geçişi bu aşamada yapılmaz**, revizyonda yapılır.

Bölüm döngüsünde howells ajanları, tüm kitap denetimleri ve `fiction-skills` çalıştırılmaz. Yalnızca yazar özel bir sorun bildirirse ilgili tek araç kullanılır (aşağıdaki "Sorun → araç" tablosu).

## 4. Kilometre taşları
Kilometre taşı: her perdenin sonu (ya da yaklaşık her 5 bölüm) ve tam taslak. Her kilometre taşında **sırayla ve yalnızca bir kez**:
1. `/continuity-check`: süreklilik (novel-hint)
2. `/hint-audit`: ipucu sağlığı
3. `kronoloji`: o perdenin tüm zaman denetimi
4. `fiction-skills:fiction-gaps`: açık kalan hatlar
5. **Tek bir** bağımsız okuma, kullanıcı onayıyla:
   - Perde sonunda `fiction:review` (bölüm incelemesi). Paralel ajan açar.
   - Kitabın türüne uyan tek eleştirmen ajanı: edebî kurgu için `fiction:james-wood`, toplumsal ve çağdaş kurgu için `fiction:roxane-gay`, gerilim ve popüler kurgu için `fiction:stephen-king`, fantastik ve bilimkurgu için `fiction:ursula-le-guin`.
6. Geri bildirimler `story-skills:feedback-triage` ile önceliklendirilir.

Tam taslakta ek olarak: `/book-bible`, `/story-analysis`, `/dev-edit` ve bir kez `fiction:critique` (tam eleştiri; en pahalı adım, yalnızca kullanıcı onayıyla).

## 5. Revizyon
1. Yapısal değişiklikler (`/dev-edit` ve `feedback-triage` sonuçlarına göre): `story-skills:plot-structure` ve `story-skills:chapter-writing`.
2. Her yapısal değişiklikten sonra `kronoloji` ve `/hint-list` ile etkilenen kayıtlar güncellenir.
3. Ses tutarlılığı: `/voice-extract` (bir kez, profil üretmek için), ardından sapan bölümlerde `turkce-dogallik`.
4. Son dil geçişi: `turkce-imla`, bölüm bölüm.
5. İsteğe bağlı: `fiction:editor` ajanı. Türkçe metinde `turkce-imla` dosyasını okuyarak çalışmalıdır.

## 6. Teslim kapısı
Teslim öncesinde hepsi tamamlanmış olmalıdır:
- [ ] `/continuity-check` temiz ya da kalan maddeler kullanıcı tarafından kabul edildi
- [ ] `/hint-audit`: çözülmemiş ipucu yok ya da bilinçli olarak açık bırakıldı
- [ ] `kronoloji`: "doğrulanmadı" işaretli kayıt yok
- [ ] `turkce-imla` tüm bölümlerde tamamlandı
- [ ] `/fiction:notes`: metinde `%%NOTE%%`, `%%EDIT%%` vb. işaret kalmadı
- [ ] Kullanıcı son onayı verdi

Ardından `roman-teslim` → `document-skills:docx` → `document-skills:pdf`. İsteğe bağlı olarak arka kapak ve sunum metni için `fiction:synopsis`.

## Sorun → araç (her soru için tek araç)
| Yazarın sorusu | Araç |
|---|---|
| "Bu sahne neden çalışmıyor?" | `fiction-skills:fiction-scene` (ayrıntılı analiz için `fiction:scene-analyzer`) |
| "Bu olur mu, mantıklı mı?" | `fiction-skills:fiction-plausibility` |
| "Neler eksik, hangi hatlar açıkta?" | `fiction-skills:fiction-gaps` |
| "Öngörülebilir mi, gerilim var mı?" | `fiction-skills:fiction-pressure` |
| "Çatışma yeterince güçlü mü?" | `fiction-skills:fiction-conflict` |
| "Yapı ve yay doğru mu?" | `fiction-skills:fiction-arc` |
| "Bu ikisinin ilişkisi düz kaldı" | `fiction-skills:fiction-relationships` |
| "Karakter tutarlı mı?" | `fiction-skills:fiction-character` |
| "Karakter derinliksiz, duygu inandırıcı değil" | `psikolojik-derinlik` |
| "Dünya kuralları çelişiyor mu?" | `fiction-skills:fiction-world` |
| "Türkiye'de ya da o dönemde böyle olur mu?" | `kulturel-gerceklik` |
| "Tıkandım, sonra ne olacak?" | `fiction-skills:fiction-next` |
| "Tarih, yaş, gün tutuyor mu?" | `kronoloji` |
| "Şu bilgi daha önce nerede geçti?" | `/book-bible` raporu ya da `wiki/` araması |
| "Bakış açısı veya zaman kipi kayıyor mu?" | `fiction:voice-analyzer` |
| "Konuşmalar yapay" | `turkce-diyalog` |
| "Metin yapay ya da çeviri gibi" | `turkce-dogallik` |
| "Cümleler hantal" | `author-toolkit:prose-mechanics` |
| "İmla ve noktalama" | `turkce-imla` |

## İngilizce odaklı araçları Türkçede kullanma ilkeleri
- **story-skills:** `language: tr` ile çalışır; diyalog noktalamasını `style-sheet.md` dosyasından okur. Kelime sayısı normları ve `submission` referansları İngilizce yayın piyasasına göredir; Türkçe için bağlayıcı değildir.
- **author-toolkit:prose-mechanics:** Cümle çeşitliliği, paralellik ve tekrar denetimleri geçerlidir. Edilgen yasağı, okunabilirlik formülleri ve İngilizce kelime listeleri uygulanmaz.
- **humanizer ve avoid-ai-writing:** Yalnızca `turkce-dogallik` aracılığıyla kullanılır.
- **fiction-skills:** Kurgu mantığı dilden bağımsızdır; doğrudan kullanılır. Atıf örnekleri İngilizce kaynak verir; Türk edebiyatından karşılık önerilebilir.
- **howells ajanları:** Eleştiri İngilizce edebî ölçütlere dayanır. İstem içinde "metin Türkçedir; Türkçe edebî gelenek ve `turkce-dogallik` uyarlama tablosu geçerlidir; geri bildirimi Türkçe ver" talimatını ekle. `fiction:edit` ve `fiction:editor` İngilizce yazım denetimi yapar; Türkçe imla için `turkce-imla` dosyasını okut.
