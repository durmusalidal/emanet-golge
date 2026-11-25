# İkinci Çekmece: V4 Final Raporu

Durmuş Ali Dal · Tarih: 25.11.2026 · Dal: `claude/ikinci-cekmece-v4-final` (taban: V3, b9cc916)

**Durum: V4_EDITORIAL_COMPLETE / PUBLICATION_CANDIDATE.** Editoryal çalışma tamamlandı; kitap yayın adayıdır. Yayına hazır (PUBLISH_READY) değildir: insan okur, editör ve uzman okuması yapılmadı, ISBN ve matbaa dosyaları yok (§7).

Bu çalışma yapay zekâ destekli bir editörlük geçişidir. Metnin kaynağını gizlemeye ya da bir yapay zekâ dedektörünü geçmeye yönelik bir şey yapılmadı; roman hiçbir dedektöre yüklenmedi. Amaç, okurun takılacağı kalıpları, tekrarları, mantık ve hukuk boşluklarını gidermekti.

## 1. Kapsam ve korunanlar

- Yeni karakter, olay ya da son eklenmedi. Kelime kotası uygulanmadı.
- Açılış ve kapanış cümleleri V3 ile birebir aynı (otomatik test).
- Kerem'in vurulup vurulmadığı / düşüp düşmediği belirsizliği korundu; tanıklıkların farkı düzeltilmedi (`editor/v4/SUREKLILIK_DENETIMI.md` §7).
- V1, V2 ve V3 dallarına yazılmadı. V3 teslim dosyaları (`*_V3.*`) değiştirilmedi.
- Onaylı ithaf, biyografi, arka kapak ve künye taslağı aynen kullanıldı. `90_ARSIV` kullanılmadı.

## 2. Yöntem

1. **Tam okuma:** 20 bölüm sırayla okundu; bulgular bölüm bazında `editor/v4/TAM_OKUMA_DENETIMI.md`.
2. **Örnek geçiş:** Bölüm 1, 8 ve 17'de V3 ile yan yana karşılaştırma (`editor/v4/DIL_DOGALLIK.md` §1). Hiçbir değişiklik geri alınmadı.
3. **Kaynak doğrulama:** 18 konu (`editor/v4/HUKUK_TEKNIK_KAYNAKLAR.md`). Sorgulara roman metni, karakter adı ya da olay örgüsü yazılmadı.
4. **Kitap geneli düzeltme:** 20 bölümde hedefli düzeltme. Önce/sonra listesi `editor/v4/BOLUM_BAZLI_DUZELTMELER.md`.
5. **Süreklilik:** Bütün tarih ve haftanın günleri Python `datetime` ile hesaplandı. Yaşlar, ölçüler, delil zinciri ve bilgi takibi denetlendi (`editor/v4/SUREKLILIK_DENETIMI.md`).
6. **Bağımsız son okuma:** Ayrı bir okuma ajanı 20 bölümü baştan sona okudu. Doğrulanan bulgular için tek düzeltme turu yapıldı (`editor/v4/OKUR_PERSPEKTIFI.md`).
7. **Teslim derleme ve doğrulama:** `editor/v4/TESLIM_DOGRULAMA.md`.

## 3. V3'ten finale başlıca değişiklikler

Bütün cümle düzeyi farklar: `editor/v4/BOLUM_BAZLI_DUZELTMELER.md`. Kararlar: `V4_KARAR_GUNLUGU.md`.

**Mantık ve süreklilik**
- Bl. 2: Cihaz, kayıt tuşu olan bir teyp olarak netleşti. Kaset dizilimi "sırtları bana dönük" oldu; bölme ölçüsü açık yazıldı. Bu, Bl. 11'deki 11 cm ile çelişkiyi kaldırdı.
- Bl. 3: 94/7 tutanağında konuşanın kimliği "Şevket Bey" hitabıyla kuruluyor. Anlatıcının bilmediğini yazmadığı açıkça söyleniyor.
- Bl. 5: Feridun'un Leyla'nın adını bilmesi ara karara bağlandı.
- Bl. 9: Paranın kaynağı dekontta belirsiz bırakıldı ("bir hukuk bürosu"). Zarfın yerini karıştıran "yeni ev" cümlesi çıktı.
- Bl. 11–12: Hâkimle çalışma süresi "dört yıl" oldu. Feridun'un dilekçesi kendi yalanını çürütmeyecek biçimde düzeltildi. Takvim 5 Aralık 2026 olarak sabitlendi.
- Bl. 13: Zamanaşımı ifadeleri temkinli hâle geldi. Koruma kurulu uzmanı olmadan duvara dokunulmuyor. Hasan Bey'in bilgisi telefonla geliyor.
- Bl. 14: Kimlik tespiti adli tıpa ve DNA'ya bırakıldı.
- Bl. 16: Köln adresi büronun müvekkiline bağlandı; kaset sorusu çıktı; ateş anısı kısaldı.
- Bl. 18: Ret talebinin reddi, vasiyetnamenin yer-tarih-imza satırı ("Lozan, 3 Nisan 2025"), yeni tereke temsilcisi eklendi.
- Bl. 19: DNA sonucu bilirkişi diliyle ("kuvvetle muhtemel"). Feridun'un 2026 ziyaretinin hukuken değerlendirildiği söyleniyor.
- Bl. 20: Paravana dokunulmuyor (yediemin). Cihan babasının yarım kanadının ölçüsünde ayrı bir kanat yapıyor.

