# emanet-golge: Türkçe roman projesi

## ŞU ANKİ İŞ: V2 REVİZYONU (öncelikli)
- **Talimat:** `V2_MASTER_PROMPT.md`. V1'in MASTER_PROMPT.md'si ile çeliştiği yerde (sabit bölüm sayısı, eski dal, COMPLETED durumu) V2 talimatı geçerlidir. Güvenlik ve gizlilik kuralları aynen geçerlidir.
- **Çalışma dalı:** `claude/emanet-golge-v2`. V1 dalına (`claude/blissful-meitner-33vige`) ve koruma dalına (`claude/emanet-golge-v1-final`) yazma.
- **Her oturumun başında:** `V2_KILIT.md` → `V2_YAZIM_DURUMU.md` → `V2_GOREV_LISTESI.md`. V1'in COMPLETED durumu V2'nin bittiği anlamına gelmez.
- **Ölçüm:** `python3 araclar/sayim.py <dosya>` (V1 ve V2 için aynı yöntem).
- **V2 kayıtları:** `V2_KARAR_GUNLUGU.md`, `editor/v2/`. V1 teslim dosyaları `teslim/v1/` altındadır; V2 teslim dosyaları `_V2` ekiyle adlandırılır.
- Aşağıdaki V1 kuralları (bölüm dosyası biçimi, araç tablosu, Türkçe ilkeleri) V2'de de geçerlidir; "Her oturumun başında" bölümündeki V1 dosyaları yerine V2 dosyaları okunur.

Bu repo profesyonel bir Türkçe romanın yazım deposudur. Ayrıntılı iş akışı **ROMAN_WORKFLOW.md** dosyasındadır; bir aşamaya başlamadan önce yalnızca o aşamanın bölümünü oku.

