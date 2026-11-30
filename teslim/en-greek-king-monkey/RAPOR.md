# RAPOR: en-greek-king-monkey (Wojak Past Files, kanal: en) — (tur 2'de geçti)

**BEKLET: YOK.** Hakem çıtası tur 2'de geçildi (görsel 8/10, izleyici 8/10, MUST 0). 1920 olayı; yaşayan özel kişi, çocuk, süren dava yok. Maymunun sahibi (saray çalışanı) adlandırılmadı. Sepsis/yara ayrıntısı ve grafik görüntü yok. Smyrna 1922 yalnız tarih olarak, taraf bildirimi yok.
Not: `hazirla.sh` 1 test düştü (`tests/test_muzik.py::test_klasik_varsa_eski_ses`: müzik sırası denetimi gerçek depodaki önceki TR bölümüne bakıyor; önceki raporlarda da aynı, KOD_ONERILERI'nde kayıtlı). Font, referans, klasik ses, müzik OK; üretime devam edildi.

## Konu ve "What?!" cümlesi
Yunanistan Kralı I. Aleksandros 1920'de saray maymunlarından birinin ısırığından (sepsis) 27 yaşında öldü; Churchill "The Aftermath"te (1929, s. 386) "perhaps no exaggeration" diyerek çeyrek milyon kişinin "bu maymun ısırığından" öldüğünü yazdı. Video: ısırık anı → "Weeks later" → "Wait, that monkey killed the king?" → son kare gerçek 26 Ekim 1920 gazete manşeti "MONKEY'S BITES KILLED GREEK KING".
Replikler belgeli söz değildir (kral ve saray görevlisi rolü, kurgu).

## §5 puan tablosu (en kanalı: A = dünyaca bilinen çapa)
| Aday | Damar | A | B | C | D | E | Toplam |
|---|---|---|---|---|---|---|---|
| 1. Kral Aleksandros'un maymun ısırığı + Churchill (SEÇİLDİ) | kader ironisi / tuhaf ölüm | 2 (Churchill, Yunan-Türk Savaşı) | 2 (izleyicilerin çoğu bilmiyor) | 1 (kral) | 2 (olayın içinden, somut tehlike) | 2 (gerçek 1920 gazete sayfası + Tatoi villası) | 9 |
| 2. Mallory'nin karısının fotoğrafı, Everest 1924 (YEDEK; olgu kontrolü yapıldı: "reportedly" ile kullanılabilir) | dağcılık | 2 | 2 | 1 | 2 | 2 | 9 |
| 3. Napolyon'un tavşan avı, Tilsit 1807 (araştırılmadı) | tuhaf anekdot | 2 | 2 | 1 | 2 | 1 (dönem görseli zor, tek kaynaklı anlatı) | 8 |
Elenen: Mark Twain / Halley (B=1, iki önceki raporda da elenmişti).
Seçim: kanalın en iyi giden kalıbı tuhaf/ironik gerçek (Lustig, Hitler'in yeğeni, bat bomb, Cardiff Giant); bu konu kanalda yok (45 bölüm ve TR videoları grep'lendi), nükleer değil, gerçek gazete sayfası serbest bulundu (Mallory'de görsel avı yapılmadı). Mallory sert filtreyi geçer ama kahramanı ölü dağcı, ton daha ağır; yedek.
Yorum testi: ilk yorum "Aslında maymun savaşı çıkarmadı, Yunanistan zaten Müttefik desteğini kaybetmişti, Churchill abartıyor." Cevap: katılıyoruz; video yalnız ısırığı ve ölümü oynar, açıklama Churchill'in "perhaps no exaggeration" ifadesini "rhetorical line, not a body count; the war had many other causes" diye verir.
Damar (en'de 1-2-3 yok): son 7 teslim: WWII biyolojik silah planı, Titanic kehaneti romanı, Ay'ı nükleerle vurma planı, nükleer kaza/balıkçı, Ay'da yarasa-insanlar safsatası, Hess, Dickens; bu bölüm: kral/saray + hayvan kazası (alt tür yeni).

## Sahneler (14,0 sn, ffprobe 13,95)
1 A 3,0 "My dog is fighting a monkey, I'll stop it" (satır: "fighting / a monkey, ...") (kapak) · 2 B 2,0 "Majesty, bites can get infected" · 3 A 2,0 "Relax, it's only a monkey" · kart 1,5 "Three weeks later" · 5 B şok (aynı kutu) 2,5 "Wait, that monkey killed the king?" · kanıt 1 (1,5) Kral Aleksandros portresi 1917 · kanıt 2 (1,5, SON KARE) Victoria Daily Times 26.10.1920 manşeti.
Müzik: kanal (Gölge): önceki en bölümü (en-anthrax-cattle-cakes) `klasik` idi, konu ölüm içerdiğinden `kanal`. `check` uyarısız. Ses: −14,1 LUFS, tepe −1,5 dBFS.
Başlık (55): "The 1920 monkey bite Churchill said cost 250,000 lives". Seçenekler: "Churchill and the monkey bite that ended a Greek king" (ters köşeyi söyler); "A monkey bite in 1920: what Churchill said it cost". Başlık "tied to 250,000 deaths" idi; sansür aracı "deaths"i bozduğu için "lives" yapıldı.
YouTube hashtag: #history #greece #churchill (+#shorts botta); Instagram'da hashtag yok. Metin: 236 kelime.
Videoda bilerek yok: ısırık günü (2/3 Ekim çelişkili), köpek cinsi, ölüm saati (4 pm / 5.20 pm), maymun sahibinin adı, kuduz iddiası, ampütasyon tartışması, Smyrna ölü sayısı ve fail tartışması, kralın karısı.

## Hakem turları (puanlar raporlardan, değiştirilmeden)
| Tur | Görsel | İzleyici | MUST ve uygulanan düzeltme |
|---|---|---|---|
| 1 | 7/10, MUST 2 | 8/10, MUST 0 | Görsel MUST 1: son karede "Animal's Attack" satırı harf ortasından kesikti, tek geçiş LANCZOS + daha hafif unsharp (1,5/35), kırpım 535x404 -> 1080x816, satır tam. MUST 2: arka plan üst 0-4 satırı beyaz kartpostal kenarı (y=420-428 parlak çizgi) -> kırpım 32 px içeriden başlatıldı (1062 kare), üst satır L≈70. SHOULD uygulananlar: satır kırılımı "fighting / a monkey", S4 "that monkey" (izleyici), doygunluk 0,72/parlaklık 1,32 (ölçülen sat 0,22, parlaklık 127), kral portresi üst köşe gri dilimleri kırpımla azaltıldı. Uygulanmayanlar: başlık "blamed ... deaths" önerisi (sansür aracı "deaths"i bozar; "said cost" daha doğru), filigranın B yakasına binmesi (renderer). |
| 2 | 8/10, MUST 0 | 8/10, MUST 0 | Her iki tur-1 MUST kapandı (mp4'ten ölçüldü). Kalan SHOULD'lar (kabul edilen kusur): son karede ~2x büyütme, tarama şeritleri ve "Result." lekesi; arka plan kartpostal tanesi (sat 0,13, Laplace 16); portre üst köşesinde ince oval kenar; başlık-video bağı (Churchill videoda yok) ve kancanın gerilimsizliği; filigran B'nin yakasına biniyor (renderer); açıklamada arka planın c.1915 Tatoi kartpostalı olduğu yok (ek_maddeler'de var). |

## Bilinen kusurlar
- Arka plan 1920 değil c.1915 renkli kartpostal (Tatoi villası); modern öğe yok, ama kartpostal renklendirmesi var. Churchill bahçeyi "the royal Palace" diye anıyor; Tatoi yeri Wikipedia ve Royal Central'dan.
- Son kare gazete taraması yerel çözünürlükte ~2,06x büyütüldü (4440x5257 sayfa taraması en yüksek kaynak); başlık okunur ama el kitabının 1,5x önerisini aşıyor.
- A (kral) çıplak klasik wojak, kıyafet/taç yok; B gri takım elbiseli kit karakteri (dönem 1920 için makul).
- Churchill alıntısı videoda yok, yalnız açıklamada parça alıntılarla ("perhaps no exaggeration", "this monkey's bite"); "died" sansürü nedeniyle tam cümle yerine parçalar.

## Lisans tablosu
| Görsel | Kaynak | Lisans |
|---|---|---|
| arka.jpg | Commons "Aspiotis 276.jpg", Aspiotis kartpostalı c.1915 (Actia Nicopolis Foundation) | Public domain (commons.py bilgi) |
| ev_1.jpg | Commons "King Alexander of Greece oval with signature.jpg", Chusseau-Flaviens 1917, Royal Collection RCIN 2365086 | Public domain (commons.py bilgi) |
| ev_2.jpg | Victoria Daily Times 26.10.1920, IA victoriadailytimes19201026 (Commons PDF) | Public domain (1920 yayını) |
| karakterler | assets/kit/klasik/sakin; wojakland Grey Suit Wojak (b_sakin/b_sok) | kanal standardı, atıf gerekmez |
Kullanılmayan (araştırmacı bulmuştu): Boissonnas Atina 1920, Tatoi Palace 1900, Barbary makak (CC BY-SA 3.0).

## Adım süreleri (yaklaşık, tek tablo)
| Adım | Süre |
|---|---|
| Hazırlık + konu seçimi (istatistik, 3 aday) | ~8 dk |
| Araştırma (olgu + görsel, paralel, 2 alt ajan) | ~9 dk |
| Karakter + görseller + yaml + check/frames | ~10 dk |
| Render + ön kontrol + RAPOR taslağı | ~3 dk |
| Hakem tur 1 (paralel) + düzeltme | ~8 dk |
| Hakem tur 2 (paralel) | ~4 dk |
| Teslim, ders, push | ~4 dk |
| TOPLAM | ~45 dk |
Yaklaşık maliyet (tahmin; ölçülmedi): araştırmacılar ~$3-4, hakemler (2 tur x 2) ~$2-3, yapımcı ~$3-4; toplam ~$8-11.

## Hangi işi kim yaptı
- Yapımcı (ben): konu seçimi ve 3 aday puanı, karakter (uret.py, yon kaydı), gorsel.py, yaml, metinler, render, ses ölçümü, düzeltmeler, teslim.
- Wojak EN Araştırmacı #1: olgu doğrulama (/tmp/arastirma/olgular.md; Churchill s. 386 doğrulaması, yedek Mallory kontrolü).
- Wojak EN Araştırmacı #2: görsel avı (Commons/IA; arka plan 3 aday, kanıt 3, Victoria Daily Times sayfası). Commons aralığı 3 sn kullanıldı (CLAUDE.md 10 sn der); lisanslar yapımcı tarafından commons.py bilgi ile yeniden doğrulandı.
- Wojak EN Hakem Görsel (tur 1-2) ve Wojak EN Hakem İzleyici (tur 1-2): ayrı iş parçacıkları; raporlar /tmp/hakem/{1,2}-{gorsel,izleyici}.md.

## Hazırlık notu
`hazirla.sh`: FAIL satırı 1 test (müzik sırası testi, TR geçmişine bağımlı; ortam bozukluğu değil). Ayrıca `cp: kanal_orijinal_ses.m4a` wojak-en-ozel'de yok uyarısı, klasik ses wojak-ozel'den OK geldi. Bu bölüm `klasik` çalmaz (önceki en bölümü klasikti).