**Dil ve doğallık**
- Açıklayıcı, vecize gibi duran ya da sahnenin zaten gösterdiğini söyleyen cümleler çıkarıldı ya da sadeleşti. Örnek: Bl. 4 "İnsanın saklayacak bir şeyi olur.", Bl. 17 "Bilmemek her gün yeniden yapılır.", Bl. 20 "'Benim' yazmıştım… Silmedim."
- İkili benzetme (Bl. 10), tekrar eden UV cümlesi (Bl. 8) ve "Sanki…" açılışı (Bl. 17) çıktı.
- "Otuz iki yıl" kalıbı konuşmalarda azaltıldı.
- Anlatıcı sesi, devrik cümleler, Bl. 17'nin fiil dizisi ve korunması kararlaştırılan sahneler olduğu gibi kaldı.

**Reddedilen ve insan editöre bırakılanlar**
- Bl. 17 fiil dizisinin kısaltılması önerisi reddedildi (anlatıcı sesi).
- Bl. 16 kantin sahnesinin yapısal bölünmesi ve Bl. 15–17'deki itiraf yoğunluğu insan editöre bırakıldı (`editor/v4/UZMAN_KONTROL_LISTESI.md`).

## 4. Ölçümler

| Ölçüm | V3 | FINAL |
|---|---:|---:|
| Kelime (Yöntem A, `araclar/sayim.py`) | 35.750 | 35.809 |
| Kelime (Yöntem B) | 35.689 | 35.748 |
| Bölüm | 20 | 20 |
| PDF sayfa (13,5 × 21 cm) | 210 | 210 |

Sık kalıplar (aynı yöntem, aynı dosya türü):

| Kalıp | V3 | FINAL |
|---|---:|---:|
| sonra | 227 | 226 |
| bir şey | 143 | 145 |
| belki | 62 | 62 |
| bir süre | 31 | 31 |
| bilmiyorum | 55 | 53 |
| bir an | 28 | 28 |
| defterime yazdım | 12 | 12 |
| bir şey söylemedi | 4 | 4 |
| başını salladı | 16 | 16 |
| baktı | 119 | 119 |
| sustu | 10 | 10 |
| çay | 45 | 45 |

Sayılar büyük ölçüde aynı kaldı; bu geçişte amaç sayı düşürmek değil, tek tek yerlerdeki işlevsiz kullanımları gidermekti. "Bir şey"deki küçük artış, eklenen açıklayıcı cümlelerden geliyor.

## 5. Kaynak araştırması

- **Birincil kaynağa erişilemedi.** mevzuat.gov.tr önce vekil sunucuda 403 verdi. Ortam izni eklendikten sonra (kullanıcı onayıyla) istekler zaman aşımına uğradı. Bu nedenle kanun metinleri birincil kaynaktan doğrulanamadı.
- İkincil kaynaklar (madde yorumları, Resmî Gazete künyeleri, kurum sayfaları) URL, erişim tarihi ve kesinlik derecesiyle kayıtlı. TMK 538 ve 600, Adalet Bakanlığı Disiplin Yönetmeliği (RG 30.08.2020) ve V3'ten gelen konular bunlar arasında.
- Hukuki ifadeler metinde temkinli tutuldu. Kesin hüküm yerine karakterin bildiği ya da söylediği kadarı yazıldı. Hukukçu okuması gerekli.

## 6. Teslim dosyaları ve testler

| Dosya | Test sonucu |
|---|---|
| `IKINCI_CEKMECE_FINAL.md` | 20 bölüm, açılış/kapanış ✓ |
| `IKINCI_CEKMECE_FINAL.pdf` | 13,5 × 21 cm, 210 sayfa, yalnızca EB Garamond (gömülü), Türkçe glif ✓, bütün MD sözcükleri ✓ |
| `IKINCI_CEKMECE_FINAL.docx` (kitap) ve `IKINCI_CEKMECE_FINAL_MUSVEDDE.docx` | 20 başlık, sözcük dizisi MD ile birebir, XML iyi biçimli ✓ |
| `IKINCI_CEKMECE_FINAL.epub` | epubcheck: hata ve uyarı yok; onaylı kapak; gömülü font ✓ |
| Onaylı metinler (`ITHAF`, `YAZAR_HAKKINDA`, `KUNYE_TASLAK`, `ARKA_KAPAK_FINAL`) | Onaylı kaynakla aynen |

