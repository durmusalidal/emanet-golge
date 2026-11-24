# İkinci Çekmece: V3 Final Raporu

**Durum: V3_COMPLETED.** Bu bir editoryal tesliminin tamamlandığını gösterir; yayın onayı değildir. Kitap henüz insan editörden ya da gerçek okurdan geçmedi.

**Dal:** `claude/emanet-golge-v3`. V2 tabanı 822d115. V1 ve V2 dallarına yazılmadı.
**Kimlik:** *İkinci Çekmece*, Durmuş Ali Dal. Roman: edebî gizem ve psikolojik aile dramı. 13,5 × 21 cm.

## 1. Ölçümler (`araclar/sayim.py`)
| | V2 | V3 |
|---|---|---|
| Sözcük (Yöntem A / B) | 36.093 / 36.032 | 35.750 / 35.689 |
| Bölüm | 20 | 20 |
| Bölüm ya da sahne sonunda soğuyan içecek | 4 (Bl. 8, 12, 13, 19) | 0 |
| "soğu-" kökü | 23 | 18 |
| PDF sayfası | 13,5 × 21 cm, Times New Roman | 210 sayfa, vintage tasarım, EB Garamond |

Bölüm bazında sayım: `editor/v3/BOLUM_DEGISIKLIKLERI.md`.

**Sözcük sıklıkları neredeyse aynı kaldı** ("sonra" 224 → 227, "baktı" 122 → 119). Bu bilinçli bir sonuç: V3 sözcük avı yapmadı. Doğallık değişiklikleri kalıp düzeyinde oldu.

## 2. Yöntem
| Faz | İş | Kayıt |
|---|---|---|
| A | 20 bölüm sırayla ve tam okundu; bulgular önem derecesiyle kaydedildi | `editor/v3/BASLANGIC_DENETIMI.md`, `OKUR_PERSPEKTIFI.md` |
| B | Bölüm 1 ve 17'de örnek geçiş, V2 ile yan yana; karar "koru" | `DIL_DOGALLIK.md` |
| B | Anonim, genel sorgularla dış kaynak araştırması | `HUKUK_TEKNIK_KAYNAKLAR.md` |
| B | Nedensellik zinciri, tesadüf bütçesi, ipucu kontrolü | `KURGU_NEDENSELLIK.md`, `REVIZYON_PLANI.md` |
| C | Bölüm bölüm hedefli revizyon | `BOLUM_DEGISIKLIKLERI.md`, `DIYALOG_SESLERI.md`, `sureklilik/` |
| D | Ön bilgisiz okur simülasyonu (Bl. 1–3) ve bağımsız son okuma (20 bölüm); yerel ajanlar | `OKUR_PERSPEKTIFI.md` §Faz D, `BOLUM_DEGISIKLIKLERI.md` §Faz D |
| E | Teslim zinciri ve doğrulama | `araclar/v3_*`, `REFERANS_DOSYA_KONTROLU.md` |
| F | Yayın ve tanıtım belgeleri | `teslim/`, `pazarlama/*_V3.md` |
| G | Son kapı | `editor/v3/NIHAI_DOGRULAMA.md` |

Bölüm 1–3 okur simülasyonu ve bağımsız son okuma, yerel yapay zekâ ajanlarıyla yapıldı. **Gerçek insan okur değildir.**

## 3. Anlamlı değişiklikler: önce / sonra örnekleri

**Olgu: ipucu belgeye bağlandı (Bl. 1)**
- V2: "Bunu yazarken içimde bir rahatsızlık olmadı. Mühürler kâğıttır…"
- V3: "Çantamda 1998 tutanağının fotokopisi vardı. Açıp baktım. Mühürlenen yer olarak yalnızca kara kapısı yazıyordu; deniz kapısı, kayıkhane, başka bir giriş geçmiyordu. O gün kimse denizden bakmamıştı."

