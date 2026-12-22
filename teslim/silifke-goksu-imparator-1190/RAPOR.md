# RAPOR: silifke-goksu-imparator-1190

**BEKLET: yok.** Hassas konu kuralı uygulanmadı: olay 1190'da geçiyor (güncel değil, çocuk yok, son 10 yılda ölen ya da yaşayan özel kişi yok, süren dava yok). Lisans: üç görselin üçü serbest (CC BY-SA 3.0, CC BY-SA 3.0, kamu malı eser + CC0 fotoğraf). Telifli sürüm yok.

**Hesap sahibine not (müzik):** El kitabı §6 / CLAUDE.md sırası bu bölüm için `klasik` (eski kanal sesi) diyordu ve hakem turları o müzikle yapıldı. Üretim istemi ise "her short'ta music: kanal; music: orijinal ASLA (eski kanal sesi, YouTube riski)" diyor; config'de `klasik` = orijinal ses. Bölüm otomatik YouTube'a gideceği için istem uygulandı: teslimden önce `music: kanal` (imza_v2_golge.m4a, ölüm/trajedi konusuna da uygun) yapıldı, yeniden render edildi (13,95 sn, −14,1 LUFS, tepe −1,5 dBFS). `check` bunun için tek [stil] uyarısı veriyor ("sıra klasikte"). İki kural çelişiyor: hangisinin geçerli olduğunu istemde ya da el kitabında netleştirmeniz gerekiyor.

## Konu ve "Ne?!" cümlesi
Konya'yı alıp Kudüs'e yürüyen Kutsal Roma-Germen İmparatoru I. Friedrich Barbarossa, 10 Haziran 1190'da Silifke yakınında Göksu'da boğuldu. Nasıl boğulduğu tartışmalı: çağdaş mektuba göre serinlemek için suya girdi; Ansbert'e göre uyarılara rağmen atla geçmeye çalıştı; Tyerman serinleme anlatısını zayıf bulur. "Koca bir Haçlı ordusunun imparatoru Silifke'de bir nehirde serinlerken öldü."

## Gündem (adım 2)
`python tools/gundem.py --saat 72 --ilk 15` (19:08; 31 akış, 1616 haber; BBC/DW 403). Gündem yapılmadı. En iyi aday: Konya'da kısmen çöken 6 katlı bina (83 kaynak, ilk görülme 21.12 23:45). Elendi: dalga 1 günden taze (şart 1-6 gün), araç "çocuk" uyarısı verdi, 6 gözaltı = süren soruşturma. Öteki iki aday: tankerden düşen teknisyenin cesedi (yakın zamanda ölen özel kişi, dalga bugün), 7 faili meçhul dosyanın yeniden açılması (süren dava). Üçü de kırmızı çizgiye değiyor.

## §5 puan tablosu (3 aday)
| Aday | Damar | A yer | B dönüş | C kahraman | D ilk replik | E görsel | Toplam | Karar |
|---|---|--:|--:|--:|--:|--:|--:|---|
| Barbarossa'nın Göksu'da boğulması (Silifke, 1190) | 2 (tuhaf ölüm, kader ironisi) | 2 | 2 | 1 | 2 | 2 | **9** | **seçildi** |
| Kırkpınar adının efsanesi (sabaha kadar güreşip ölen iki pehlivan) | 1 (efsane, yer) | 2 | 1 | 2 | 2 | 2 | 9 | B=1: efsane her yıl yayınlarda anlatılıyor, çoğu izleyici biliyor |
| Uzun Mehmet ve Zonguldak kömürü (1829) | 2/3 | 2 | 1 | 2 | 2 | 1 | 8 | B=1: "zehirlendi" tek çizgi rivayet, ödülü aldığı anlatılıyor (araştırmacı); son kare zayıf |

Gerekçe: Silifke'de gösterilebilir gerçek yer (Göksu vadisi, kıyıdaki anma taşı) + çağdaş minyatür son kare; Türk izleyicilerin çoğu Haçlı imparatorunun Silifke'de boğulduğunu bilmiyor; ilk replik somut tehlike. Veri: 48 saatte en iyi wojak reelleri ürkütücü yer + ölüm (mardin-kasimiye-kan-izi 145K, alanya-adam-atacagi 58K, kanlidivane-aslan-cukuru 47K).

