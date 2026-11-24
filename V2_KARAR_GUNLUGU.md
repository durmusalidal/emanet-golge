# V2 Karar Günlüğü

V1 kararları `KARAR_GUNLUGU.md` dosyasında (K-01…K-15) korunur. V2 kararları V-01'den başlar.

## V-01 · Sürüm koruma ve dal (2026-11-24)
- V1 tamamlanma commit'i `ec5a70d` doğrulandı; `b608deb` yalnızca YAZIM_DURUMU.md'de tek satır farklı.
- Etiketler (`v1.0`→b608deb, `v1.0-teslim`→ec5a70d) yerelde oluşturuldu; uzak sunucu etiket push'unu reddetti ("remote end hung up").
- Koruma, ortamın izin verdiği `claude/` önekli bir dalla sağlandı: `claude/emanet-golge-v1-final` (b608deb). V1 çalışma dalı `claude/blissful-meitner-33vige` de dokunulmadan kalır.
- V2 çalışma dalı: `claude/emanet-golge-v2`.
- V1 teslim dosyaları `teslim/v1/` altına taşındı (git mv; içerik değişmedi). V2 teslim dosyaları `_V2` ekiyle adlandırılacak.

## V-02 · Ölçüm yöntemi
- `araclar/sayim.py`: Yöntem A (V1 proje sayımı) ve Yöntem B (boşlukla bölünen, yalnızca noktalama olan parçalar ve başlıklar hariç). İfade sıklıkları tam kelime sınırıyla sayılır. V1 değerleri kullanıcının bildirdiği değerlerle birebir uyuşuyor; V2 de aynı betikle ölçülecek.