**Anlatıcının kendini açıklaması kesildi (Bl. 17)**
- V2: "Bunu söylerken hiç duraksamadı. Bir an bile. Ve ben, o an, annemin bu cümleyi kırk bir yıl boyunca, her kararında… kendi kendine söylediğini anladım."
- V3: "Bunu söylerken hiç duraksamadı. Bir an bile."

**Teknik kesinlik kaynakla sınırlandı (Bl. 8)**
- V2: "Yüz yıl boyunca bir tablonun başına gelen her şey bu ışığın altında görünür."
- V3: "Sonradan yapılan rötuşlar bu ışıkta koyu leke gibi durur… Bu tek başına bir şey kanıtlamaz. Ama yüz yıllık bir tablo için tuhaf."
- V2: "o yıllarda pek kullanılmayan bir beyaz"
- V3: "Cihaz titanyum gösteriyor. Titanyum beyazı 1912'de daha üretilmiyordu."

**Tesadüf karakter eylemine bağlandı (Bl. 4)**
- V2'de Fikriye perde bilgisini kendiliğinden veriyordu.
- V3'te Cihan soruyor: "— Fikriye Teyze, dedim. Annem sana hiç Kanlıca'dan bahsetti mi?"

**Nedensellik: Nermin'in niyeti (Bl. 15)**
- Mektuba bir paragraf eklendi: "*Bir notere gidebilirdim. Bir savcıya… Benden sonra bu ev açılacak, biliyorum. Biri içindekileri tek tek sayacak. Belki paravanın altına bakar. Bakmazsa, bulunmaması da benim cezam olsun.*"

**Diyalog: itiraf listesi kısaldı (Bl. 16)**
- V2: "O gece babamın beni Kanlıca'ya gönderdiğini. Bana bir kaza olduğunu söylediklerini. Duvarın örülmesinde orada bulunduğumu. Almanya hikâyesini benim kurduğumu…"
- V3: "— Kanıtlanmış olanı, Cihan Bey. O gece oradaydım. Almanya'yı ben kurdum. Paraları ben gönderdim. Mektubu ben yazdım. Gerisi tutanakta."

**Final: çift son giderildi (Bl. 19)**
- Bölüm artık mühürle bitiyor: "Kapının önünden çekildim. Gülay mührün fotoğrafını çekti. Yakından, uzaktan. Saatini yazdı. 14.17."
- Paşa'ya simit, tayin dilekçesi ve "İki yıl" çay sahnesi çıktı (232 sözcük). Tayin, Bl. 20'de sahiplenilerek anılıyor.

**Hukuki olgu (Bl. 20)**
- V2: "şubatta kapısına Hazine'nin mührü vurulmuştu."
- V3: "şubatta kapısına mahkemenin mührü vurulmuştu. İlan süresi dolmamıştı; ev hâlâ terekeydi." (TMK 594: son ilandan bir yıl)

Bütün liste: `editor/v3/BOLUM_DEGISIKLIKLERI.md`. Toplam 20 bölümde değişiklik var; Bölüm 10'da yalnızca iki sözcük ("borçlu" → "alacaklı").

## 4. Korunan güçlü pasajlar (seçme)
- Açılış ve kapanış cümleleri birebir.
- Bl. 3: "Siz sayıyorsunuz, ben bakıyorum." ve "Sirkeydi."
- Bl. 5: yoğurt kâsesinin tozda bıraktığı halka.
- Bl. 6: Kırmızı iplik; annenin perdesinin babanın işini örtmesi.
- Bl. 10: Annenin anlatısı (asgari müdahale).
- Bl. 11: "Hele bir inelim."
- Bl. 14: "Kendi yüzünü kendisi yapsın."
- Bl. 17: "Bilmek bir kere olur, biter. Bilmemek her gün yeniden yapılır."
- Bl. 19: "Tutmak yazılmaz." ve "Yarım olduğu için eksik değildir."
- Bl. 20: Perdeden düşen altıgenler ve sayılmayan tabaklar.

