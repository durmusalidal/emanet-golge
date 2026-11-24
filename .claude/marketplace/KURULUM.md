# Plugin kurulumu ve kalıcılık

| Bileşen | Yer | Yeni oturumda nasıl yüklenir |
|---|---|---|
| Proje skill'leri (novel-hint, humanizer, Türkçe skill'ler) | `.claude/skills/` | Repoyla birlikte gelir, otomatik yüklenir |
| Plugin'ler (story-skills, author-toolkit, fiction-skills, fiction, document-skills) | `.claude/marketplace/` | Bulut ortamının setup script'i Claude başlamadan önce kurar |
| Plugin etkinleştirme | `.claude/settings.json` | Repoyla birlikte gelir |

Plugin dosyaları repoda durur, ama Claude Code plugin'leri kullanıcı dizinine (`~/.claude/plugins`) kurulmuş olarak arar. Bu dizin her yeni bulut container'ında boştur. Bu yüzden ortamın setup script'i her oturum başında şunu çalıştırır:

```bash
if [ -d emanet-golge/.claude/marketplace ]; then
  (cd emanet-golge && export PATH="$PATH:/opt/node22/bin" &&
   claude plugin marketplace add ./.claude/marketplace --scope project &&
   for p in story-skills author-toolkit fiction-skills fiction document-skills; do
     claude plugin install "$p@roman-araclari" --scope project; done;
   git checkout -- .claude/settings.json) || echo "roman-araclari kurulumu basarisiz"
fi
```

Kurulum ağ gerektirmez; her şey repodaki kopyadan kurulur.

## Elle kurulum (setup script çalışmadıysa)
Repo kökünde yukarıdaki parantez içindeki komutları çalıştırın, sonra **yeni bir oturum açın**. Plugin skill'leri oturum başında yüklenir.

## Doğrulama
```bash
claude plugin list
```
Beş plugin `@roman-araclari` olarak listelenmeli ve `enabled` durumunda olmalıdır.
