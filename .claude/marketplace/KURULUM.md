# Plugin kurulumu ve kalıcılık

| Bileşen | Yer | Yeni oturumda nasıl yüklenir |
|---|---|---|
| Proje skill'leri (novel-hint, humanizer, Türkçe skill'ler) | `.claude/skills/` | Repoyla birlikte gelir, otomatik yüklenir |
| Plugin'ler (story-skills, author-toolkit, fiction-skills, fiction, document-skills) | `.claude/marketplace/` | Bulut ortamının setup script'i Claude başlamadan önce kurar |
| Plugin etkinleştirme | `.claude/settings.json` | Repoyla birlikte gelir |

Plugin dosyaları repoda durur, ama Claude Code plugin'leri kullanıcı dizinine (`~/.claude/plugins`) kurulmuş olarak arar. Bu dizin her yeni bulut container'ında boştur. Bu yüzden ortamın setup script'i her oturum başında şunu çalıştırır:

```bash
R=emanet-golge
if [ -d "$R/.claude/marketplace" ]; then
  C=$(command -v claude || echo /opt/claude-code/bin/claude)
  (cd "$R" && "$C" plugin marketplace add ./.claude/marketplace --scope project &&
   for p in story-skills author-toolkit fiction-skills fiction document-skills; do
     "$C" plugin install "$p@roman-araclari" --scope project || echo "roman-araclari: $p kurulamadi"
   done
   git checkout -- .claude/settings.json) || echo "roman-araclari: kurulum basarisiz"
else
  echo "roman-araclari: $R/.claude/marketplace yok (klonlanan dal araclari icermiyor); kurulum atlandi"
fi
exit 0
```

- Kurulum ağ gerektirmez; her şey repodaki kopyadan kurulur.
- Komutlar tekrar çalıştırıldığında hata vermez.
- Script her zaman 0 koduyla biter, böylece bir hata oturumun açılmasını engellemez. Hata ayrıntısı kurulum çıktısına yazılır.
- Araçlar `main` dalında olmalıdır. Yeni oturumlar varsayılan olarak `main` dalını klonlar.

## Elle kurulum (setup script çalışmadıysa)
Repo kökünde yukarıdaki parantez içindeki komutları çalıştırın, sonra **yeni bir oturum açın**. Plugin skill'leri oturum başında yüklenir.

## Doğrulama
```bash
claude plugin list
```
Beş plugin `@roman-araclari` olarak listelenmeli ve `enabled` durumunda olmalıdır.