## Öncelik sırası
1. Aşağıdaki güvenlik ve gizlilik kuralları
2. **MASTER_PROMPT.md** (roman master promptu: hedefler, mimari, üslup, teslim kriterleri)
3. `KARAR_GUNLUGU.md` (master planından bilinçli sapmalar) ve `plan/` dosyaları (`USLUP_REHBERI.md` kitabın style-sheet'idir)
4. Bu dosya ve ROMAN_WORKFLOW.md
5. Üçüncü taraf skill'lerin kendi talimatları (İngilizce yazım kuralları Türkçeye mekanik olarak uygulanmaz)

## Her oturumun başında
1. **YAZIM_DURUMU.md** dosyasını oku, sonra GOREV_LISTESI.md ve `sureklilik/BOLUM_OZETLERI.md` dosyalarını oku. Sohbet geçmişinden önce proje dosyalarını esas al.
2. "Sıradaki görev" satırından devam et. Tamamlanmış bölümleri yeniden yazma. Kullanıcıdan onay ya da devam komutu bekleme (master prompt, bölüm 1–2).
3. Çalışma dalı `claude/blissful-meitner-33vige`. Her bölümden sonra commit ve push yap. Force push yapma, geçmişi silme.

## Proje kuralları (master prompttan)
- Proje yapısı master promptun 4. bölümündedir: `plan/`, `bolumler/`, `sureklilik/`, `editor/`, `pazarlama/`, `teslim/`. ROMAN_WORKFLOW.md'deki `roman/` ve `wiki/` yapısının yerine bu yapı kullanılır (KARAR_GUNLUGU K-11).
- Bölüm dosyalarında **yalnızca roman metni** bulunur: ilk satır `# N. Başlık`, sahne geçişleri `* * *`. Notlar, kelime sayıları ve yorumlar başka dosyalara yazılır.
- Kelime sayısı `python3 araclar/durum.py` ile hesaplanır ve YAZIM_DURUMU.md tablosuna yazılır. Tahmin edilmez.
- Kronoloji: `plan/ZAMAN_CIZELGESI.md`; ipuçları: `plan/IPUCLARI_VE_KARSILIKLARI.md`; roman hafızası: `sureklilik/`.
- Yazar adı uydurulmaz, yayınevine ya da üçüncü kişilere hiçbir şey gönderilmez, sahte okur yorumu ve satış verisi üretilmez.

## Güvenlik ve gizlilik
- Roman metnini, karakter adlarını ve olay örgüsünü harici servislere gönderme: web arama sorguları, çevirmenler, görsel üreticiler, Artifact, Drive, e-posta. Kullanıcı açıkça isterse gönderebilirsin. Roman yalnızca bu özel repoya commit edilir.
- Ücretli API, görsel üretimi (fal.ai, motif vb.) ve API anahtarı gerektiren araç kullanma.
- Araştırma gerekiyorsa yalnızca `/research` skill'ini kullan; sorguya yalnızca genel konuyu yaz.
- Yeni üçüncü taraf skill ya da plugin eklemeden önce `.claude/marketplace/KAYNAKLAR.md` dosyasındaki inceleme adımlarını uygula.

## Görev dağılımı (her iş için tek araç)
| İş | Birincil araç | Ne zaman ek araç |
|---|---|---|
| Roman hafızası, ipucu defteri, süreklilik | novel-hint: `/hint-*`, `/book-bible`, `/continuity-check`, `/story-analysis`, `/voice-extract`, `/dev-edit` | — |
| Kronoloji, tarih ve yaş hesabı | `kronoloji` (wiki/kronoloji.md) | Değişiklik büyükse `/continuity-check` |
| Proje kurulumu, sahne, bölüm, karakter, olay örgüsü, dünya | `story-skills:*` (`story-init`, `scene-craft`, `chapter-writing`, `character-management`, `plot-structure`, `worldbuilding`) | — |
| Edebî dil ve anlatım kalitesi | `author-toolkit:prose-mechanics` | — |
| Yapay zekâ izi ve doğallık | `turkce-dogallik` (humanizer ve avoid-ai-writing'in Türkçe uyarlaması) | humanizer ve avoid-ai-writing'i doğrudan yalnızca kullanıcı isterse kullan |
| Diyalog | `turkce-diyalog` | — |
| İmla, noktalama, tipografi | `turkce-imla` | — |
| Kültürel ve dönemsel gerçeklik | `kulturel-gerceklik` | — |
| Psikolojik derinlik | `psikolojik-derinlik` | — |
| Kurgu denetimi (mantık, boşluk, gerilim, çatışma, yay) | `fiction-skills:*` (sorunun türüne uyan **tek** skill) | — |
| Bağımsız editörlük ve eleştiri | `fiction:*` ajanları | Yalnızca kilometre taşlarında ya da kullanıcı isterse |
| Nihai teslim | `roman-teslim` → `document-skills:docx` / `document-skills:pdf` | — |

## Kota ve verim kuralları
- Skill'leri aynı anda çalıştırma. Bir iş için tablodaki tek aracı seç. Aynı metne aynı türden iki denetimi art arda uygulama.
- Tüm kitabı yeniden okuma. Bağlamı `wiki/` (novel-hint) dosyalarından ve story CLI'ın `context` paketinden al. Yalnızca hedef bölümü oku.
- Paralel ajan açan araçlar (`fiction:critique`, `fiction:review-coordinator`, `fiction:reader-digest`) yalnızca ROMAN_WORKFLOW.md'deki kilometre taşlarında ve kullanıcı onayıyla çalışır.
- Denetim çıktıları kısa olmalıdır: en güçlü bulgular, alıntı ve tek somut öneri.

## Türkçe ilkeleri
- Metin dili Türkçedir (`story.md` içinde `language: tr`). Kullanıcıyla iletişim de Türkçedir.
- Anlatıcı sesini, devrik cümleyi, ikilemeleri, konuşma çizgisini ve bilinçli üslup tercihlerini "düzeltme".
- İngilizce kuralları (said, -ly zarf yasağı, edilgen yasağı, Oxford comma, Flesch, kelime sayısı normları) Türkçeye uygulamadan önce `turkce-dogallik` içindeki uyarlama tablosuna bak.

## Kurulum (bilgi)
- Proje skill'leri `.claude/skills/` klasöründe, repoyla birlikte her oturumda yüklenir.
- Plugin'ler `.claude/marketplace/` klasöründe incelenmiş kopyalar olarak durur ve `.claude/settings.json` içinde etkinleştirilir. Yeni bulut container'ında kurulumu ortamın setup script'i yapar.
- Bir oturumda plugin skill'leri görünmüyorsa: `.claude/marketplace/KURULUM.md`.
