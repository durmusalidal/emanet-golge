# Metin Bütünlüğü Raporu

Tarih: 25.11.2026 · Araç: `python3 araclar/uretim_dogrula.py` (ham çıktı: `DOGRULAMA_CIKTISI.txt`) · Sonuç: **GEÇTİ (78/78 kontrol)**

## 1. Roman metni değişmedi
| Kontrol | Sonuç |
|---|---|
| Kanonik metin `teslim/IKINCI_CEKMECE_FINAL.md`, V4 FINAL ile aynı (SHA-256 `b36e6020dc22…`) | ✓ |
| `bolumler/` ve kanonik metin, V4 FINAL commit'inden (d5e38b5) beri değişmedi (`git diff`) | ✓ (boş fark) |
| 20 bölüm, 1–20 sırayla; 35.809 sözcük (Yöntem A) | ✓ |

Bu üretim aşamasında roman metnine tek harf dokunulmadı. Mizanpaj düzeltmeleri yalnızca CSS ile kelime ve harf aralığına yapıldı (`uretim/kaynak/MIZANPAJ_AYAR.json`, 16 paragraf).

## 2. Biçimler arası eşleşme
| Biçim | Yöntem | Sonuç |
|---|---|---|
| Baskı iç bloğu PDF (212 s.) | Sayfa sayfa metin çıkarıldı, üst bilgi ve folyolar ayıklandı. Romanın **harf akışı**, bölüm başlıklarıyla birlikte (211.493 harf), kanonik metinle **birebir** karşılaştırıldı. | ✓ birebir |
| Önsözsüz PDF (210 s.) | Aynı yöntem | ✓ birebir |
| Tam kitap PDF (216 s.) | İç blokla aynı sayfa nesneleri; örnek 6 sayfada metin karşılaştırması | ✓ |
| EPUB | Romanın 36.276 belirtecinin tamamı aynı sırayla; 20 bölüm başlığı | ✓ |
| Kitap DOCX, müsvedde DOCX | Aynı yöntem; XML iyi biçimli | ✓ |
| Kitap MD | Ön sayfalardan sonra kanonik metnin baytı baytına aynısı | ✓ |
| Ön sayfalar (yarım başlık, iç kapak, künye, ithaf, önsöz) | Harf akışı onaylı metinlerle birebir | ✓ |

**Not:** `pdftotext`, italik "g"den sonraki küçük kerning boşluğu yüzünden "uygun" sözcüğünü "uyg un" diye ayırıyor. Görüntü 300 dpi'da incelendi; basılı sözcük kusursuz. Bu yüzden PDF karşılaştırması sözcük değil harf akışı üzerinden yapıldı. Bu yöntem boşluk farklarından etkilenmez, ama tek bir eksik ya da fazla harfi yakalar.

## 3. Yazar Hakkında kaldırıldı
| Yer | Sonuç |
|---|---|
| İç blok, önsözsüz PDF, tam kitap PDF | "Yazar Hakkında" ve biyografi cümleleri yok ✓ |
| EPUB (bütün XHTML, OPF, NCX; içindekiler ve navigasyon) | Yok ✓ |
| Kitap ve müsvedde DOCX | Yok ✓ |
| Kitap MD | Yok ✓ |
| Kapak (arka kapak dâhil) | Yok ✓ |
| Yayınevi sunumu ve başvuru mektubu | Biyografi alanı kaldırıldı; "ilk romanım" ifadesi çıkarıldı ✓ |
| Tanıtım afişi | "DURMUŞ ALİ DAL'IN İLK ROMANI" satırı "ROMAN" olarak değiştirildi (`04_TANITIM/sosyal_medya/11_Tanitim_Afisi_FINAL.png`) ✓ |

Biyografi dosyaları silinmedi; yalnızca sürüm geçmişinde ve arşivde duruyor: `referanslar/chatgpt_v3/02_ONAYLI_METINLER/YAZAR_HAKKINDA.md`, `teslim/YAZAR_HAKKINDA.md` (V3/V4 teslimi).

Yazar adı ön kapakta, sırtta, iç kapakta, künyede, üst bilgide (çift sayfalar), EPUB ve DOCX metaverisinde duruyor.

## 4. Onaylı metinler
| Metin | Kullanıldığı yer | Sonuç |
|---|---|---|
| İthaf | İç blok s.5 (ortalı, italik), EPUB, DOCX, MD | Birebir ✓ |
| Künye taslağı | İç blok s.4, EPUB, DOCX, MD | Birebir ✓ |
| Arka kapak | Kapak PDF'inin metin katmanı | 5 paragraf birebir ✓ |

## 5. Tanıtım alıntıları
| Alıntı | Kanonik metin | Görsel |
|---|---|---|
| "Köpek bana değil, elimdeki makasa havladı." | Bölüm 1 ✓ | `03_Alinti_01.png` (atıf: I · Mühür Sökümü ✓) |
| "Siz sayıyorsunuz, ben bakıyorum. Bunu baştan anlaşalım." | Bölüm 3 ✓ | `04_Alinti_03.png` (III · Cihazın Sesi ✓) |
| "Çocukken annemin dikiş makinesinin sesiyle uyurdum." | Bölüm 4 ✓ | `05_Alinti_04.png` (IV · Evdeki Sandık ✓) |
| "Figür. Asker yazmadım. Asker yazarsam bir anlamı olacaktı." | Bölüm 2 ✓ | Önerilen, görsel yok |
| "Mühürler kâğıttır, ip ve kurşundur. Bir evi kapatmazlar, yalnızca kimin kapattığını söylerler." | Bölüm 1 ✓ | Önerilen, görsel yok |
| Slogan: "Bazı gerçekler saklanmaz, sadece başka bir çekmeceye kaldırılır." | **Romanda yok** | Kapakta ve ayraçta tırnaksız; alıntı olarak sunulmuyor |

## 6. Karakter tanıtımları
| Kart | Bilgi | Kanonik metin |
|---|---|---|
| Cihan Soydan, "zabıt kâtibi" | Beykoz Birinci Sulh Hukuk Mahkemesi'nde zabıt kâtibi | ✓ |
| Müzeyyen Soydan, "Cihan'ın annesi" | Dikiş makinesi motifi, ad metinde 14 kez | ✓ |
| Leyla Arkan, "sanat tarihçisi ve resim bilirkişisi" | Bilirkişi ✓; ressam hakkında monografi yazıyor ✓; "sanat tarihçisi" sözcüğü metinde geçmiyor | Çıkarım; düşük risk |

Kartlarda yaş bilgisi yok. Olay bilgileri arka kapakla sınırlı; sır açık edilmiyor.
