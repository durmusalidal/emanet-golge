# Üçüncü taraf skill'ler: kaynaklar ve güvenlik incelemesi

Bu klasördeki plugin'ler GitHub'dan alınmış, incelenmiş ve **budanmış kopyalardır.** Yeni oturumlarda GitHub'dan güncelleme çekilmez. Güncelleme gerekiyorsa yeni sürüm aynı incelemeden geçirilip buraya elle kopyalanır.

İnceleme tarihi: 2026-11-24

| Plugin | Kaynak | Sürüm / commit | Lisans |
|---|---|---|---|
| story-skills | github.com/danjdewhurst/story-skills | 0.25.0 / 33085cc | MIT |
| author-toolkit | github.com/rhavekost/author-toolkit | 1.3.1 / b5e15ef | MIT |
| fiction-skills | github.com/robskidmore/fiction-skills | 0.4.0 / 321f179 | MIT |
| fiction | github.com/howells/fiction | 1.10.14 / 2663bcd | MIT |
| document-skills | github.com/anthropics/skills | e4bb5d9 (yalnızca docx, pdf) | Anthropic (THIRD_PARTY_NOTICES.md) |
| novel-hint (proje skill'i) | github.com/chianglianglin/novel-hint | main, 2026-11-24 | LICENSE-novel-hint |
| humanizer (proje skill'i) | github.com/blader/humanizer | 4.0.0 | MIT |

## Güvenlik bulguları
- **Hook, MCP sunucusu ve LSP:** Hiçbir plugin'de yok.
- **story-skills `story.js`:** Yerel bir Node CLI. Ağ modülü kullanmıyor (http, https, net, fetch yok). Yalnızca yerel `git` ve isteğe bağlı yerel bir PDF motoru çalıştırıyor. Güvenli. Plugin kökündeki `bin/` (eksik `src/` klasörüne bağlı) kopyalanmadı; skill'ler gömülü `story-maintenance/scripts/story.js` dosyasını kullanır.
- **howells `illustrate` ve `illustrator`:** `motif` CLI ile ücretli **fal.ai** API'sine (`FAL_KEY`) roman içeriği gönderiyor. **Çıkarıldı.**
- **howells `cover` ve `cover-artist`:** Ücretli görsel üretim modelleri için istem hazırlıyor ve WebSearch kullanıyor. **Çıkarıldı.**
- **howells `language-checker`, `naming` ve `new-project`:** WebSearch kullanıyor; sorgulara roman içeriği girebilir. **Çıkarıldı.**
- **novel-hint `daily-write`:** Kalıcı zamanlanmış görev oluşturuyor ve kota harcıyor. **Çıkarıldı.**
- **novel-hint `research`:** WebSearch ve WebFetch kullanıyor. Kalan tek araştırma aracı bu; başına gizlilik kuralı eklendi (sorguya roman metni konmaz).
- **anthropics docx ve pdf:** Python script'leri yalnızca yerel `soffice` çalıştırıyor, ağ kullanmıyor.
- **Ajan maliyeti:** howells `critique`, `review-coordinator` ve `reader-digest` paralel alt ajanlar açar (opus/sonnet). Yalnızca kilometre taşlarında kullanılır (ROMAN_WORKFLOW.md).

## Çıkarılan (görev çakışması veya kapsam dışı)
- **story-skills:** interactive-fiction, verse-craft, adaptation, publishing, research, reader-panel, editorial-review, revision-continuity, series-continuity. `line-editing`, `submission` ve `voice-style` için yalnızca referans dosyaları tutuldu (diğer skill'ler bunlara dosya yoluyla bağlı); SKILL.md dosyaları kaldırıldı.
- **author-toolkit:** story-structure, character-archetypes, fiction-workshop, narrative-nonfiction.
- **fiction-skills:** fiction-story-init, fiction-organize, fiction-outline, fiction-reconcile, fiction-touchstone, fiction-workflow, fiction-beats. Kalan denetim skill'leri klasör yapısı olmadan, salt okuma modunda çalışır.
- **howells fiction:** go, new, plan, outline, character, build, cover, illustrate, language, naming, next, reconcile, status ve fiction (yönlendirici) skill'leri; architect, character-developer, cover-artist, illustrator, language-checker, naming, new-project, next, outliner, world-builder ve writer ajanları.
- **anthropics/skills:** xlsx, pptx, example-skills, claude-api, academy-guide, discernment-nudge.

## Güncelleme yöntemi
1. Yeni sürümü scratchpad'e klonla.
2. `hooks`, `.mcp.json`, `bin/`, ağ çağrısı (`curl`, `fetch`, `http`), API anahtarı ve WebSearch/WebFetch açısından tara.
3. Yukarıdaki budamayı uygula, bu tabloyu güncelle.
4. `claude plugin marketplace update roman-araclari` ve ilgili plugin için `claude plugin update`.
