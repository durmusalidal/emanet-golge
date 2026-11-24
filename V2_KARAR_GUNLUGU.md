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

## V-03 · Kanonik kayıt temizliği (Faz 1)
- **Süre:** Yalı 1998'den beri mühürlü (Kasım 2026'da 28 yıl); Tahsin'in kayboluşu 1994 (32 yıl). Arka kapak, yayınevi sunumu, sosyal medya ve KITAP_KIMLIGI'nde "otuz iki yıldır mühürlü" ifadeleri düzeltildi. Arka kapaktaki "Bir ailenin sustuğu otuz iki yıl" doğru (susma 1994'te başlar).
- **Köln mektubu:** NESNE_TAKIBI "Mart 2002" → "Temmuz–Ağustos 2002" (metin ve ZAMAN G-15 ile uyumlu).
- **Nuri:** Karakola tek ziyaret, Pzt 21 Kasım 1994 öğleden sonra (Bölüm 9 metni: "Pazartesi karakola gittim"). G-09'daki "19 Kasım'da karakola gider" yanlıştı; Cumartesi 19 Kasım Kanlıca ve Çeliktepe ziyaretleri olarak düzeltildi.
- **Hukuki niteleme:** Plan ve süreklilik dosyalarındaki "mühür bozma" kayıtları "belge yok etme ve görevi kötüye kullanma (tereke temsilcisi sıfatıyla)" olarak güncellendi. Gerekçe: Remzi mühürsüz yan kapıdan girmiştir (Bölüm 2, 15). Bağımsız hukuki doğrulama Faz 4'te (V2_HUKUKI_GERCEKLIK).