## Yorum testi
- "Aslında boğulmadı, kalp krizi geçirdi / atından düştü." Cevap: video yalnız "sudan çıkmadı" der; hikâye metni anlatıları ayrı ayrı verir ve "nasıl boğulduğu kesin bilinmez" der. Belgeli olan suda öldüğü.
- "Serinlemek yok, zırhla atıyla geçerken boğuldu." Cevap: başlık ve metin serinlemeyi kesin hüküm olarak vermiyor (tur 1 MUST); "serinleyeceğim" kurgu karakterin sözü, çağdaş mektubun anlatısına dayanır; metin Ansbert'in "uyarılara rağmen atla geçme" anlatısını ve Tyerman'ın değerlendirmesini de yazar.
- "Barbaros Hayreddin mi?" Cevap: metin ilk paragrafta ayırır; ilk yorum önerisi de bunu söyler (karışıklık yorum getirir).

## Son 7 teslimin damarı
bursa-karagoz-hacivat 3 · assos-et-yiyen-tas 1 · sardes-migfer 3 · yedikule-kanli-kuyu 1 · bergama-kizil-avlu 1 · oludeniz-kaptan-efsanesi 1 · dolmabahce-izdiham-1938 2. Bu bölüm 2 (son 2. damar 15.12).
Son karelerin türü (son 5): müze nesnesi (Karagöz), kitap sayfası (Plinius), vazo (Kroisos), kitap sayfası (Elliott), plan çizimi. Bu bölüm: **ortaçağ el yazması minyatürü** (aynı tür arka arkaya değil).