- **Sayfa denetimi:** 210 sayfanın hepsi render edildi ve otomatik test edildi. 210 sayfa temas sayfalarında gözle tarandı (yerleşim düzeyinde). Tam boyutta tek tek okunan sayfa sayısı daha azdır (örnek sayfalar). Ayrıntı: `editor/v4/TESLIM_DOGRULAMA.md` §4.
- **V3 EPUB kusuru:** `IKINCI_CEKMECE_V3.epub` epubcheck'te RSC-005 hatası veriyor. V3 korunduğu için düzeltilmedi; FINAL EPUB temiz.

**Görseller (`teslim/gorsel/`)**
- Ön kapak onaylı ve değiştirilmedi.
- Tam kapak ve ayraç yüzleri **ön izleme / referanstır**; baskıya hazır değildir. Çözünürlük, CMYK, taşma payı ve sırt genişliği için brief: `pazarlama/KAPAK_VE_AYRAC_BRIEF_FINAL.md`.
- Leyla kartı düzenlendi: `tanitim/08_Karakter_Leyla_FINAL.png`. Eski kart pakette yok.

**Yayın ve tanıtım belgeleri**
- `SINOPSIS_FINAL`, `YAYINEVI_SUNUMU_FINAL`, `BASVURU_MEKTUBU_FINAL`, `OKU_BENI`.
- `pazarlama/` altında FINAL tanıtım metinleri, alıntı doğrulaması, 30 saniyelik fragman metni, kapak ve ayraç brief'i.
- İki ayrı beta formu var: ilk üç bölüm ve tüm roman. **Henüz hiçbir beta okur yanıtı yok**; okur sayısı ya da yorumu üretilmedi.
- Slogan roman alıntısı değildir ve öyle sunulmadı. Uydurma ISBN, yayınevi, logo, barkod ya da ödül yoktur.

## 7. Kalan riskler ve yayın kapıları

Yayın öncesinde yapılması gerekenler:
1. **İnsan editör okuması:** Bl. 15–17 itiraf yoğunluğu, Bl. 16 kantin sahnesi, Bl. 20 kapanış sayısı.
2. **Hukukçu okuması:** Miras (TMK 538, 600, yediemin), ceza (zamanaşımı, 765/5237), bilirkişi ret usulü, tereke temsilcisinin görevden alınması. Birincil metinle doğrulama da bu okumaya dahil.
3. **Resim konservatörü, adli tıp ve ses teknisyeni okuması:** Titanyum beyazı tarihlemesi, DNA dili, kaset aktarımı. Sorular: `editor/v4/UZMAN_KONTROL_LISTESI.md`.
4. **Gerçek beta okurlar:** Formlar hazır, okur yok.
5. **Yayıncı işleri:** ISBN, yayınevi künyesi, matbaa PDF'i (PDF/X, taşma payı), yüksek çözünürlüklü kapak, sırt genişliği.
6. **Hak ve beyan:** Yapay zekâ desteğinin yayınevine ve gerektiğinde okura nasıl beyan edileceği yazarın ve yayınevinin kararıdır. Bu pakette yanıltıcı bir yazarlık beyanı yoktur.
7. **Dizgi son okuması:** Basılı provada tireleme ve glif kontrolü.

## 8. Araçlar

- Okuma, düzeltme ve denetim: Claude Code. Proje skill'leri ve bir bağımsız okuma ajanı kullanıldı; ücretli API ya da görsel üretici kullanılmadı.
- Derleme: Python 3 (`v3_derle_md.py`, `v3_derle_pdf.py`), Chromium/Playwright (HTML→PDF), pypdf ve reportlab (üst bilgi, sayfa numarası), Node `docx` (`v3_derle_docx.js`), pandoc (EPUB). Toplu komut: `araclar/v4_teslim.sh`.
- Doğrulama: `araclar/v4_dogrula.py`, `python3 -m epubcheck`, poppler (`pdffonts`, `pdfinfo`, `pdftotext`, `pdftoppm`).
- Leyla kartı: Pillow, Lato Bold (`fonts-lato`).

## 9. Paket

Tek paket: `IKINCI_CEKMECE_FINAL_TESLIM.zip` (30.000.000 baytın altında; içerik 46 dosya). İçindeki `PAKET_ENVANTERI.txt` her dosyanın boyutunu ve SHA-256 değerini verir. `unzip -t` ile CRC testi hatasız geçti; arşiv açılıp bütün dosyalar envanterdeki SHA-256 değerleriyle karşılaştırıldı ve eşleşti. Arşivde mutlak ya da `..` içeren yol yok. ZIP'in kendi boyutu ve SHA-256 değeri depoda `teslim/PAKET_ENVANTERI.md` dosyasındadır (arşiv kendi özetini içeremez).

Paket düzeni: kök klasörde roman ve yayın belgeleri; `editor_v4/` (depodaki `editor/v4/` ve karar günlüğü), `pazarlama/`, `gorsel/` (`gorsel/tanitim/`).
