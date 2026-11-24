# V3 Karar Günlüğü

V1 (KARAR_GUNLUGU.md) ve V2 (V2_KARAR_GUNLUGU.md) kararları korunur. V3 kararları W-01'den başlar.

## W-01 · Taban, dal ve koruma (2026-11-24)
- Git ile doğrulandı: V2 son commit `822d115` (origin/claude/emanet-golge-v2), V1 koruma ve V1 çalışma dalları `b608deb`. Çalışma ağacı temizdi.
- V3 dalı `claude/emanet-golge-v3` bu commit'ten açıldı. Etiket kullanılmadı (V2'de uzak sunucu etiket push'unu reddetmişti); koruma dallarla.
- V2 teslim dosyaları `teslim/v2/` altına taşındı (`git mv`, içerik aynı). V2 belgelerindeki eski yollar tarihsel kayıttır.

## W-02 · Referans paketi
- Ana paket (`IKINCI_CEKMECE_V3_01_ANA_PAKET.zip`) `referanslar/chatgpt_v3/` altına açıldı. Betik yok, otomatik çalıştırılan dosya yok.
- 02 ve 03 arşivleri (yalnızca eski tasarımlar) oturum çalışma alanına açıldı, envanterle doğrulandı, depoya eklenmedi; nihai çıktıda kullanılmaz.
- Öncelik (master prompt §9.1): master prompt ve `02_ONAYLI_METINLER/` > onaylı görseller > V2 tanıtım taslakları > arşiv.

## W-03 · Yazı tipi
- Onaylı iç tasarım PDF'si EB Garamond 12'yi WinAnsi kodlamasıyla gömüyor; bu kodlama ğ, ş, ı, İ, Ğ, Ş karakterlerini içermez (V2 örneğindeki kutucuk sorununun olası nedeni). V3'te EB Garamond, Debian/Ubuntu `fonts-ebgaramond` paketinden (SIL OFL) kuruldu ve Unicode olarak gömülecek.