## Sahne listesi (14,0 sn; müzik: kanal = imza_v2_golge, yukarıdaki nota bakın)
| t | sahne | arka plan | karakter | replik |
|---|---|---|---|---|
| 0,0-3,0 | diyalog | Göksu vadisi (blur 2,8) | A keşiş, sakin (sol; seferdeki din adamı, kurgu) | İmparatorum, bu nehir buz gibi, akıntısı adam sürüklüyor |
| 3,0-6,0 | diyalog | aynı | B imparator, taç + kızıl sakal (sağ) | Bir şey olmaz, bu sıcakta biraz serinleyeceğim |
| 6,0-7,5 | kart | siyah | — | Bir süre sonra |
| 7,5-10,5 | diyalog | aynı | A keşiş, şok yüz (aynı kutu) | Bekle, imparator neden hâlâ sudan çıkmadı |
| 10,5-12,0 | kanıt 1 | Göksu'ya bakan anma taşındaki levhanın Türkçe 8 satırı ("...bu civarda Göksu Irmağı'nda boğulmuştur"), 1080x579 | | |
| 12,0-14,0 | kanıt 2 (son kare) | Sächsische Weltchronik (14. yy) minyatürü: taçlı imparator suda, kıyıda bakan adamlar | | |
Kapak: sahne 1 (kanca). Replik dayanakları: "çok hızlı akarsu" (çağdaş mektup), soğuk su (Ermeni katolikosunun mektubu), "serinlemek için suya girdi" (mektup, Jacques de Vitry, İbnü'l-Esîr). "Köprü/sabırsızlık" belgeli değil, kullanılmadı.

## Başlık seçenekleri (≤ 60 karakter, ters köşeyi söylemeyen)
1. Konya'yı alan Barbarossa, Silifke'de Göksu'ya girdi (51) — **kullanılan** (tur 2)
2. Göksu'ya giren Haçlı imparatoru, Silifke 1190 (45)
3. Silifke'de Göksu'dan geçen Haçlı imparatoru (42)
(Tur 1'deki "Silifke'de Göksu'da serinlemek isteyen imparator" tartışmalı nedeni olgu gibi verdiği için bırakıldı.)

## Kaynaklar (olgular)
- Çağdaş mektup "Epistola de morte Friderici imperatoris" (W. L. North çevirisi): https://carleton-wp-production.s3.amazonaws.com/uploads/sites/83/2019/06/Letter_on_the_Death_of_Frederick_Barbarossa.pdf
- E. Altan, Tarih Dergisi 68 (2018), İÜ: https://iupress.istanbul.edu.tr/tr/journal/tjh/article/hacli-ordularinin-anadoluda-selcuklu-topraklarina-son-girisi-imparator-friedrich-barbarossanin-hacli-seferi-1189-1190
- C. Tyerman, God's War, böl. 13: https://erenow.org/postclassical/godswaranewhistoryofthecrusades/16.php
- https://en.wikipedia.org/wiki/Frederick_Barbarossa · https://en.wikipedia.org/wiki/Battle_of_Iconium_(1190)
- Haçlı Seferleri ansiklopedisi: https://erenow.org/postclassical/crusades/337.php
- Anma kitabesi (1971): https://en.wikipedia.org/wiki/Frederick_Barbarossa_Memorial_(Silifke) · https://www.yumuktepe.com/frederich-barbarossa-aniti-nedim-ardoga/ · https://www.aa.com.tr/tr/yasam/anita-yeni-yer-araniyor/414302
- Kyffhäuser efsanesi: https://damals.de/artikel/kaiser-rotbart-im-kyffhaeuser
Tartışmalı ve videoda kullanılmayan: ordunun büyüklüğü (kronikler 50-100 bin+, modern 12-20 bin), boğulmanın mekanizması, kitabenin birebir sözü, Antakya'ya varış tarihi.

## Lisans tablosu
| görsel | kaynak | lisans | sürüm |
|---|---|---|---|
| img/arka.jpg (Göksu vadisi) | Commons 'KilGöksu04.jpg', Ziegler175, 2004 — https://commons.wikimedia.org/wiki/File:KilG%C3%B6ksu04.jpg | CC BY-SA 3.0 (kırpıldı, renk/parlaklık, blur) | A |
| img/kanit_1.jpg (anma taşı levhası) | Commons 'Gedenkstein Barbarossa Göksu02.jpg', Ingeborg Simon, 2012 — https://commons.wikimedia.org/wiki/File:Gedenkstein_Barbarossa_G%C3%B6ksu02.jpg | CC BY-SA 3.0 (kırpıldı) | A |
| img/kanit_2.jpg (minyatür, son kare) | Commons 'Sächsische Weltchronik- Barbaross ertrinkt im Fluss Saleph-Crop-WUS04509.jpg'; eser Staatsbibliothek zu Berlin Ms. germ. fol. 129, 14. yy; fotoğraf Wuselig — https://commons.wikimedia.org/wiki/File:S%C3%A4chsische_Weltchronik-_Barbaross_ertrinkt_im_Fluss_Saleph-Crop-WUS04509.jpg | eser {{PD-old-100-expired}}, fotoğraf {{Cc-zero}} (ham sayfadan doğrulandı) | A |
| karakterler | wojakland sad_monk_wojak, holy_roman_emperor_smug_wojak (chars/uret.py) | kanal standardı (27.10 kararı) | A |
Lisans kararı bekleyen görsel: yok. Kendi üretilmiş kupür/belge: yok.

## Hakem turları (puanlar hakem raporlarından, değiştirilmeden)
| Tur | Görsel | Takipçi | MUST | Uygulanan düzeltme |
|---|---|---|---|---|
| 1 | 6/10 | 6/10 | görsel 3 (kanıt 1 okunmuyor, kanıt 1 yarım satır, yüzler küçük); takipçi 4 ("serinlemek" başlıkta/metinde kesin hüküm, "aylardır" mektupla çelişiyor, "Ermenilerin önerdiği kestirme" tek kaynaklı, kanıt 1 okunmuyor/yarım satır) | A şövalye (konik miğfer, yüz ~175 px) yerine tonsürlü keşiş (sad_monk_wojak, 3x büyütüldü, height 0,55; yeni şok yüzü); imparator asa ve kilise dışarıda, sakalın ortasından kesildi, height 0,55; kanıt 1 yalnız Türkçe 8 satır, tam satırda (büyük harf ~32 px, 1080x579); başlık "Konya'yı alan Barbarossa, Silifke'de Göksu'ya girdi"; metin: serinleme "mektuba göre", "bir aydır", Jacques de Vitry ayrı, Ansbert ve Tyerman eklendi, Ermeni ayrıntısı çıktı, mektup yazarı "adı bilinmeyen, büyük olasılıkla din adamı", Barbaros cümlesi yumuşadı, anıtın 2012 taşınması; ek_maddeler'e arka plan notu |
| 2 | 7,5/10 | 8/10 | 0 (görsel: imparator yüzü ≈190 px ve keşişten farklı üslup SHOULD; takipçi: kanıt 1 büyük harf ~29-32 px SHOULD) | Tur 3 için: imparator düz MS-Paint 'holy_roman_emperor_smug_wojak' tabanına geçti (3x büyütüldü; sırıtan göz/ağız silinip sakin göz, düz kaş, düz ağız; saç/sakal kızıla; gerçek kişiye kötü yüz yok); arka plan sol kenarındaki toprak yol izi kırpıldı, doygunluk 0,21 |
| 3 | 8/10 | 8/10 | 0 | Tur 3 sonrası (yeni tur yok): takipçi SHOULD 1-2 metne uygulandı ("atıyla" çıktı: "uyarılara rağmen nehri geçmeye çalışırken"; "Haçlı tarihçisi Jacques de Vitry"); müzik klasik → kanal (istem kuralı); render + teslim + check |

## Bilinen kusurlar (hakemlerin kalan SHOULD'ları)
- İmparator: sağ şakakta sert kenarlı küçük kızıl saç yaması ve sakal altında beyaz çentik (tam boyda görünür, telefonda favori gibi okunuyor); taç fotoğraf dokulu, düz çizgiden biraz parlak.
- Keşiş 3x büyütüldü: çene çizgisinde hafif merdiven (yalnız tam boyda).
- Kanıt 2 (minyatür) üst kenarda yarım harfler: sayfa eğik, daha fazla kırpmak minyatürü keser.
- Kanıt 1: büyük harf ~32-37 px, kenar boşluğu ~10 px (okunuyor, sıkışık).
- Başlıkta yer adı yığılması (Konya, Silifke, Göksu); alternatifler yukarıda.
- TikTok metnine config'den varsayılan #gizem #olay etiketleri geliyor (kod değişmedi); TikTok metni 2.225 karakter (Instagram 2.158, YouTube 2.183, sabit yorum 1.655 / 224 kelime).
- Arka plan Göksu vadisi ama olayın tam noktası değil (ek_maddeler'de yazılı).
- `check`: müzik sırası [stil] uyarısı (yukarıdaki not).
- Hazırlıkta testler: 4 failed / 156 passed. Hepsi `tests/test_muzik.py` müzik sırası testleri, depodaki önceki tr bölümüne bağlı (bilinen, KOD_ONERILERI.md'de var). Üretimi etkilemiyor.

## Adım süreleri (yaklaşık, TR saati)
| Adım | Süre |
|---|---|
| Ortam ölçümü + hazirla.sh (34 sn) | 19:06-19:08 |
| Gündem + konu taraması + §5 tablosu | 19:08-19:14 |
| Araştırma (2 araştırmacı paralel: olgular, görseller) | ~19:14-19:30 |
| Karakter + görsel hazırlığı (kendim, paralel) | ~19:17-19:40 |
| episode.yaml → check → frames → render (render ~6 sn) | ~19:40-19:45 (sonraki turlarda tekrar) |
| Hakem turu 1-3 + düzeltmeler | tur başına ~10-15 dk |
| Son düzeltmeler, teslim, commit, push | ~19:43-19:50 |
(Saat ölçümleri oturum içinde kısmen tutarsız; toplam süre ~1 saatin biraz üstü.)

## Alt ajan çağrıları ve maliyet
- Wojak TR Araştırmacı × 2 (olgu doğrulama; serbest görsel avı), Hakem Görsel × 3 tur, Hakem Takipçi × 3 tur (aynı iş parçacıkları).
- Yaklaşık maliyet: ~15-25 USD (ana ajan + 8 alt ajan çağrısı; token sayacı yok, tahmin belirsiz).
