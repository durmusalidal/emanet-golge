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

## W-04 · Bölüm 1/17 örnek geçişi: koru
- V2/V3 karşılaştırmasında V3 lehine karar verildi; ilkeler kitap geneline yalnızca tespit edilen yerlerde uygulandı (`editor/v3/DIL_DOGALLIK.md`).

## W-05 · Leyla'nın statüsü (Bl. 12 ↔ 18)
- V2 "askıya alındım" diyordu. V3'te ilk düzeltme ("ret kabul edildi") Bl. 18'deki ret kararının reddiyle çelişti.
- Son hâli: Bl. 12'de ret talebi karara bağlanana kadar dosyada iş yapamaz; Bl. 18'de talep reddedilir, Leyla kendi isteğiyle çekilir. Listeden çıkarma bölge kurulunun işi olarak ayrı tutuldu (6754 s. K. m.13).

## W-06 · Reddedilen öneri: "Yarım olduğu için eksik değildir."
- Bağımsız okuma bu cümleyi vecize olarak silmeyi önerdi.
- Korundu, çünkü "Eksiksiz teslim aldım" kurgusunun karşılığıdır, Cihan'ın resmî bir forma yazdığı ilk kişisel cümledir ve Bl. 20'deki "Bitmemiştir" bu cümleyle yankılanır.

## W-07 · Kartal tayini
- Kartal, Feridun'un Bl. 12'deki önerisiydi. Adliyeyi değiştirmek yerine Cihan'ın bunu fark edip yine de seçmesi tercih edildi. Bu, sonun ahlaki dengesini açık eder: "Değiştirmedim."

## W-08 · PDF dizgisi
- Chromium (Playwright) ile CSS @page dizgisi yapıldı. Sayfa başlıkları, folyolar ve sağ sayfadan bölüm açılışı pypdf ve reportlab katmanıyla eklendi.
- Chromium Türkçe heceleme yapmadığı için TDK hece kuralına göre yumuşak tire ekleyen bir hecelemeci yazıldı (`araclar/v3_derle_pdf.py`, `hecele`). Satır sonunda en az iki harf, satır başında en az üç harf kalır.
- PDF metin katmanında yumuşak tireler bulunur. Doğrulayıcı bunları ayıklayarak karşılaştırır.

## W-09 · Tam kapak ön izlemesi
- Onaylı tam kapaktaki eski arka kapak yazısı finali açık ettiği için ön izlemede aynı zemin dokusuyla örtüldü. Yerine onaylı metin ve slogan EB Garamond ile dizildi.
- Yeni kapak üretilmedi; ön kapak ve sırta dokunulmadı.
