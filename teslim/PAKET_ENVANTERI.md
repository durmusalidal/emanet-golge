# Paket Envanteri

| Paket | Boyut (bayt) | SHA-256 |
|---|---:|---|
| `IKINCI_CEKMECE_FINAL_TESLIM.zip` | 24711427 | `28d0b352fbefaba3df01449132bce2d8fe66183c6c99031b79c900207821d45f` |

- Sınır: 30.000.000 bayt. Paket sınırın altında.
- `unzip -t`: hata yok (CRC). Yollar göreli; mutlak yol ya da `..` yok.
- İçerik: 46 dosya (`PAKET_ENVANTERI.txt` dahil). Envanter her öğenin boyutunu ve SHA-256 değerini verir. Arşiv açılıp bütün öğeler envanterle karşılaştırıldı; hepsi eşleşti. Paketteki her dosya depodaki kaynağıyla bayt bayt aynı (`cmp`).
- ZIP, depo geçmişini şişirmemek için depoya konmadı; kullanıcıya doğrudan gönderildi. Aynı içerik bu daldan yeniden üretilebilir (`araclar/v4_teslim.sh`, ardından aynı dosya listesiyle zip).
