# İkinci Çekmece: Kitap Üretimi Teslim Paketi

**Durum: BOOK_PRODUCTION_COMPLETED.** Dijital kitap ve matbaa dosyaları üretildi ve doğrulandı. Bu, kitabın hukuken ya da ticari olarak yayıma hazır olduğu anlamına gelmez. Kalan insan işleri: `05_KALITE_KONTROL/YAYIN_ONCESI_KALAN_ISLER.md`.

## 01_TAM_KITAP: okumak ve paylaşmak için
| Dosya | Ne |
|---|---|
| `IKINCI_CEKMECE_TAM_KITAP.pdf` | Kapaklı tam kitap (216 s.): ön kapak, yarım başlık, iç kapak, künye, ithaf, önsöz taslağı, 20 bölüm, arka kapak. İki sayfalı görünümde açılır. |
| `IKINCI_CEKMECE_ONSOZSUZ.pdf` | Önsözsüz okuma PDF'i (210 s., kapaksız). **Editoryal öneri bu sürümdür.** |
| `IKINCI_CEKMECE.epub` | EPUB 3; okur yazı tipini, boyutunu ve temayı değiştirebilir. epubcheck: hatasız. |
| `IKINCI_CEKMECE_KITAP.docx` | Kitap tasarımına yakın, düzenlenebilir Word dosyası (önsözlü). |
| `IKINCI_CEKMECE_MUSVEDDE.docx` | Yayınevi ve editörler için sade müsvedde (A4, önsözsüz). |
| `IKINCI_CEKMECE_KITAP.md` | Ön sayfalar ve kanonik roman metni (Markdown). |
| `E_KITAP_KAPAGI.jpg` | E-kitap kapağı (1600 × 2400 px). |

## 02_MATBAA: matbaa için (baskıya hazır değildir)
İç blok PDF'i, tam kapak PDF'i (sırt 10 mm varsayım), ön kapak, arka kapak, sırt ve tam kapak PNG'leri, `BASKI_OZELLIKLERI.md` (sırt hesapları), `MATBAA_BRIEF.md` (eksikler: CMYK, PDF/X, çözünürlük, kâğıt).

## 03_YAYIN_METINLERI
Önsöz taslağı (**yazarın onayını bekliyor**), ithaf, arka kapak, künye taslağı, sinopsis, yayınevi sunumu, başvuru mektubu, yapay zekâ beyanı ve telif notu. Biyografi yok.

## 04_TANITIM
Ayraç (`ayrac/`: PDF + iki yüz), maketler (`maketler/`: gerçek kapaktan 3D kitap, ön-arka kapak, iç sayfalar), sosyal medya görselleri (`sosyal_medya/`; afiş için yalnızca `11_Tanitim_Afisi_FINAL.png`), tanıtım metinleri, fragman senaryosu.

## 05_KALITE_KONTROL
Nihai üretim raporu, metin bütünlüğü, PDF mizanpaj, EPUB doğrulama, kapak teknik kontrolü, yayın öncesi kalan işler, doğrulayıcı çıktısı, glif testi, 216 sayfalık temas sayfaları, `DOSYA_ENVANTERI.md`.

## Hiçbir şey gönderilmedi
Kitap yayımlanmadı, hiçbir yayınevine ya da platforma gönderilmedi. ISBN, yayınevi, barkod ve © ibaresi uydurulmadı.