## 5. Reddedilen ya da ertelenen değişiklikler
- **Bl. 19, "Yarım olduğu için eksik değildir." (bağımsız okuma silmeyi önerdi):** Korundu (V3_KARAR_GUNLUGU W-06).
- **Bl. 1–2'deki "yazmadım" tekrarı (okur simülasyonu tik olarak gördü):** Korundu. Anlatıcının motifi; Bl. 20'deki "Yazmadım" ile karşılık buluyor.
- **Bl. 2'deki tutanak dilinde fiilsiz cümle, "Kasa sonradan":** Korundu. Karakter dili.
- **15–17. bölümlerde art arda gelen itiraflar:** Bağımsız okuma, çözümün eylemle değil anlatarak geldiğini yapısal zaaf olarak not etti. V3'ün kapsamı (yeni olay ya da karakter eklememek) içinde, yalnızca itirafların düzenliliği azaltıldı (16.2). Yapısal bir değişiklik insan editörün kararına bırakıldı.
- **"On iki yıl" ifadesinin sıklığı:** Yalnızca kapanış formülü olarak kullanıldığı iki yerde kaldırıldı. Öbür kullanımlar karakterin kendini ölçme biçimi.

## 6. Kaynaklı doğrulamalar (özet)
`editor/v3/HUKUK_TEKNIK_KAYNAKLAR.md`: 17 konu, URL, kesinlik ve romana etkisi.
- **Doğrulananlar:**
  - Tereke koruma, yazım ve mühür (TMK 589–591).
  - Mirasçıların ilanı ve Devlet (TMK 594, 501).
  - Uyarma cezası tanımı (657 s. DMK 125/A).
  - 1994 fiili için zamanaşımı: 765 ve 5237 s. TCK'nın ikisine göre de dolmuş.
  - KYOK'a itiraz hakkı (CMK 173).
  - Bilirkişinin listeden çıkarılmasının bölge kuruluna ait olması (6754 s. K. m.13).
  - Tescilli yapıda müdahale için kurul izni (2863 s. K. m.9).
  - Ölüm kaydının mahkeme kararıyla düzeltilmesi (5490 s. K. m.35–36).
  - Kemikten DNA, UV, titanyum beyazı tarihi, kaset bozulması.
- **Bu bilgilerle düzeltilen metin:** Bl. 3, 8, 9, 11, 12, 16, 19, 20.
- **Belirsiz kalanlar:**
  - Tereke temsilcisinin kamu görevlisi sayılıp sayılmayacağı. Romanda suçun adını savcı koyuyor.
  - HMK'nın bilirkişi ret maddesinin metni.
  - Tescilli yapıda adli arama için özel bir hüküm.
- Bütün sorgular genel ve anonimdi. Roman metni, karakter adı ya da olay örgüsü hiçbir dış servise gönderilmedi.

## 7. Teslim dosyaları ve testler
| Dosya | İçerik |
|---|---|
| `teslim/IKINCI_CEKMECE_V3.md` | Birleşik metin |
| `teslim/IKINCI_CEKMECE_V3.pdf` | Vintage beyaz iç tasarım, 13,5 × 21 cm, 210 sayfa, EB Garamond Unicode gömülü |
| `teslim/IKINCI_CEKMECE_V3.docx` | Aynı tasarımın düzenlenebilir hâli. EB Garamond yüklü değilse Word yazı tipini değiştirir. |
| `teslim/IKINCI_CEKMECE_V3_MUSVEDDE.docx` | A4, Times New Roman 12, 1,5 satır; yayınevi müsveddesi |
| `teslim/IKINCI_CEKMECE_V3.epub` | Onaylı ön kapak, gömülü EB Garamond, içindekiler |
| `teslim/gorsel/TAM_KAPAK_ONIZLEME_V3.png` | Onaylı tam kapak; eski arka kapak yazısı onaylı metinle değiştirildi. Baskı dosyası değildir. |

