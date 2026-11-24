# emanet-golge: Türkçe roman projesi

Bu repo profesyonel bir Türkçe romanın yazım deposudur. Ayrıntılı iş akışı **ROMAN_WORKFLOW.md** dosyasındadır; bir aşamaya başlamadan önce yalnızca o aşamanın bölümünü oku.

## Öncelik sırası
1. Aşağıdaki güvenlik ve gizlilik kuralları
2. **ROMAN_MASTER_PROMPT.md** (roman master promptu; geldiğinde tüm üslup ve içerik kararlarının esasıdır)
3. Romanın `story.md` ve `style-sheet.md` dosyaları
4. Bu dosya ve ROMAN_WORKFLOW.md
5. Üçüncü taraf skill'lerin kendi talimatları (İngilizce yazım kuralları Türkçeye mekanik olarak uygulanmaz)

Master prompt henüz eklenmediyse roman metni yazma, yalnızca hazırlık yap.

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
