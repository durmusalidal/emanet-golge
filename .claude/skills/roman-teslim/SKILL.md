---
name: roman-teslim
description: Tamamlanmış Türkçe romanı nihai teslim için DOCX ve PDF olarak derler; Türkçe karakter, tipografi ve yayınevi dosya biçimi kurallarını uygular. Yalnızca "teslim", "DOCX/Word çıktısı", "PDF çıktısı", "yayınevine gönderilecek dosya", "son dosya" denildiğinde kullan. Taslak aşamasında kullanma.
---

# Nihai teslim (DOCX ve PDF)

Bu skill, Anthropic'in `document-skills:docx` ve `document-skills:pdf` skill'lerini Türkçe roman teslimi için yönlendirir. Önce ilgili SKILL.md dosyasını oku ve oradaki araçları kullan. Bu dosya yalnızca kitap düzeyindeki kararları ekler.

## Ön koşullar (teslim kapısı)
Teslimden önce ROMAN_WORKFLOW.md'deki "Teslim kapısı" listesi tamamlanmış olmalıdır. Eksik madde varsa kullanıcıya bildir ve onay almadan derlemeye geçme.

## Kaynak sırası
`chapters/` klasöründeki bölümler `chapters/_index.md` sırasıyla birleştirilir. Ön ve arka sayfalar (iç kapak, ithaf, epigraf, teşekkür) varsa `front-matter/` ve `back-matter/` klasörlerinden alınır. Markdown ön bilgisi (frontmatter), `%%NOTE%%` işaretleri ve yorumlar çıktıya girmez. Bunları `/fiction:notes` ile önceden temizle.

## DOCX (yayınevi / editör dosyası)
- A4 sayfa, 2,5 cm kenar boşlukları
- Gövde yazı tipi Times New Roman (ya da Türkçe karakterleri tam destekleyen eşdeğer bir yazı tipi), 12 punto, 1,5 satır aralığı
- Paragraf girintisi ilk satırda 1 cm. Bölüm başındaki ilk paragrafta girinti yoktur. Paragraflar arasında boşluk bırakılmaz
- Her bölüm yeni sayfada başlar, bölüm başlıkları Başlık 1 stilindedir
- Sahne geçişi ortalanmış `* * *` işaretiyle gösterilir
- Sayfa numarası alt ortada, üst bilgide yazar soyadı ve kitap adı
- Belge dili Türkçe (tr-TR) olarak ayarlanır. Böylece Word'ün yazım denetimi ve heceleme Türkçe çalışır
- Konuşma çizgisi (—) ve tırnaklar style-sheet kararına göre tipografik karakterle yazılır

## PDF (okuma / baskı provası)
- Önce DOCX üretilir, sonra yerel LibreOffice (`soffice --headless --convert-to pdf`) ile PDF'e çevrilir. Harici bir servis kullanılmaz.
- Bulut container'ında Times New Roman yüklü değildir. LibreOffice onun yerine ölçüleri birebir aynı olan **Liberation Serif** yazı tipini kullanır. Sayfa düzeni değişmez, ama PDF'te yazı tipi adı böyle görünür. Kullanıcıya bunu bildir.
- Yazı tipleri PDF'e gömülür. Doğrulama için `pdffonts` çıktısında "emb yes" görülmelidir.
- Türkçe karakter testi yapılır: çıktıda "ğ Ğ ı İ ş Ş ç Ç ö Ö ü Ü â î û" doğru görünmelidir. Metin çıkarılıp (`pdftotext`) kaynakla karşılaştırılır.

## Doğrulama
1. Bölüm sayısı ve sırası `_index.md` ile uyuşmalıdır.
2. Kelime ve karakter sayısı kaynakla karşılaştırılır (±%1).
3. İlk, orta ve son sayfalar görsel olarak kontrol edilir (sayfa görüntüsü alınarak).
4. Çıktılar `teslim/` klasörüne `<kitap-adi>_<YYYY-MM-DD>.docx` ve `.pdf` adlarıyla yazılır.

## Gizlilik
Roman dosyası Artifact, Google Drive, e-posta ya da başka bir bağlayıcıya **kullanıcı açıkça istemedikçe** yüklenmez. Çevrimiçi dönüştürücü ve ücretli API kullanılmaz.