`python3 araclar/v3_dogrula.py` → GEÇTİ. Kontrol edilenler:
- 20 bölüm sırası.
- Açılış ve kapanış cümleleri.
- PDF ölçüsü ve yalnızca EB Garamond, hepsi gömülü.
- Türkçe harflerin metin katmanında bulunması.
- 20 bölüm açılışı; ithaf, künye ve biyografi.
- MD'deki her sözcüğün PDF, DOCX ve EPUB'da bulunması.
- EPUB mimetype, kapak ve yazı tipi.

Ek olarak:
- 210 sayfanın tamamı render edildi ve görsel olarak incelendi.
- Bölüm sonunda 5 satırdan kısa sayfa yok.
- Normal, italik ve (ayrı testte) kalın biçimde Türkçe glifler doğru.
- Boş sayfalar (2, 16, 120, 152, 180, 188, 208, 210) bilinçli: başlık arkası, sağ sayfadan bölüm açılışı ve son sayfa.

Yapım betiği: `bash araclar/v3_teslim.sh`. V2 betikleri ve dosyaları değişmedi.

## 8. Yayın ve tanıtım belgeleri
- **teslim/:**
  - `ARKA_KAPAK_V3.md` (onaylı metin aynen; V3 ile çelişki yok)
  - `SINOPSIS_V3.md` (finali içerir)
  - `YAYINEVI_SUNUMU_V3.md`, `BASVURU_MEKTUBU_V3.md`
  - `YAZAR_HAKKINDA.md`, `ITHAF.md`, `KUNYE_TASLAK.md` (onaylı dosyalarla birebir)
- **pazarlama/:**
  - `TANITIM_METINLERI_V3.md`, `ALINTI_DOGRULAMA_V3.md`
  - `KAPAK_VE_AYRAC_BRIEF_V3.md`
  - `BETA_FORMU_ILK_UC_BOLUM_V3.md`, `BETA_FORMU_TUM_ROMAN_V3.md`
  - `FRAGMAN_30SN_V3.md`
- **V2 tanıtım alıntıları:** Üçü de V3'te birebir duruyor. Leyla'nın karakter kartındaki "restoratör" unvanı romanla uyuşmuyor; kaynak görselde düzeltilmeli.
- **Slogan:** Romanda geçmiyor; yalnızca slogan olarak kullanılmalı.
- **Hiçbir şey gönderilmedi ya da yayımlanmadı.** Sahte okur yorumu, satış, ödül ya da kabul iddiası yok.

## 9. Kalan insan denetimleri (yapılmadı)
1. Kitabın tamamını bir insan editörün okuması, özellikle 15–17. bölümlerdeki itiraf yoğunluğu için.
2. Miras ve ceza hukukçusunun bir saatlik okuması: tereke temsilcisinin statüsü, bilirkişi reddi süreci, yediemin teslimi, ilan süresi.
3. Resim konservatörünün Bl. 8'i okuması: UV, el tipi XRF ve yapay çatlak.
4. Gerçek beta okurlar (formlar hazır).
5. İntihal taraması.
6. Matbaa verileri: kâğıt, sırt kalınlığı, CMYK profili, 300 dpi kapak ve ayraç dosyaları.
7. ISBN, yayınevi ve künyenin kesinleşmesi.
8. Yayınevine üretim sürecinin (yapay zekâ desteği) doğru ve şeffaf beyanı.

## 10. Bilinen sınırlar
- PDF metin katmanında yumuşak tireler var; arama ve kopyalamada sözcük içinde görünmez bir karakter kalabilir. Baskı ve okuma görünümü etkilenmez.
- DOCX kitap sürümü EB Garamond yüklü olmayan bilgisayarda başka yazı tipiyle açılır.
- Tam kapak ön izlemesinin çözünürlüğü onaylı görselinkiyle aynı (yaklaşık 136 dpi).
