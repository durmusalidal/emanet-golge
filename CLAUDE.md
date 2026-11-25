# emanet-golge: Türkçe roman projesi

## KİTAP ÜRETİMİ: TAMAMLANDI (BOOK_PRODUCTION_COMPLETED, 2026-11-25). Yeni iş için kullanıcı talimatı beklenir.
- **Dal:** `claude/ikinci-cekmece-kitap-uretim`. **Talimat:** `KITAP_URETIM_PROMPT.md`. **Durum:** `URETIM_DURUMU.md`.
- Roman metni (`teslim/IKINCI_CEKMECE_FINAL.md`, `bolumler/`) değiştirilmez. Çıktılar `uretim/`, kayıtlar `editor/uretim/`.
- V1–V4 dallarına yazma.

## V4 FINAL: TAMAMLANDI (V4_EDITORIAL_COMPLETE / PUBLICATION_CANDIDATE, 2026-11-25). Yeni iş için kullanıcı talimatı beklenir.
- **Dal:** `claude/ikinci-cekmece-v4-final`.
- **Talimat:** `V4_MASTER_PROMPT.md`.
- **Oturum başında oku:** `V4_KILIT.md` → `V4_YAZIM_DURUMU.md` → `V4_GOREV_LISTESI.md`.
- **Commit:** `araclar/v4_commit.sh`.
- **Kayıtlar:** `editor/v4/`.
- V1, V2 ve V3 dallarına yazma.

## V3 REVİZYONU: TAMAMLANDI (V3_COMPLETED, 2026-11-24). Yeni iş için kullanıcı talimatı beklenir; V3 dalını yeniden açma.
- **Talimat:** `V3_MASTER_PROMPT.md`. V1/V2 talimatlarıyla çeliştiğinde V3 geçerlidir. Güvenlik ve gizlilik kuralları aynen geçerlidir.
- **Çalışma dalı:** `claude/emanet-golge-v3`. V2 (`claude/emanet-golge-v2`), V1 koruma (`claude/emanet-golge-v1-final`) ve V1 çalışma (`claude/blissful-meitner-33vige`) dallarına yazma.
- **Her oturumun başında:** `V3_KILIT.md` → `V3_YAZIM_DURUMU.md` → `V3_GOREV_LISTESI.md`. V2'nin COMPLETED durumu V3'ün bittiği anlamına gelmez.
- **Yayın kimliği (onaylı):** *İkinci Çekmece*, Durmuş Ali Dal. İthaf, biyografi, arka kapak ve künye taslağı: `referanslar/chatgpt_v3/02_ONAYLI_METINLER/` (aynen kullanılır). Onaylı görseller: `referanslar/chatgpt_v3/01_ONAYLI_TASARIM/`. `90_ARSIV` nihai çıktıda kullanılmaz.
- **Kayıtlar:** `V3_KARAR_GUNLUGU.md`, `editor/v3/`. V2 teslimleri `teslim/v2/`; V3 teslimleri `_V3` ekiyle. Commit: `araclar/v3_commit.sh`.
- **Dış araştırma:** Yalnızca genel, anonim konu sorgularıyla (roman metni, karakter adı, olay örgüsü sorguya yazılmaz).
- Aşağıdaki V1 kuralları (bölüm dosyası biçimi, araç tablosu, Türkçe ilkeleri) V3'te de geçerlidir.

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
