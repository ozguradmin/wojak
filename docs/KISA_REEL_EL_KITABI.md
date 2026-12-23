# Kısa reel el kitabı (iki kanal: `tr` Tarihsel Wojak, `en` Wojak Past Files)

> **Her kısa reel oturumunda okunacak TEK dosya budur** (29.10.2026). Başka belgeyi baştan sona okuma; gerekirse §15'teki
> dizinden yalnız ilgili bölümü aç. Bu dosya eski okuma listesinin (ADIM_ADIM, STIL, OGRENILENLER, KONSEPT, GUNDEM,
> `kisa_reel.js` bağlamı) yerine geçer. Çelişki olursa sıra: hesap sahibinin yeni notu > `CLAUDE.md` sert kuralları >
> bu dosya > öteki belgeler. Ölçülerin kaynağı yine `STIL.md`'dir; burada yalnız gereken özü var.
> Hedef: bir reel **≤ 35 dk**, iki bağımsız hakemden **≥ 8/10 ve MUST yok**, bilinen kusur varsa RAPOR'da açıkça yazılı.
>
> **Üretim anahtarı (23.12.2026):** `tools/hazirla.sh` "ÜRETİM DURDURULDU" yazıp 3 koduyla çıkarsa hesap sahibi o kanalı
> durdurmuştur. Hiçbir şey araştırma, üretme, commit etme; tek cümleyle bildir ve oturumu bitir. (`en` 23.12'den beri kapalı.)

---

## 1. Sert kurallar (pazarlıksız)

1. **Gizli anahtarlar** yalnız ortam değişkeninde ya da `~/.config/wojak/secrets.env`'de; hiçbir dosyaya, loga, rapora,
   komut satırına yazılmaz.
2. **`wojak` deposu herkese açık.** Asla commit edilmez: `*.mp4`, `img/telifli/`, `assets/fonts/ozel/`,
   `assets/music/ozel/`, `referans/`, `.env`, çerez. Her commit'ten önce `git status` ve
   `git diff --cached --name-only | grep -E '\.mp4$|telifli|ozel/|referans'` (boş çıkmalı).
3. **Ağ:** genel tarayıcı User-Agent; e-posta ya da kişisel tanımlayıcı hiçbir başlıkta/istekte yok; vekil sunucu atlanmaz.
4. **Mahremiyet:** reşit olmayanın soyadı, anne-baba adı, okulu, mahallesi, bugünkü fotoğrafı hiçbir dosyada yok (yaml
   notları ve git geçmişi dahil). Özel kişilerin aile adı yazılmaz. Hidden Words listesi yalnız sohbette.
5. **Saygı:** kurbanla alay, grafik içerik, gerçek kişiye uydurma tırnaklı söz, yakın zamanda ölene "son söz" yok.
   Siyasi/etnik/dini kutuplaştırma konusu seçilmez.
6. **Olgu:** ekrandaki, başlıktaki ve metindeki her iddia ≥ 2 bağımsız kaynakla. Tek kaynaklı ya da tartışmalı olan
   "anlatılana göre / iddiaya göre" olur ya da çıkarılır. Efsane efsane diye anılır. Alıntı kaynaktan **birebir**.
7. **Yapay zekâ görseli yok.** Arka plan ve kanıt gerçek fotoğraf/belge ya da kendi ürettiğimiz gerçekçi kupür/belge;
   karakterler hazır wojak çizimi.
8. **Telifli görsel hiçbir sürüme girmez** (§9). Lisans şüphesi = BEKLET.
9. `teslim/` elle düzenlenmez: değişiklik `episode.yaml`'da, sonra yeniden üret. Düzeltme turunda `wojak/` ve `tools/`
   düzenlenmez; hata `docs/KOD_ONERILERI.md`'ye tek satır olarak yazılır.
10. Force-push ve geçmiş yeniden yazımı yok.

## 2. Hesap sahibinin kararları (hakemlerden önce gelir; en yenisi üstte)

- **24.12 Biçim:** hesap sahibi yalnız konunun değil "video editlemesinden video formatına, videoların üzerindeki metne kadar" her
  şeyin, özellikle YouTube için, iyileştirilmesini istedi. Yeni bölümler **tam ekran** (`layout: full`) ve **kısa replikli**: 4-6
  replik, çoğu 3-4 kelime, yaklaşık 2 saniyede bir kesme, 3 kanıt fotoğrafı, toplam 13,9 sn (§6, ölçüler STIL §T). Eskiden kalan
  "ortada kare", "13,5-14,0 sn", "0,5'in katı", "üç nokta yok", "height 0,48", "2 kanıt" kurallarına uyma. Hareket, efekt, etiket ve
  yapay zekâ görseli yine yok. İlk 10 bölümden sonra eski biçimle karşılaştırılacak (`izlenme_ozet.py` ikisini ayrı yazar).
- **23.12 İzlenme:** "Şu anki videolar pek izlenme almıyor, nadiren 1-2 tanesi izlenebiliyor; sistemi geliştir, gerekirse komple
  değiştir." §5 (iki şart, 8 aday, kör okuyucu puanı) ve §7 (tutan iskelet) bölümlerin gerçek izlenmesiyle yeniden yazıldı;
  kaynaklı ve puanlı konu listesi KONU_HAVUZU §A0. Aynı akşam ilk mesaj, yapımcının ve üç alt ajanın istemleri de bu kurallarla
  yeniden yazıldı; yapımcı Opus 5.6'ya, alt ajanlar Sonnet 5.6'ya geçti. "3 aday", "A-E puan tablosu" ve "son kare her gün farklı
  türde olsun" kuralları kalktı; eski bir belgede görürsen uyma. `en` üretimi hesap sahibi isteyene kadar kapalı
  (`URETIM_DURDUR` + konsolda duraklatma). 3B videolar ayrı bir projedir; bu üretim yalnız 2B yapar.
- **13.11 Müzik sırası (tr ve en):** "Hepsini kullanarak video üret artık; eski klasik müziğe diğerlerinden daha çok
  öncelik verebilirsin", iki kanal için. Kanalın bölümleri sırayla: önceki bölüm `klasik` değilse bu bölüm `klasik`;
  klasikse konuya göre öteki altı parçadan biri (§6). Klasik bölümlerin yarısında çalar; `check` sırayı denetler.
- **13.11 Müzik:** müzik artık **konuya göre** seçilir (§6 "Müzik" tablosu). İlk hava parçaları beğenilmedi ("oyun arka
  plan müziği gibi, wojak videolarına uymaz"); yenileri eski klasik sesin iskeletiyle ve bizim valsin ses motoruyla
  yapıldı, hesap sahibi dinleyip onayladı: "güzel olmuş hepsi". Beş hava: `gizem`, `merak`, `ironik`, `destansi`, `masal`.
- **12.11 Müzik (13.11'de genişledi):** "Sürekli aynı müzik sıkıyor." Eski klasik ses geri geldi (`music: klasik`): hesap sahibi
  kısıtlanan YouTube videolarını tek tek izledi, hiçbirinde bu ses yoktu; "en çok beğenilen eski olandı", "hep olmasa da
  yine kullanabiliriz". Konuya göre hava müzikleri (gizem, merak, ironik, destansı, masal) hazırlanıyor.
- **2.11 Onay yok:** "Neden onay adımı var, her şeyi onaylıyorum, paylaşsın." BEKLET yayını durdurmaz (§3); gündem paketi
  de doğrudan yayınlanır, bot yalnız yayından önce yasak haberi arar (§5 "Gündem"). Telegram onay düğmeleri kapatıldı.
- **1.11 Gündem (tr):** "Son bir haftada olmuş, gündemdeki bir olayı yaparsak ilgi çeker mi?" Veri evet diyor (Instagram'da
  haber dalgasından 3-6 gün sonra medyan 8,85M). Hesap sahibi onaylı akışı istedi: her oturum konu seçmeden önce gündeme
  bakar (§5 "Gündem"); güçlü olay varsa o günün videosu gündem olur. Onay düğmeleri 2.11'de kalktı: paket doğrudan
  yayınlanır, bot yayın yasağını yayından hemen önce ve sonraki 14 gün arar. Kırmızı çizgiler aynı (GUNDEM.md §2).
- **1.11 Sansür (tr):** "Açıklamada ve videonun üzerinde hassas yerlerde sansür: boğazını k\*sti, \*ldürdü." Hassas kelimeyi
  yumuşatma ("vefat etti", "hayatını kaybetti" yerine düz yaz: "öldürdü", "boğazını kesti"); sansürü araç yapar: açıklama,
  başlık ve sabit yorumda `censor.metin`, videodaki replik, kart ve üst yazıda `censor.ekran` (render kendiliğinden). Araç bir
  kelimeyi kaçırırsa elle yıldız koy. Hakemler: TR'de hassas kelimedeki `*`, `!`, rakam kasıtlıdır, yazım hatası sayılmaz.
  Yalnız özel ad bozulursa (`check` uyarır) başka kelime seç. EN değişmedi.
- **1.11 Konu:** "Videolar kalitesiz; eskiden cinayet, gerçek gizem atılıyordu, tutan onlardı. Daha viral olabilecek konular
  yapın." `sultanahmet-alti-minare` yorumlarda düzeltildi: izleyici "altın/altı"yı değil, Mekke'ye yedinci minare anlatısını
  biliyordu. §5 yeniden yazıldı. Ana damar yeniden **Türkiye'de geçen ürkütücü gizem/efsane ve tarihî facia/suç**; ünlü
  efsane yalnız bilinmeyen bir dönüşle. Puan tablosunda A artık "tanıdık çapa" değil **"Türkiye'de gösterilebilir yer"**.
  1. damar art arda gelebilir; yalnız aynı alt tür (iki mezarlık, iki mağara) art arda gelmez. İlk mesaj da buna göre
  güncellendi.
- **31.10 Ses:** "Videolarda müzik kısık." Hedef **−14 LUFS entegre, gerçek tepe ≤ −1,5 dBTP** (YouTube'un referans
  seviyesi). Eski −29,5 LUFS altın dönem reellerinin ölçüsüydü; telefonda öteki videoların ~15 dB altında kalıyordu.
  Render bunu kendisi ayarlar (`config.LOUDNESS_*`); imza müziği tepe sınırı yüzünden ~−14,3 LUFS çıkar, bu normaldir.
- **31.10 Konu:** izlenmeyi en çok konu ve ilk replik belirliyor; §5 veriyle yeniden yazıldı. Puan tablosu zorunlu.
- **27.10 Karakter lisansı:** `assets/kit/` ve kütüphane karakterleri (wojakland, wojakparadise, HF `clayshoaf/Wojaks`)
  kanal standardıdır ve serbesttir; lisans sayfası olmaması BEKLET nedeni değildir, atıf gerekmez. Filigran, imza ya da site
  adı taşıyan karakter kullanılmaz (tam boyda bak). Karakter PNG'leri `episodes/<id>/chars/` altında commit edilir.
  Lisans kuralları yalnız kanıt, arka plan ve kupür içindir.
- **25.10 Bakış:** `faces:` yazılmaz; PNG'nin kendi yönü `yon` ile kaydedilir (§10). İki yayımlanmış reel'de karakter
  dışarı bakmıştı.
- **22.10 Müzik (13.11'de değişti, yukarıda):** imza `music: kanal` (bizim `imza_v2_golge.m4a`) hüzünlü konuların
  parçasıdır; varsayılan artık sıradır (klasik, sonra konuya göre).
- **22-23.10 YouTube:** herkese açık yükleme, hikâye metni yorum olarak; bunu yayın botu yapar. Elle yükleme yok.
- **21.10 Son kare:** telifli gazete sayfası kullanılmaz. Düz "alıntı kartı" (kâğıt + yazı + çizgi) hesap sahibinden
  **1/10** aldı (iki hakem 8/8 vermişti): son kare ya gerçek serbest belge ya da gerçek sanılacak kalitede kupür (§9).
- **16.10 Görsel:** yapay zekâ görseli yok; gerçek görseller daha iyi.
- **13.10 Kıyafet ve yüz:** kıyafetli karakter **hazır** bulunur (wojak başına kıyafet boyanmaz, yama/dikiş izi yok).
  Yüz varyantları temiz: aynı çizgi kalınlığı, telefonda okunur fark.
- **13.10 Metinler:** Instagram açıklamasında hashtag yok (YouTube'da 2-3 serbest). Başlık "AI slop" gibi durmaz: abartı
  sıfatı, emoji, "ŞOK" yok; merak boşluğu + somut ayrıntı (yer, sayı, kişi).
- **13.10 Çıta:** "Yapayım geçeyim değil, benchmarktasın gibi." Bilinen kusurla sessiz teslim yok; varsa RAPOR'da yazılır.
- **09-12.10 Referans:** ilk parti 3/10 aldı (atıf yazıları, dışarı bakan karakterler). Onaylı referans seti:
  `van-depremi-azra-bebek`, `canakkale-kayip-tabur`, `kiz-kulesi-efsanesi`, `talidomit-turkiye`. 8'den 9'a cila değil
  **konu** taşır: az bilinen, doğrulanabilir, "bekle, NE?!" dedirten olay.

## 3. Ekip, turlar, BEKLET ve yayın

**Roller.** Yapımcı (tr: Opus 5.6; araştırmacı ve hakemler Sonnet 5.6; güncel sürüm konsoldadır) bölümü kurar ve **kendini hiç puanlamaz**.
- **Araştırmacı alt ajanı:** olgu doğrulaması (olgu tablosu + kaynaklar + güvenli ifade + hikâye taslağı), görsel avı
  (1 geniş arka plan + 1 yedek, 3 kanıt, karakter önerisi, lisanslar, temas sayfası). Yapımcı bu işleri kendi bağlamında yapmaz;
  yalnız özet dosyaları okur (`olgular.md`, `gorseller.md`).
- **Araştırmacı bütçesi (31.10; araştırmacılar oturum maliyetinin ~%40'ı, $5-8):** en çok **2 iş parçacığı** (olgu,
  görsel); ayrı "konu tarama" oturumu açma, adayları §5 ile sen çıkar, araştırmacıya yalnız seçilen konu + 1 yedek
  gitsin. Görsel avı en çok ~15 araç çağrısı: yalnız `tools/commons.py madde|kategori|ara|bilgi|indir`, önce `madde` (Commons sayfasını web_fetch ile
  açma, bağlamı şişirir); ilk uygun arka plan + 3 kanıt bulununca dur. Bulunamazsa kupür kararını yapımcı verir.
- **`web_fetch` yalnız `web_search` sonucunda ya da açtığı bir sayfada gördüğü adresi açar (24.12).** Havuzdan ya da dosyadan okunan
  adresi doğrudan açmaya çalışma: önce sayfanın başlığını ya da konuyu `web_search` ile ara, çıkan adresi aç. Araştırmacıya ve hakeme
  adresle birlikte sayfa başlığını da ver.
- **İki bağımsız hakem alt ajanı** (taze bağlam, dosyaya dokunmaz): görsel (telefonda okunuyor mu, yüz ve duygu, kırpım, kanıt; ölçü
  STIL §T) ve takipçi + senaryo + olgu (kaynak URL'lerini açarak ≥ 5 olgu). İstemler: `docs/is_akislari/kisa_reel.js` içindeki
  JUDGE_VISUAL / JUDGE_FOLLOWER; okuma listesi olarak hakeme yalnız bu dosyayı ve `STIL.md` §T'yi ver. **Eski kare reel'lerle
  karşılaştırma yok** (24.12): siyah bant olmaması, büyük yazı, kısa replik ve "..." kusur değildir.
  Puan çapaları: 10 = telefonda ilk bakışta durdurur, hiçbir kusur görünmez; 8 = takipçi hiçbir şeyi yadırgamaz; 6 = anlaşılıyor ama
  sönük ya da özensiz. En zayıf görünen öğe genel puanı sınırlar.

**Turlar.**
- Tur 1 iki hakemden **≥ 8 ve MUST yok** ise 2. tur YAPILMAZ: SHOULD'ları uygula, `check` + kendi kare kontrolünle doğrula.
- MUST varsa düzelt, aynı hakem iş parçacığına 2. turu ver; hakem önceki MUST listesini satır satır kapatır.
- **En fazla 2 tur** (23.12; önce 3). Hakem puanıyla izlenme arasında ilişki yok (78 bölüm): cila turu para harcar, izlenme
  getirmez. 3. tur yalnız olgu hatası, bozuk görüntü ya da şart kusuru (replikte özel ad, izsiz ilk kanıt; §5) kaldıysa yapılır. Çıta
  geçilmediyse ya da son turdaki düzeltme yeniden puanlanmadıysa → `BEKLET`.
- Hakemler çelişirse §6 ve STIL §T ne diyorsa o yapılır. Hakemin önerdiği sayıyı kareye bakmadan uygulama. Hakem repliği uzatmanı
  isterse uzatma: anlaşılmayan şeyi başka kısa bir sözle anlat.

**BEKLET** (bölüm klasöründe `BEKLET` dosyası, içinde **tek satırlık neden**) şu durumlardan biri varsa yazılır: çocuk,
son 10 yılda ölmüş kişi, yaşayan özel kişi, süren dava, hakem çıtası geçilmedi ya da MUST kaldı, kanıt/arka plan/kupürde
lisans şüphesi. Karakter lisansı BEKLET nedeni değildir. **2.11'den beri BEKLET yayını durdurmaz** (hesap sahibi: "her
şeyi onaylıyorum, paylaşsın"): bot paketi yayınlar, nedeni Telegram'daki "Yayında" mesajına not olarak yazar. Yani
yayınlanmaması gereken bir paketi teslim etme; sorun düzelmiyorsa konuyu değiştir.

**Yayın.** Özel depodaki GitHub Actions botu teslimi push'tan **~10 dk sonra** yayınlar (yayından önce `DURDUR`'a tekrar
bakar): `tr` → `wojak-ozel/teslim/<id>/`, `en` → `wojak-en-ozel/teslim/<id>/`. Bir kanalın bölümü asla öbür depoya konmaz.
- **BEKLET kararı teslim commit'inden ÖNCE verilir;** BEKLET varsa aynı ve tek commit'e girer. Sonradan BEKLET commit'i
  atılmaz (27.10'da `en-mincemeat` yayına girdikten 8 sn sonra BEKLET eklendi; video zaten yayındaydı).
- `YAYINLANDI.json`'a ve `ONAY.json`'a dokunma. YouTube'a elle yükleme yok (bot çift yükler).
- **Onay adımı yok (2.11):** 1.11'de kurulan Telegram onayı ("Yayınla / Yayınlama" düğmeleri) hesap sahibinin isteğiyle
  kapatıldı (`ONAY_GEREK: "0"`). Yayını yalnız `DURDUR` dosyası durdurur; onu hesap sahibi ya da bot (gündemde yasak
  haberi) koyar, ajan koymaz.
- Instagram'ı hesap sahibi Telegram'dan paylaşır; bölüme özel notlar `ek_maddeler`'e.
- `tr` (31.10): bot YouTube'dan sonra Buffer ile Facebook sayfasına reel ve TikTok'a da paylaşır; Facebook metni
  `instagram_aciklama.txt`, TikTok metni `tiktok_aciklama.txt` (2.200 karakteri aşarsa hikâyenin son paragrafları
  kısalır; başlık, soru, atıflar ve hashtag'ler kalır). İkisinde de görsel atıfları eksiksiz olsun. Hazır bir bölümü belli saate bırakmak için klasöre
  `YAYIN_ZAMANI` (ISO zaman, ör. `2026-11-01T09:00:00+00:00`) konabilir. 31.10'dan beri TR üretimi günde bir (19:00);
  3.11'den beri EN de günde bir (New York 12:15, önce 12:15 ve 18:15; kredi azaldığı için).

## 4. Hızlı başlangıç (çalışan yol, sırayla)

1. **Ortam (~3 dk):** `bash tools/hazirla.sh <özel-depo-yolu>` (bağ, iki deponun varsayılan dalı + pull, pip, font,
   referans, kısa pytest özeti, müzik kontrolü). Çıktıdaki uyarıyı düzelt, sonra devam et. Elle kurulum gerekirse:
   `mkdir -p /home/user` bağdan ÖNCE; depolar ayrık HEAD'de açılır, dosya yazmadan varsayılan dala geç.
2. **Konu (~4 dk, videonun kaderi burada belli olur):** `tr`'de önce gündem taraması (§5 sonundaki "Gündem", ~3 dk); uygun olay
   yoksa `python tools/izlenme_ozet.py <özel-depo>`, sonra §5 "Günün seçimi": KONU_HAVUZU §A0'ın en üstteki kullanılmamış 8 konusu
   + varsa kendi adayların (kör okuyucu puanıyla). En yüksek puanlıyı al, sert filtreyi ve yorum testini uygula. §A0'daki replikler
   taslaktır: olguyla çelişen yeri düzelt, iskeleti ve ilk cümlenin gücünü koru.
3. **Araştırma (alt ajan, paralel ~8 dk):** olgu + görsel + karakter önerisi, §3 bütçesiyle. Sen bu arada karakter kitine bak.
4. **Bölümü aç:** `python -m wojak new <id>` (en: `python -m wojak new en-<id> --kanal en`). Şablon: §8.
5. **Görseller:** `python tools/commons.py madde|kategori|ara|bilgi|indir ...` (`--help`; önce `madde "<yer>"`); kendi Commons/429 betiğini YAZMA. Kanıtı ve arka
   planı §9'a göre hazırla (`episodes/<id>/gorsel.py`).
6. **Karakterler:** §10. Her PNG'yi tam boyda aç, `yon` ile kaydet, ters köşe varyantını hazırla.
7. **Döngü:** `python -m wojak check episodes/<id>` (hiç `[stil]` uyarısı yok; çıktıyı `grep -v "^ "` ile süzme, `[stil]`
   satırları girintilidir) → `python -m wojak frames episodes/<id>` → `serit_telefon.jpg`'ye bak (Shorts düğmeleri üstünde) →
   `python -m wojak render episodes/<id>` → `python -m wojak bakis episodes/<id>` → `out/<id>/kareler/bakis.jpg`'ye bak →
   `python -m wojak teslim episodes/<id>` (düzeltme turunda bilinçli `--zorla`).
8. **Ön kontrol (~3 dk):** §11'deki liste. Hakemden önce bulunan her sorun bir tur kazandırır.
9. **Hakemler:** iki alt ajan paralel (§3).
10. **Son kontrol:** §12. BEKLET kararı (§3). RAPOR.md (§13).
11. **Teslim:** paket → özel depo, tek commit, push. Herkese açık `wojak`'a bölüm dosyaları (yaml, betikler, `chars/`,
    serbest `img/`) ve `data/karakter_yon.json`'daki **yalnız kendi girdilerin**. Gündem bölümü herkese açık depoya girmez
    (§5 "Gündem").
12. **Ders:** `docs/DERS_KUTUSU.md`'ye en çok 10 satır, yalnız gerçekten yeni olan (§14).

Süre bütçesi: ortam 3 · konu 4 · araştırma 8 (paralel) · karakter 5 · yaml→render 4 · ön kontrol 3 · hakem 5 · teslim 4.
Kabuk komutlarını toplu çalıştır (tek betikte birden çok adım); tek tek kare yerine tek birleşik sayfaya bak
(`serit.jpg`, `bakis.jpg`, 360-390 px temas sayfası). Büyük görseli tam çözünürlükte bağlama alma.

## 5. Konu seçimi (23.12'de bölümlerin gerçek izlenmesiyle yeniden yazıldı; en büyük kaldıraç budur)

**İlk komut:** `python tools/izlenme_ozet.py <özel-depo>` (tek ekran: medyan, tutanlar, tutmayanlar, son 7 bölüm). Oradaki
`kat` = bölümün ilk 48 saati ÷ komşu bölümlerin medyanı. Ham izlenmeye değil `kat`'a bak. Aşağıdaki liste eskirse araç geçerlidir.
24.12'den beri iki ölçü daha verir: **kaldı** (akışta kaydırmadan izleyenlerin tahmini yüzdesi: 65 üstü iyi, 55 altı kötü; ilk kare ve
ilk repliğin notu) ve **kaçış** (son bölümlerde izleyicinin hangi replikte gittiği; o replik uzun ya da boştur, benzerini yazma).

**Veri ne diyor.** 2B bölümlerin 48 saat medyanı 7 bin; 73 bölümden 8'i bütün izlenmenin yarısını getirdi. Fark konu ve hikâyede.
İzlenmeyle **ilişkisi çıkmayanlar:** yapımcının kendi konusuna verdiği puan (50 bölümün hepsi 8-10 almıştı; ilişki 0,01),
hakemlerin kalite puanı, müzik, haftanın günü, aynı gün başka video çıkması. Bunlarla uğraşma. **İlişkisi çıkan:** kaydırmadan
izleyenlerin yüzdesi ile izlenme yüzdesi (ikisinin çarpımı ile izlenme 0,68) ve **başa sarıp yeniden izleme** (0,62). En çok başa sarılanlar kan
izi, Sarıkız, Hayırsızada'nın köpekleri, Ölüdeniz, Alanya, Kanlıdivane; en az sarılanlar Hannibal, Schliemann, Cendere, Hope: farkı hikâye yaratıyor (§7).
Replikte özel ad başa sarmayı değiştirmiyor (68'e 70), kaydırmadan izleyeni biraz düşürüyor (%61'e %64; 69 bölüm).

| Tuttu (`kat`) | Tutmadı (`kat`) |
|---|---|
| Mardin medresesinin duvarındaki kan izi **23** (376K) · Kanlıdivane aslan çukuru 6,7 · Sarıkız: iftirayla zirveye bırakılan kız 6,4 · Ölüdeniz: oğluna inanmayan kaptan 6,0 · Alanya: idam mahkûmuna üç taş 5,8 (248K) · Sultanahmet'in altı minaresi 4,9 · Cehennem çukuru 4,1 · kapıyı cellat sanıp açmayan şehzade 4,1 · evin sekisinin altından 62 ölü 3,8 | Silifke'de boğulan imparator 0,2 · Cendere'nin sütunu 0,2 · Sokullu'nun duası 0,2 · Hope elması 0,4 · Hannibal 0,5 · Schliemann 0,5 · Gevher Nesibe 0,5 · Hacivat ile Karagöz 0,5 · Nika isyanı 0,6 · Sardes'in askeri 0,6 · Celsus 0,6 · denizaltı, uçak ve gar faciaları 0,6-0,7 |

**Kör sınama (23.12).** İzlenmeyi bilmeyen üç ayrı okuyucu 61 bölümü puanladı. Aşağıdaki iki şartı geçen ve kör puanı 13/20 ve
üstü olan 12 bölümün medyanı **2,9 kat**: 7'si 2 katı geçti, 0,8'in altında kalan yok. Öteki bölümlerin medyanı 0,9. Aday sayısı da önemli: rastgele seçilen bölüm %26, 3 adayın en yüksek puanlısı %41, **8 adayın en
yüksek puanlısı %55** ihtimalle 2 katı geçiyor; tutmama ihtimali %31'den %7'ye iniyor. Bu yüzden konu 8 adaydan ve kör puanla seçilir.

**İki şart (biri "hayır"sa aday düşer):**
1. **Replikte özel ad yok.** Kişi, hanedan, halk, kurum ve yer adı replikte geçmez; yerin adı yalnız başlıkta ve açıklamada.
   "Padişahım", "usta", "kaptan", "oğlum" serbest. Ad gerektiren konu bu şarttan geçmez.
2. **Bugünkü iz.** Hikâyenin yeri ya da nesnesinin **kendisi** bugün Türkiye'de duruyor, gidip görülebiliyor ve serbest fotoğrafı
   var; izleyici "gidip gördüm" ya da "bizim oralarda" yazabiliyor.

**Puanı yükselten şeyler (eleme değil, yazarken hedef):**
- **İlk cümle:** tek başına en güçlü ölçüt. Sıradan biri, somut bir tehlike, yasak ya da imkânsızlık (aşağıda örnekler).
- **Açıklık:** hikâyeyi hiç duymamış biri ne olduğunu yalnız repliklerden anlar. Dışarıdan bilgi gerekiyorsa eksik adımı repliğe koy.
- **Tehlikede sıradan insan** (kız, çırak, çoban, mahkûm, kaptanın oğlu, köylü) ya da **ürkütücü iz** (duvardan çıkmayan kan,
  dibi Cehennem denen çukur, evin altındaki ölüler).
- **Tek nesne:** gözle görülen tek şey (leke, taş, çukur, fener, su, anahtar) başta ekilir, sonda anlam değiştirir.
- **Geri alınamayan yanılgı ya da haksızlık:** inanmamak, iftira, kuralı çiğnemek.
- "Tek cümlede irkiltiyor mu?" sorusu yazarken yararlı ama **eleme sorusu değil:** okuyucular bu soruda anlaşamadı ve 6 katı geçen
  iki bölümü eledi.

**Günün seçimi (~4 dk):**
1. `docs/KONU_HAVUZU.md` **§A0**'ın ilk 10 konusunu oku (komut dosyanın başında): kaynağı bulunmuş, kısa replikleri yazılmış, kör puanı
   verilmiş konular, en yüksek puan üstte. Puan üç okumanın ortalamasıdır; "(tek okuma)" yazan konu seçilmeden önce bir kez daha
   okutulur. En üstteki kullanılmamış 8 konu bugünün adaylarıdır. Yapılmış mı diye `teslim/` klasöründe grep'le.
2. Kendi adayın varsa (tutan bir bölümün kardeşi, mevsim, yıldönümü) repliklerini yaz, **iki ayrı** kör okuyucuya puanlat, ortalamasını
   al. Listedeki bir konunun repliğini değiştirdiysen o da böyle.
3. İki şartı geçenlerin **en yüksek puanlısını** seç. Aradaki fark 1 puan ve altıysa önce tutan bölümün kardeşi, sonra son 3
   bölümden farklı olan. Kendi beğenin puanı değiştirmez.
4. 13'ü geçen aday yoksa okuyucunun "sorun" notuna göre replikleri yeniden yaz ya da yeni aday bul; sınırı düşürme.
5. §A0'da 13 ve üstü, fotoğrafı hazır konu 8'in altına indiyse o gün 3 yeni aday daha yaz, puanlat ve puan sırasına göre listeye ekle.

**Kör okuyucu (Wojak TR Araştırmacı'nın YENİ bir iş parçacığı, ~1 dk, araştırmadan önce).** Olgu ya da görsel araştıran iş parçacığına
verme: hikâyeyi bilen okuyucu kör değildir. **İletiyi araç hazırlar:** `python tools/kor_okuma.py --no 7 --ek aday.txt --tohum 2`
(puansız, karışık, içinde ölçek için bilinen üç bölüm; her okuyucuya başka `--tohum`). Çıktıyı olduğu gibi yapıştır; hangisini
istediğini, eski puanları ve bu bölümü anlatma. Kodların karşılığı: aynı komut + `--eslesme`. **Ölçeği denetle:** Sokullu, Ölüdeniz ile
Mardin'in ortalamasından en az 2 puan düşük çıkmalı, çıkmadıysa okuma bozuktur, yeni okuyucuyla yinele. Üçünün ortalaması 11'dir: okuyucu
12 verdiyse bütün puanlarından 1 düş, 10 verdiyse 1 ekle. İstemin metni (araç buradan okur, `>` satırlarını bozma):
> Read no files. You are an independent rater of story drafts for 14-second Turkish vertical videos (dialogue between two ordinary
> characters, ending on one real photo). For each draft give 1 or 0. ad: the lines contain NO proper name (person, dynasty, nation,
> institution, place). iz: that object or place still stands in Turkey today and a visitor can go and see it. Then give 1-10.
> cekim: how likely an ordinary Turkish viewer is to watch to the end, replay it and send it to a friend. ilk: how strongly the FIRST
> line alone stops someone from scrolling away. Also acik (1 or 0): a viewer who has never heard the legend understands what happened
> from the lines alone (0 if the danger, or whose grave/what thing it is, never appears in the lines). Judge ilk and acik as if the
> title and the summary did not exist: "burada", "bu", "onu" pointing at something that no line names means acik 0. sorun: the weakest point in one
> short Turkish sentence. Very short, broken-off lines are the house style: never ask for longer lines.
> Scale anchors. "Bu taşı denize atarsam idamdan kurtulacak mıyım? / Üç taşın var, olmazsa uçurumdan atılırsın / Bir şey olmaz,
> deniz hemen aşağıda / Bekle, taş neden denize ulaşmıyor?" = cekim 8, ilk 8. "Tunç yılanlara dokunan olursa şehri yılan basar / Bir
> şey olmaz, tunç kendiliğinden kırılmaz / Bir padişah yılanın çenesini kırınca yılanlar çıkmış / Bekle, kimse yokken üç baş nasıl
> düştü?" = cekim 5, ilk 5. "Bu köprü bin yıl durur, dört sütunuyla birlikte / Dördüncüsü Geta'nınmış, ağabeyi onu hiç sevmez / Bir şey
> olmaz, kardeş kardeşe kıymaz / Bekle, Geta'nın sütunu nereye gitti?" = cekim 4, ilk 3. Most drafts belong between 4 and 7.

Puan = `cekim` + `ilk` (20 üzerinden). `acik` = 0 ise eksik adımı repliğe koyup yeniden puanlat. Sonucu RAPOR'a yaz.
**Puan ne kadar güvenilir (24.12):** aynı 43 taslağı üç okuyucu ayrı ayrı okudu; ilişki 0,6-0,7, tek okuma 2-3 puan şaşabiliyor (bir
konu 16 ve 11 aldı), üçünün ortalaması oturuyor. Bilinenler: Ölüdeniz (6 kat) 12, Mardin (23 kat) 12, Sokullu (0,2 kat) 8,7. Puan zayıfı
ayıklar, en iyiyi söylemez; sınır 13 kalır. Bir replik değişince puan 3'e kadar oynar (beğenerek düzelttiğim on konudan üçü kötüleşti).
**Okuyucuların en sık dört itirazı (60'tan fazla taslak):** "o, onu, şahları" kimi anlatıyor belli değil · cevap ikinci replikte
verildiği için sona merak kalmıyor · son soru baştan bilinen şeyi yeniden soruyor · ilk cümle sakin bir bilgi cümlesi.
**Kısa repliklerde yeni itirazlar (24.12, 50 taslak):** hikâyenin anahtarı ekrandan düşmüş (Alanya'dan "idam" çıkınca puan 16'dan 13'e
indi) · son söz az sonra görünecek fotoğrafı tarif ediyor · en çarpıcı sayı hiç geçmiyor · "çocuk haber verir, büyük inanmaz"
kalıbı arka arkaya gelince aynı video sanılıyor.

**Damarlar:**
1. **Türkiye'de belli bir yerin insan efsanesi ya da ürkütücü izi.** Haftada en az 4. En çok izlenen beş 2B bölümün beşi de böyle.
2. **Sıradan birinin gündelik işte dev ya da ürkütücü bir şey bulması** (tarlaya verdiği su kayboluyor → yeraltı şehri; evin
   tabanından ölüler çıkıyor). Haftada en çok 2.
3. **Yakın geçmişten, yeri belli, tuhaf gerçek olay ya da söylenti** (cinli hamam söylentisi 2,3 kat, kameraya yansıyan aslan 5,6);
   sert filtreden geçer, kimsenin adı yok. Haftada en çok 1. Savaş, kaza, isyan ve suikast faciaları bu kanalda 0,2-0,7'de kaldı.

**Seçme (veriyle zayıf):** padişah/paşa/komutan/imparator hikâyesi, savaş ve ordu, diplomasi, arkeolog ve kazı bilgisi, yapı
tekniği ya da kayıp parça, belge ve harita, müze nesnesi, yabancı ünlü, ulaşım "ilk"i, tılsım ve kâhin, kelime oyunu, yalnız
"aslında öyle değilmiş" düzeltmesi, herkesin bildiği masalın aynısı.

**Kardeş kuralı:** `kat`'ı 3 ve üstü olan bir bölümün **kardeşi** (aynı duygu, aynı tür nesne, başka yer) en güvenli seçimdir;
hangi bölümün kardeşi olduğunu RAPOR'a yaz. Aynı alt tür (iki leke, iki çukur) art arda gelmez, araya en az 3 bölüm girer.

**`en` kanalı (23.12'den beri kapalı).** Açılırsa aynı yöntem; Türkiye şartı yerine dünyaca bilinen çapa.

**Yorum testi (seçmeden önce):** konuyu bilen bir izleyicinin yazacağı ilk yorumu yaz ("Aslında..."). O yorum videodan daha
ilginçse ya onu dönüş yap ya da konuyu bırak. Aynı olayın birden çok anlatısı varsa daha yaygın ve belgeli olanı oyna.
**Taraf sorusu:** sabit yorumun son sorusu iki tarafı olan bir soru olsun ("Sen üç taşı atar mıydın?", "Kaptan haklı mıydı?");
bilgi sorusu değil. Bunları RAPOR'a yaz.

**Damar dengesi:** RAPOR'a son 7 teslimin damarını (1, 2, 3) ve `kat`'ını yaz.

**Sert filtre (aday araştırmaya gitmeden elenir):** son 10 yılda ölmüş ya da yaşayan özel kişi, çocuk, süren dava, güncel
olay (güncel olay yalnız aşağıdaki "Gündem" yolundan girer). Bunlar BEKLET demektir: 30.10'da `uluburun-kulakli-biskuvi` süngerci Ocak 2026'da öldüğü için $20 harcayıp yayına
çıkamadı. Bunu konu adımında araştırmacıya ilk soru olarak sor.

**İlk replik = kapak.** Shorts akışında ve Instagram ızgarasında görülen ilk kare budur; kaydırıp geçme orada olur.
- **Tutanlar:** "Amca, duvardaki bu lekeler neden hiç çıkmıyor?" · "Mahkûmu çukura atın, aslanlar aç bekliyor" · "Köy seni
  konuşuyor kızım, seni bu dağda bırakıyorum" · "Baba, gemi parçalanacak, şu koya sığınalım" · "Bu taşı denize atarsam
  idamdan kurtulacak mıyım?" · "Kapıyı açmam, beni boğmaya geldiniz". Hepsinde ilk cümlede bir insan ve bir tehlike var.
- Altın dönem (10M+): "İmam bey bu mezarlar ayrı değil miydi, nasıl birleşti?" · "Gece yarısı oldu, hadi ayin yapalım" ·
  "Olamaz, otobüs kaza yaptı" (`STIL.md` §14).
- **Tutmayanlar:** "Bu köprü bin yıl durur, dört sütunuyla birlikte" · "Kuşatma var ama miğferim yuvarlandı, inip alayım" ·
  "Evet efendi, deneme seferleri başladı" · "Şliman Bey Truva'da Priamos'un hazinesini bulmuş".
- Kural: sıradan biri karşısındakine somut, değerli ya da tehlikeli bir şey söyler. Özel ad, kurum adı, belirsiz zamir yok.
- **Kısa hâli (24.12'den beri böyle yaz, en çok 6 kelime):** "Kızımı ikiye böleceğim" · "Duvarda insanın fiyatı yazıyor!" · "Baba, kaya
  açıldı!" · "Günahkâr bu delikten geçemez" · "Örtüyü sakın kaldırma!". İmkânsız ya da yasak bir şeyi düz söyler. Gündelik iş cümlesi
  durdurmaz ("Dal çatıya dayandı, keselim").
- **Neyin başındayız? (24.12 provası):** hikâyenin nesnesi ya da yeri ilk iki replikte **adıyla geçer ya da ilk karede görünür**; ikisi
  birden en iyisi. "Burada", "bu", "şu" yalnız ekranda gerçekten görünen şey için. "Günahı olan burada sıkışır" denirken arkada ova
  vardı; iki hakem de "neye sıkışıyor?" diye sordu, ilk söz "Günahkâr bu delikten geçemez" oldu.

**YouTube başlığı:** en çok 60 karakter, 45-55 iyi; yerin adını içerir ("Mardin'deki medresenin duvarından çıkmayan kırmızı lekeler",
"Alanya Kalesi'nde idam mahkûmuna üç taş verilirmiş"); tek merak boşluğu; kişi adı yok. Akışta başlığın yalnız ilk satırı rahat okunur:
**tuhaf olan şey ilk 40 karakterde** geçsin. 70 karakteri geçen üç başlığın üçü de en az tutan videolar arasında (kaldı %46-50).

**Veri dosyaları** (özel depo):
- `istatistik.csv` (YouTube, günlük): yukarıdaki araç okur; elle baştan okuma.
- Aday kaynağı: önce `docs/KONU_HAVUZU.md` **§A0** (kaynakları ve kör puanı içinde; araştırmacı yalnız kalan olguları ve görseli
  tamamlar), sonra §A. §A ve ötesi doğrulanmamış fikirdir. Kendi bilgin de serbest: aynı iki şart, aynı kör puan.

- **Tekrar yok:** kanalda yapılmış konu seçilmez. `data/videos.csv`, `data/instagram_reels.csv`, `data/olay_metinleri.md`,
  `episodes/`, `KONU_HAVUZU.md` ve özel deponun `teslim/` klasöründe grep'le (`3d-*` klasörleri de kanalın videosudur).
  Aynı alt tür art arda gelmez.

**Gündem (1.11, yalnız `tr`; hesap sahibi onayladı).** Konu adayından önce gündeme bak (~3 dk):
`python tools/gundem.py --saat 72 --ilk 15`, sonra `out/gundem/<tarih>.md`. Bugünün videosu ancak şunların hepsi varsa
gündem olur:
- olay `GUNDEM.md` §2'den **en az 3 "evet"** alıyor ve hiçbir kırmızı çizgiye değmiyor (yayın yasağı, çocuk kaybı ya da
  istismarı, cinsel suç, intihar, terör faili, siyasi konu, kimlikleri netleşmemiş taze olay);
- haber dalgası **1-6 gün önce** (Instagram: 3-6 gün medyan 8,85M; 10 gün ve üstü 0/6), ≥ 10 kaynak ya da Trends'te;
- tek yüzü olan bir insan hikâyesi ve resmî açıklama var (kayıp, ölüm, suçta valilik, emniyet ya da savcılık);
- son 7 günde en çok 1 gündem teslimi var (haftada en çok 2).

Yoksa normal konuya geç; çoğu gün böyle olur. Gündem adaylarına kör puan uygulanmaz: RAPOR'a en iyi 3 gündem adayını
GUNDEM.md §2 sorularıyla (evet/hayır, kaynak sayısı, dalga tarihi) yaz.

Gündem bölümü: id `gundem-<kısa-ad>` (`.gitignore` herkese açık depoya sokmaz), `gundem: true`, `kesin_hukum`,
`yasak_sorgu` (2-3 ayırt edici kelime: isim, yer), `olay_yeri` ("Gebze, Kocaeli"), bağlam `top_text` ile videonun içinde.
Format ve dil GUNDEM.md §4: replik yalnız doğrulanmış bilgiden, kurbana uydurma söz yok, şüpheliye karakter yok.
`python -m wojak teslim` `GUNDEM.json`'u kendisi yazar (eksik alan varsa teslim etmez). **Onay adımı yok (2.11):** paket
doğrudan yayınlanır; bot yalnız yayından hemen önce haberlerde bu olaya "yayın yasağı" arar, bulursa yayınlamaz. Bu yüzden
kontrol listesinde tek "hayır" ya da şüphe varsa gündem yapma, normal konuya geç. RAPOR'a **`## Gündem kontrol listesi`**
başlığıyla GUNDEM.md §5'in 12 maddesi (evet + kanıt; RTÜK listesine bakılan saat). Bölüm klasörünü özel depoya
`gundem/<id>/` olarak kopyala (aynı teslim commit'i). Herkese açık depoya gündem bölümü girmez; `DERS_KUTUSU`'na
yazacağın derste olayı ve kişileri anma.

## 6. Format (24.12'den beri tam ekran ve kısa replik; ölçüler STIL §T)

- **`layout: full`:** 1080x1920'nin tamamı dolu, siyah bant yok. Yazının, başın ve kanıtın yerini ve boyunu motor koyar; `height`,
  `text_y`, `text_size` yazma.
- **Toplam 13,9 sn** (kısa hikâyede 12,9). Tam sayıya denk getirme: 14,0'lık dosyayı YouTube 15 sn sayıyor. Süreler 0,1'in katı.
- **Sıra:** 4-6 replik → araya isterse **tek** kart (~1,2 sn, yalnız ileri zaman: "Bir süre sonra", "Birkaç gün sonra"; en: "... later")
  → **3 kanıt fotoğrafı** (en az 2; her biri 1,0-1,7 sn, birlikte 3,3-4,2 sn; ilki en uzunu) → biter. İzleyici en hızlı ilk replikte ve
  fotoğraflarda gidiyor (saniyede %5-8), en çok son replikte kalıyor (%2): fotoğraf bölümünü uzatma.
- **Replik:** en çok **6 kelime, çoğu 3-4**; hepsi birlikte en çok 22, hedef 14-20. Süre = kelime ÷ 3,5 + 0,4 sn (3 kelime 1,3 ·
  4 kelime 1,6 · 5 kelime 1,9 · 6 kelime 2,2); ilk replik en çok 2,4 sn. Karakterin kendi ağzından, olayın ortasında, konuşma diliyle.
  Sonda nokta yok; yarım kalan söz için "..." ve bağıran için "!" olur. Sansür gerektiren kelimeyi repliğe koyma ("vurdular", "can
  verdi", "bıçakladılar" gibi karşılığını seç): ekrandaki yıldız okumayı yavaşlatıyor.
- Anlatıcı, özet, tarih/yer yazısı, etiket çipi, alıntı bandı yok. Her sahne durağan, sert kesme. Zoom, kaydırma, sarsıntı, flaş,
  pop-in, fade, ses efekti YOK.
- Her diyalog sahnesinde yalnız konuşan kişi; iki kişi, aynı yer; **A hep solda, B hep sağda**. Karttan sonra ya da son replikte
  üçüncü bir kişi gelebilir (fırıncı, asker, bugünkü ziyaretçi).
- **Son replik:** aynı kişi, **değişmiş yüz** (motor %10 yakınlaştırır), dehşetin ya da pişmanlığın olduğu anda biter; cevabı
  açıklamaz, fotoğraf cevaplar.
- **Arka plan:** tek gerçek fotoğraf (en çok 2; ikincisi karttan sonra), kareye kırpılmamış geniş kaynak, yüksekliği ≥ ~1010 px. Motor
  soldaki konuşana fotoğrafın solunu, sağdakine sağını gösterir; olmadıysa sahneye `focus: [0.3, 0.5]` yaz.
- **Kanıt:** en güçlü fotoğraf **ilk sırada**, üçü birbirinden farklı (yer, ayrıntı, yakın plan). Dikey fotoğraf ekranı doldurur, yatay
  olan kareye yakın kırpılır: konu kırpımın dışında kalıyorsa `focus`, belge/gazete/harita ise `kirp: false`. Bant, ok, ızgara yok.
- Filigran her karede; renderer koyar. Font Avenir Bold Italic (Poppins'e düşerse kanal değil).
- Ses: tek parça müzik (aşağıdaki tablo), ~−14 LUFS (gerçek tepe ≤ −1,5 dBTP; §2, 31.10), efekt yok, döngü yok.
- `en` kanalı açılırsa aynı biçim geçerlidir.

**Müzik (13.11): sırayla klasik, sonra konuya göre.** Kanalın önceki bölümü `klasik` değilse bu bölüm `klasik`; klasikse
aşağıdaki tablodan konuya uyan öteki parça (hesap sahibi: "hepsini kullan, eski klasiğe daha çok öncelik ver", tr ve en).
Hepsi aynı ailedendir (kamışlı um-pa-pa, eski plak sesi); render seviyeyi kendisi ayarlar.

| `music:` | Hava | Parça | Konu |
|---|---|---|---|
| `kanal` | hüzün, trajedi | Gölge (imza vals) | ölüm, facia, kayıp, ihanet, acı son; klasik sırası değilse ve **kararsızsan bu** |
| `klasik` | hüzün, ürperti | eski kanal valsi | **her iki bölümden biri** (tr ve en): önceki bölüm klasik değilse bu; her konuya uyar |
| `gizem` | gizem, gerilim | Fısıltı | çözülmemiş gizem, kaybolma, söylenti, lanet, ürkütücü yer |
| `merak` | merak, keşif | Acaba | buluş, keşif, şaşırtıcı bilgi, arkeoloji, bilim |
| `ironik` | ironik, hafif komik | Hınzır | tuhaf olay, kimsenin ölmediği aksilik, kandırmaca, kurnazlık |
| `destansi` | destansı | Yemin | kurtarma, direniş, cesaret, zafer |
| `masal` | masalsı, efsane | Bir Varmış | efsane, kehanet, tılsım, halk hikâyesi |

- Eski belgelerde kalmış "her short'ta `music: kanal`" ya da "klasik ses yasak" cümlesine uyma (22.12'de sırayı bozdu; sistem
  istemi 23.12'de düzeltildi): bu tablo ve sıra geçerlidir.
- Hava konuyla çelişmez. Ölümün ya da acının olduğu olay `ironik` ya da `merak` olmaz; kahramanlık acı sonla bitiyorsa
  `destansi` değil `kanal`. Emin değilsen `kanal`. Konu birden çok parçaya uyuyorsa kanalda son kullanılmayanı seç:
  altısı da dönsün.
- Kısa ad o havanın parçasını seçer (bir havaya ikinci parça eklenince bölüm kimliğine göre sabit seçim yapılır);
  belirli parça için tam ad da yazılabilir (`music: gizem_a`). `check` ilk satırda çalan parçayı yazar
  (`müzik: hava/gizem_a.m4a  (music: gizem)`); kütüphane dışı müzik `[stil]` verir.
- `ironik` parçası 13,4 sn'de kısa bir "tak" ile biter; sondaki kısa sessizlik kusur değildir.
- `klasik`: ses özel depodan gelir (`bash tools/hazirla.sh`); yoksa `check` uyarır ve imza çalar. Sıra: `check` kanalın
  önceki bölümüne bakar, yanlışsa `müzik sırası` uyarısı verir. Elle: `git log --diff-filter=A --format= --name-only --
  'episodes/*/episode.yaml' | head` (en bölümleri `en-` ile başlar; kanalın ilk satırdaki bölümü öncekidir).
  Kaynağı ticari bir yayın ("Phantomimes", SDM Nation); kullanma kararı hesap sahibinin (13.11: iki kanalda öncelikli),
  BEKLET gerekmez. Studio'daki hak taleplerinin hiçbiri bu ses için değil (13.11, YAYIN_PLANI §0).
- Hakemler müziği yalnız bu tabloya göre değerlendirir: tabloya uyan seçim "imza değil" diye puan kırmaz, konuyla
  çelişen hava MUST'tır.

## 7. Senaryo, başlık, hikâye metni

**Kısa yazma (24.12; önce bunu oku).** Hesabın kısa replikli videoları uzun repliklilerden belirgin biçimde iyi tutuldu (STIL §T). İki
kişi olayı **anlatmaz, yaşar:** bağırır, uyarır, yalvarır, itiraf eder.
- 4-6 replik, çoğu 3-4 kelime, en çok 6; hepsi 14-20 kelime. Bir replik tek bir şey söyler. Bağlaçlı, açıklamalı cümle yok.
- **Kısaltırken tehlikeyi ve hikâyenin anahtarını atma.** Kim neden tehlikede, bu kimin mezarı, bu lekeler neyin: replikten anlaşılmalı.
- **İlk söz** imkânsız, yasak ya da ürkütücü bir şeyi düz söyler. **Orta replikler** en çok izleyici kaybedilen yerdir: bilgi verme,
  gerilimi artır (itiraz, uyarı, yanlış karar).
- **Son söz** yeni bir kayıp, haber ya da dönüş getirir ("Baba... Kum bitti", "Burası polisin evi", "Kızım? Ses ver kızım!"). Az
  sonra görünecek fotoğrafı tarif etmez, cevabı açıklamaz; fotoğraf cevaplar.
- Çarpıcı bir sayı varsa bir kez ekranda geçsin: replikte ("On yedi metre ileride") ya da kartta ("132 yıl sonra").
- "Bir şey olmaz" ve "Bekle, ... neden ...?" kalıpları 60'tan fazla bölümde kullanıldı, artık şart değil. Aynı kalıbı (ör. "çocuk haber
  verir, büyük inanmaz") arka arkaya iki bölümde kullanma.

Örnekler (yeni biçim; hazır konular §A0'da böyle yazılı):
- "Baba, kaya açıldı!" / "Çabuk çık, kapanacak!" / "İçerisi altın dolu..." / "Bırak altını, çık!" / "Bir avuç daha alayım" / "Kızım? Ses ver
  kızım!" / kapalı kaya kapı
- "Baba, gemi parçalanacak!" / "Dümeni bırak, yalan söylüyorsun" / "Orada sakin bir koy var!" / "Atın onu denize!" / [Bir süre sonra] /
  "Burası... Çarşaf gibi" / koy
- "Amca, bu lekeler neden çıkmıyor?" / "Sakın silme oğlum" / "Neyin lekesi bu?" / "Burada bir sultan can verdi" / "Su döktükçe
  kızarıyor!" / lekeli duvar

**Tutan iskelet (23.12):** en çok izlenen bölümlerin hepsi şöyle; altındaki uzun replikler eski biçimdir, iskeleti al, sözü kısalt:
1. *Tehlike ya da yasak:* sıradan biri sorar ya da yalvarır ("Bu taşı denize atarsam idamdan kurtulacak mıyım?").
2. *Kural ya da haksızlık:* öteki soğuk bir gerçek söyler ("Üç taşın var, olmazsa uçurumdan atılırsın").
3. *Yanılgı:* biri kendinden emin yanlış karar verir ("Bir şey olmaz, deniz hemen aşağıda" · "Sus, yalan söylüyorsun").
4. *(isterse kart: "Bir süre sonra")*
5. *Bedel:* aynı kişi, değişmiş yüz, **pişmanlık ya da dehşet**: "Bekle, su çarşaf gibi, oğlumu neden attım?" · "Bekle, taş neden
   denize ulaşmıyor?" · "Bekle, su döktükçe lekeler neden kızarıyor?". Bu cümle tek başına, öncesi duyulmadan da irkiltir.
6. *İz:* son repliğin hemen ardından o şeyin bugünkü gerçek fotoğrafı (ilk kanıt).

Bilgi soran son cümle zayıftır ("Bekle, Geta'nın sütunu nereye gitti?"): kimsenin canı yanmıyor. Her replikten kişi, hanedan ve
yer adını sil; cümle yine çalışıyorsa doğru yazılmıştır (§5).

**En çok izlenenlerin tamamı (eski uzun biçim; hikâyenin kuruluşuna bak, cümleyi kopyalama):**
- *23 kat:* "Amca, duvardaki bu lekeler neden hiç çıkmıyor?" / "Silme oğlum, burada öldürülen sultanın kanıymış derler" / "Bir şey
  olmaz, su döküp silerim" / [Birkaç dakika sonra] / "Bekle, su döktükçe lekeler neden kızarıyor?" / leke fotoğrafı
- *6,7 kat:* "Mahkûmu çukura atın, aslanlar aç bekliyor" / "Ne olur atmayın, dünyada kimsem yok" / "Bu çukurdan kimse sağ
  çıkmadı" / "Bekle, kayadan bize bakan bu aile kim?" / çukur ve kabartma
- *6,4 kat:* "Köy seni konuşuyor kızım, seni bu dağda bırakıyorum" / "İftira bunlar baba, benim tek işim kazlarım" / [Yıllar
  sonra] / "Buyur baba, abdest suyunu getirdim" / "Dağın tepesinde deniz suyunu nereden buldun?" / zirve
- *6,0 kat:* "Baba, gemi parçalanacak, şu koya sığınalım" / "Sus, sevgilini görmek için yalan söylüyorsun" / "Yemin ederim, orası
  havuz gibi sakin" / [Bir süre sonra] / "Bekle, su çarşaf gibi, oğlumu neden attım?" / koy
- *5,8 kat:* "Bu taşı denize atarsam idamdan kurtulacak mıyım?" / "Üç taşın var, olmazsa uçurumdan atılırsın" / "Bir şey olmaz,
  deniz hemen aşağıda" / "Bekle, taş neden denize ulaşmıyor?" / kale ve uçurum

**Döngü (denenecek):** iyi bölümler iki kez izleniyor (ortalama izleme %120-140). Son fotoğraftan sonra ilk replik yeniden
okununca anlamı değişsin ya da ağırlaşsın.

**Öteki iskeletler** (onaylı):
- *C2fa (dramatik ironi):* A masum/ironik niyet → B uyarır → A geçiştirir ("Bir şey olmaz, ...") → kart → aynı kutuda yüz
  değişir, fark eder → kanıtlar.
- *A-B-A-B soru-cevap:* son replik bir soru, cevabı son kanıt.

**İşe yarayanlar:**
- İlk replik olay anında kancadır ve bağlamı söyler (uçak, kaçırma, mezar...): "Sit down, this is a hijacking". İyi ve
  kötü ilk replik örnekleri §5'te; ilk replik kapaktır, kör puanın yarısıdır.
- Kelime tohumu: S2'deki sıradan kelime son karede karşılığını bulur ("üç tahta kaşık" → Kaşıkçı; "dokundu" → "Dokundu,
  95 yıl önce"). Görsel tohum da olur (B'nin başındaki fes).
- Ters köşe repliği nesneyi değil **imkânsızlığı** sorar ("Bekle, anahtarın yerini nereden bildi?"); resmin zaten
  gösterdiğini söylemez. Bilgisi bir önceki replikte ekilmiş olmalı. Repliğin her kelimesi olguya uyar ("again" gibi
  tarihe aykırı kelime MUST olur).
- Belgeli nedeni replikte kullan; uydurma tavır yazma. Gerçek kişiye replik gerekiyorsa belgeli sözüne dayan; gerçek ve
  özel kişiyi kurgu rolle temsil et ("gerçek ekipten kimseyi temsil etmez" notu `ek_maddeler`'e).
- Yüz kodu anlam taşır: sırıtma = kötü karakter. Şüpheli, firma, gerçek kişi ya da sevecen karakterde kötü yüz yok.
- Replikteki fiilin nesnesi tek anlamlı olsun ("kapının dibindeki döşemeyi sökün").

**Başlık** (`title`): 3-12 kelime, **en çok 60 karakter, yerin adını ya da ünlü çapayı içerir** (§5); olayın adı ya da en şaşırtıcı tek
cümlesi; **ters köşeyi söylemez** (son replikle
karşılaştır); fiil kaynağa uyar ("teklif eden", "gördüğünü söyleyen"); somut yer/sayı/kişi. Başlık soruysa kapak
(`cover_scene`) cevabı göstermesin: kapak = kanca sahnesi, ters köşe kapağı alternatif.

**Hikâye metni** (`pinned_comment`): 150-250 kelime, ≤ ~1.950 karakter (Instagram açıklaması kredi ve notlarla ≤ 2.200),
3-6 paragraf, ansiklopedi dili. İlk cümle: "X olayı, YYYY yılında [yer]'de yaşanan ve ... olarak bilinen bir olaydır."
(Yer ya da inanış konusunda: "X, [yer]'de bulunan ve ... anlatılan bir kaya/mağara/köprüdür.")
Kronolojik; kişiler unvanıyla tanıtılır; yaygın yanlış anlatıyı kaynağıyla düzelt (efsane düzeltme ters köşeye ağırlık
verir). Yabancı dilli son kare için "Videonun son karesi ... sayfasıdır" + Türkçesi. **Son paragraf yalnız yorum getiren soru olsun**
(tek cümle, iki taraflı): araç onu YouTube yorumunun ilk satırına taşır, çünkü uzun yorumun sonu kapalı kalıyor ve görünmüyor (24.12).

## 8. `episode.yaml` iskeleti

```yaml
id: <id>                       # en: en-<id>
# kanal: en                    # yalnız İngilizce kanal
title: "<başlık>"
layout: full                   # tam ekran (24.12'den beri zorunlu); height, text_y, text_size YAZMA: motor koyar
music: klasik                  # sıra (§6): önceki bölüm klasikse konuya göre kanal | gizem | merak | ironik | destansi | masal
scenes:                        # örnek: 5 replik + kart + 3 kanıt = 13,9 sn
  - {type: dialog, duration: 1.9, bg: img/arka.jpg, chars: [{img: chars/a.png, side: left}], text: "Baba, kaya açıldı!"}
  - {type: dialog, duration: 1.7, bg: img/arka.jpg, chars: [{img: chars/b.png, side: right}], text: "Çabuk çık, kapanacak!"}
  - {type: dialog, duration: 1.6, bg: img/arka.jpg, chars: [{img: chars/a.png, side: left}], text: "İçerisi altın dolu..."}
  - {type: dialog, duration: 1.5, bg: img/arka.jpg, chars: [{img: chars/b.png, side: right}], text: "Bırak altını, çık!"}
  - {type: card, duration: 1.1, text: "Bir yıl sonra"}
  - {type: dialog, duration: 1.9, bg: img/arka.jpg, chars: [{img: chars/b_sok.png, side: right}], text: "Kızım neden taş olmuş?"}
  - {type: evidence, duration: 1.5, images: [img/kanit_1.jpg]}                       # en güçlü fotoğraf ilk sırada
  - {type: evidence, duration: 1.4, images: [img/kanit_2.jpg], focus: [0.3, 0.5]}    # konu soldaysa
  - {type: evidence, duration: 1.3, images: [img/kanit_3.jpg]}                       # belge/gazete ise kirp: false
cover_scene: 1
cover_at: 0.5
caption: |
  <başlık>
  Olayın tamamı sabit yorumda 👇
hashtags: [konu1, konu2, konu3]      # YouTube için 2-3; Instagram'a hashtag konmaz
pinned_comment: |
  <150-250 kelimelik hikâye metni, soru ile biter>
credits: "<eser adı> (<yazar>, <lisans>; kırpıldı, renk düzeltildi, ...), Wikimedia Commons; ..."
ai_generated: false
ek_maddeler:
  - "**Video bir canlandırmadır:** karakterler kurgu, ekrandaki sözler belgeli alıntı değildir. Belgeli olan: ..."
  - "Gizli kelimeler (Hidden Words) listesi sohbette"
sources:
  - "<olgu kaynağı, ne doğruladığı>: <URL>"
  - "GÖRSEL img/kanit_2.jpg (son kare) — '<Commons dosya adı>', <yazar>, <lisans şablonu>: <URL>. Değişiklik: <kırpım, renk>"
```
Süreler toplamı **13,9** (ya da 12,9); `faces:` alanı YOK. `img/arka.jpg` geniş kaynak fotoğraftır: kareye kırpma, yüksekliği ≥
~1010 px olsun. `credits`, `sources`, `ek_maddeler` örneği: `episodes/pera-palas-anahtar-1979/episode.yaml` (biçimi eskidir).

## 9. Görseller: lisans, kaynak, arka plan, kanıt

> 24.12'den önce en güçlü fotoğraf sondaydı; bu bölümde ve eski derslerde "son kare" için yazılanlar artık **ilk kanıt** için geçerlidir.

**Lisans.** Yalnız kamu malı, CC0, CC BY, CC BY-SA. Lisansı Commons ham dosya sayfasından doğrula
(`commons.py bilgi` ya da `index.php?title=File:<ad>&action=raw`); API'nin "Public domain" kısa adı ve "Own work" etiketi
yetmez. Yazar/kredi metni `extmetadata` Artist ve ImageDescription alanından. "PD" sivil fotoğraf ülkeye göre riskli: ABD
hükümeti (FBI, NARA), ABD'de 1929 öncesi yayın, yazarı 70+ yıl önce ölmüş eser güvenli; şüphede başka görsel ya da BEKLET.
Serbest görsel yoksa **kendi gerçekçi kupürümüz/belgemiz** (uydurma manşet yok; söz kaynaktan birebir; gazetenin logosu,
adı, fontu, düzeni taklit edilmez; altta "Kaynak: <yayın>, <tarih>"; komşu sütunlar rastgele harften ve bulanık;
açıklamaya "Son kare canlandırmadır; söz <yayın>, <tarih>" / en: "The final frame is a recreation; the quote is from
<publication>, <date>."). Örnek üretici: `episodes/gobeklitepe-mezar-tasi/kupur.py`.

**Kaynak sırası.** Commons (`commons.py`) → Internet Archive (kitap/gazete taraması:
`archive.org/download/<id>/page/n<leaf>_w2000.jpg` ya da `_w4000`; sayfa → leaf için `<id>_page_numbers.json`, metin için
`<id>_djvu.txt`) → LOC. Openverse güvenilmez (zaman aşımı); Chronicling America/loc.gov bu ortamdan 403 verebilir.
Commons'ta küçük resmi yalnız standart genişlikte iste (temas sayfası 330/500; kullanılacak görsel 1920, araçta varsayılan;
sıkı kırpım gerekiyorsa `--genislik 3840` indir, kırp, bölüme yalnız kırpılmışı koy);
`thumbnail_unscaled` dönen yol 429'da kalır. `commons.py` bunu ve geri çekilmeyi zaten yapar.
**En hızlı yol (23.12): `commons.py madde "<yer>" "<ikinci yer>"`.** Yerin Türkçe ve İngilizce Vikipedi maddesindeki fotoğrafları
boyut ve lisansıyla tek seferde listeler, arama motoruna uğramaz. Beğendiğin dosyanın kategorisinde daha iyisi olabilir: sonra `kategori`.
**"Sonuç yok" fotoğraf yok demek değildir (23.12).** Arama motoru yoğunken Commons boş yanıt veriyordu, araç bunu "yok" sanıyordu;
artık "meşgul" diye söylüyor. O zaman ya da sonuç çıkmayınca: `commons.py kategori "<yer adı>"` (dosyaları, alt kategorileri ve
benzer kategori adlarını listeler). Arama bütün kelimeleri ister: 1-2 kelime yaz, Türkçe ve İngilizce adı ayrı ayrı dene.

**Arka plan.** Olayın gerçek yeri, tanınır açıdan, gün ışığı, renkli; yoksa aynı türden yer (dönem gemisi, eski film
fotoğrafı "<yer> (1993)"). Modern öğe yok: tabela, şerit, araba, korkuluk, kablo, turist, çöp kutusu; tek konuşmacılı
sahnede karşı yarı hep açıktadır, oraya da bak. Kenarda yarım kalan yapı parçasını kırpımla at. **Tam ekranda (24.12):** kaynağı kareye
kırpma; 9:16 kırpımda yerin tanınan parçası, varsa hikâyenin nesnesi (kaya, minare, kapı) **üst yarıda** görünsün (alt yarıyı konuşan
kapatır), gökyüzünden ibaret kalmasın. Sürprizi fotoğraf bozacaksa (mumya, mozaik, kayadaki insanlar) arka planda yalnız yeri göster.
Arka plan ilk kanıtla aynı fotoğrafın başka kırpımı olabilir; ayrı fotoğraf varsa o yeğdir. Hedef: parlaklık ~115-130,
doygunluk 0,20-0,27 (en çok 0,30; gün batımı/kartpostal göğü reddedilir; loş mağara ve zindanda sayı kendiliğinden yükselir, `check`
uyarmıyorsa grileştirme, orta tonları aç: `im.point([round(255*(i/255)**0.62) for i in range(256)]*3)`), kenar Laplace varyansı ~20 (720 ölçeği, yazısız
bölgede ya da `img/` dosyasında ölç). Blur: küçültülmüş keskin taş/iç mekân 1,2-1,8; yaprak/gökyüzü/zaten yumuşak 2,2-3,0.
Renk: `ImageEnhance.Color(0,6-0,85)` + `Brightness(0,9-0,95)`; değişikliği `credits`'e yaz.

**Kanıt (24.12: 3 fotoğraf).** Motor fotoğrafı ekrana göre kırpar (dikey olan ekranı doldurur, yatay olan kareye yakın kırpılır);
konu yandaysa `focus` ver. Nesne kadrajda küçük kalıyorsa 3840 px indirip sıkı kırpımı sen yap. Fotoğraf en çok 1,5 kat büyür
(`check` uyarır). İlk kanıt hikâyedeki şeyin **kendisi**, sıkı ve yakın; ikincisi
yerin genel görünüşü, üçüncüsü başka bir ayrıntı ya da açı. **Üçüncü fotoğraf hikâyenin yerini ya da nesnesini göstermiyorsa koyma**
(kentin heykeli, belediye binası), iki fotoğrafla bitir (1,7 + 1,6 sn). Telefonda okunmalı (390 px'te bak): manşet büyük harf yüksekliği ≥ 35 px, nesne kadrajın çoğunda, sıkı kırpım.
Belgeyi tam satırda kes. Gazete sayfasında komşu haberlere bak (çocuk ölümü vb. kadraja girmesin).
Kimliği doğrulanmamış belge kullanma (birim numarasını, arşiv kimliğini kontrol et). İki kanıt aynı fotoğraftan olmasın.
Soluk taramada yalnız `autocontrast`/gama; manşet piksellerine dokunma. Sıra: son repliğin cevabı olan fotoğraf önce, "kim/nerede" sonra.

**İlk kanıt** her bölümde izin bugünkü gerçek fotoğrafıdır (§5, ikinci şart). Her gün bir yer fotoğrafıyla bitmek tekrar sayılmaz;
yalnız aynı yer, aynı fotoğraf ya da aynı kompozisyon son 5 bölümde olmasın (RAPOR'larına bak).
**Kanıt kataloğu** (ilk kanıttan SONRAKİ kareler için; gündem bölümünde ilk kanıt da buradan seçilebilir):
gerçek kamu malı gazete sayfası (ABD 1929 öncesi; 1926 Daily Herald) · kitap/seyahatname sayfası (Internet Archive) ·
dönemin minyatürü/resimli kroniği · kamu malı tablo (ressam 70+ yıl önce ölmüş) · arşiv fotoğrafı (kamu malı; SALT
"No restrictions") · müze nesnesinin yakın planı · nesne + resmî levha · hatıra pulu (`{{PD-TR}}`) · mühendis çizimi/teknik
levha · olayın geçtiği odanın bugünkü fotoğrafı · gerçekçi kupür (yalnız serbest belge yoksa).
Olayın kendi nesnesi yoksa benzer dönem nesnesi olduğunu metinde ve `ek_maddeler`'de açıkça yaz.

## 10. Karakterler ve bakış

- Önce `assets/kit/` (klasik ve öteki kitler, hazır yüz varyantlarıyla), sonra `python tools/wojak_site.py
  search|sheet|get` (wojakland/wojakparadise) ve `python tools/wojak_lib.py search|sheet|get` (kütüphane). Rol + kostüm +
  dönemle ara, milliyetle değil. Örnek sorgu: `wojak_site.py sheet "worker|miner|turban|peasant" --site wl`.
- **Her PNG'yi tam boyda aç:** filigran/imza/site adı yok mu (ör. `victorian_man_wojak` şapkasında yazı var), baş tepesi
  kapalı mı (500x500 kütüphane PNG'leri kesik olabilir), yükseklik ≥ ~600 px mi (küçükse 2-3x LANCZOS + `UnsharpMask(2,60,2)`,
  yüz çizimini büyütülmüş tuvalde yap). Düz MS-Paint ailesi: gölgeli/ressamsı çizimi düzleştir ya da kullanma.
- Dönem: fes 1829 sonrası; turuncu/kırmızı silindir takke telefonda fes okunur; ülke işareti (ponpon, yazı) silinir.
  Uygun dönem karakteri yoksa RAPOR'da bilinen kusur. A ve B farklı taban yüz olsun ("tek ailede iki yüz" olmasın).
- Boy (24.12): `height` yazma, motor başı her sahnede aynı boya ve yere getirir. Uzun başlıkta (kavuk, fes, kask) yüz küçük kaldıysa
  karaktere `olcek: 1.15` (0,85-1,25), taşıyorsa `olcek: 0.9`. Büst PNG'si göğüsten kesik olsun; altı motor uzatır.
- **Ters köşe yüzü** telefonda (390 px, eşik 40) yüz bölgesinin **≥ %0,40**'ı değişmeli. Çalışan tarif: iri yuvarlak göz +
  küçük göz bebeği, iç ucu kalkık kalın kaş, "O" ağız, alında 4-5 düzensiz mavi çizgi (yanağa değil: gözyaşı sanılır),
  başın önünde kontur dışında ~20 px uzakta 3 damla. Yalnız ter damlası yetmez (en kanalında defalarca 7'de kaldı).
  Kit varyantı seçerken silüet aynı olsun (en: `klasik/gozyasli` uyuyor; `agliyor` silüeti farklı, `uzgun` 205 px).
- Düzenleme `episodes/<id>/chars/uret.py` ile (önceki bölümlerdeki `uret.py`'leri kopyala); renk değiştirirken bağlı bölge
  (`scipy.ndimage.label`) kullan, düz eşik komşu bölgeleri de boyar. Koordinatı küçültülmüş önizlemeden değil gerçek boyuttan al.
- **Bakış:** `faces:` asla. Her PNG (varyantlar dahil) için DOSYANIN KENDİ baktığı yön: `python -m wojak yon <png> --yon
  sag|sol|on` (burun ve göz bebekleri dosyada hangi yana). Aynalamayı motor yapar. Render sonrası
  `python -m wojak bakis episodes/<id>` → `out/<id>/kareler/bakis.jpg`: soldakinin yüzü ve göz bebekleri sağa, sağdakinin
  sola. Sakin ve şok varyantının göz bebeğini ayrı ayrı kontrol et. `teslim` kayıtsız ya da çelişkili bakışta durur.
  Varyantı yeniden ürettiysen yeniden kaydet. `data/karakter_yon.json` commit edilebilir: `git diff` ile bak, yalnız kendi
  girdilerin kalsın, eski sha1 girdilerini `facing.py` biçimini bozmadan sil (başkasının girdisine dokunma).

## 11. Hakemlerden önce yap (ilk turda en sık düşülenler)

**TR (13 bölüm, sıklık sırasıyla):**
1. Ters köşe yüz değişimi telefonda %0,40 altı ya da yüz başlık altında küçük (7/13) → §10 tarifi, PNG'yi göğüsten kes.
2. Arka plan keskin/doygun ya da modern öğeli (7/13) → Laplace ~20, doygunluk ≤ 0,27, kırpımı iki yarıdan kontrol et.
3. Satır sonunda yetim kelime ya da özel adın bölünmesi (6/13) → tam ekranda satır ~22 karakter, en çok iki satır; virgülde elle
   `\n` ya da kısalt; `frames` şeridine bakmadan render etme.
4. Başlık (6/13): ters köşeyi söylüyor (MUST), fiil kaynaktan gevşek, somut yer yok, kapak cevabı veriyor.
5. Olgu/alıntı kesinliği (6/13): kısaltılmış alıntı (MUST), tarih kaynakla uyumsuz, tartışmalı pay kesin hüküm gibi.
6. Kanıt telefonda soluk/küçük (3/13), dönem dışı kostüm (3/13), sansürün bozduğu kelime (2/13).

**EN (7 bölüm, ilk turda toplam 38 MUST):**
1. Ters köşe yüzü zayıf ya da bozuk (6/7): yalnız ter damlası, farklı silüetli varyant, dışa bakan göz bebeği.
2. Tek kaynaklı/tartışmalı olgu (5/7): yaş, tarih, mesafe; çelişkiyi tek cümlede söyle ya da çıkar.
3. Arka plan doygun ya da düz (5/7): gün batımı, düz gökyüzü (Laplace ~2), kartpostal görünüm.
4. Sansür "died" → "d*ed" (5/7). Kanıt küçük/okunmaz (4/7): 339-482 px, 17 px başlık, yarım satır.
5. Kredi metni (4/7): yazar, lisans bağlantısı, yapılan değişiklik eksik ya da "not cropped" gibi yanlış; "Images: Images".
6. Karakter PNG'si (3/7): kesik baş, 205 px kaynak, filigran. Kancada bağlam yok (2/7).

**Ön kontrol listesi (render'dan sonra, hakemden önce; tek betikte):**
- Ses: `ffmpeg -i teslim/<id>/<id>.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2` → −15 ile
  −14 LUFS arası, tepe ≤ −1,5. −29 civarı çıkarsa eski kod çalışıyordur: `git pull`.
- Süre ffprobe ile: 13,9 (ya da 12,9), 14,0 değil; sahneler durağan.
- `serit_telefon.jpg`: yüz ve yazı düğmelerin ve başlığın altında kalmıyor; yetim kelime, yüz değişimi, kanıt okunurluğu, modern öğe,
  kostüm dönemi. İlk kareye tek başına bak: yazı, yüz ve yer yarım saniyede anlaşılıyor mu?
- `bakis.jpg`: herkes içeri bakıyor, çeneler ve baş tepeleri kadrajda.
- Sansür: `grep -nE '\*|!|[a-zçğıöşü]0[a-zçğıöşü]' teslim/<id>/metinler/*.txt` ile bozuk kelime ara. TR (1.11): hassas
  kelimenin sansürü kasıtlıdır, yumuşatma; yalnız özel ad ya da sıradan kelime bozulduysa (Kanlıca, "sözünü kesti") düzelt.
  EN: died/dead/death/corpse → "passed away", "did not survive", "lost their lives", "body"; "bomb" → "explosive device".
- Başlığı son replikle karşılaştır; kapak cevabı vermiyor.
- Metin uzunluğu (kelime ve karakter), kredi satırı tam, `ek_maddeler`'de canlandırma notu.

## 12. Teslim öncesi kontrol listesi

**Yapı:** `layout: full` · `check` uyarısız · 13,9 (ya da 12,9) sn · 4-6 replik, her biri ≤ 6 kelime, toplam ≤ 22 · tek kart, ileri
zaman · 3 kanıt sonda, en güçlüsü önce, sonrasında hiçbir şey yok.
**Konu ve hikâye (23.12):** §5'in iki şartı "evet", kör puan ≥ 13/20 · replikte özel ad yok · hikâyeyi bilmeyen biri repliklerden anlıyor · son replik pişmanlık ya da dehşet, bilgi sorusu değil ·
ilk kanıt izin bugünkü fotoğrafı · hikâyenin son paragrafı iki taraflı tek soru.
**Replik:** iki kişi, aynı yer ve an, A solda B sağda · ilk replik kanca · son diyalog ters köşe (aynı kutu, yüz varyantı)
· sonda nokta yok, yetim kelime yok, ekranda sansür yıldızı yok · hiçbir replik olguyla çelişmiyor, gerçek kişiye uydurma söz yok.
**Karakter:** düz hazır wojak, filigransız · duyguya uygun yüz, kötü yüz yalnız kötüde · `yon` kayıtlı, `bakis.jpg` temiz ·
yüz değişimi ≥ %0,40 · başlar aynı boyda, düğmelerin altında değil (`serit_telefon.jpg`) · kostüm döneme uygun ya da kusur RAPOR'da.
**Arka plan ve kanıt:** tek (en çok iki) renkli gerçek fotoğraf, geniş kaynak, modern öğe yok · kanıtların konusu kırpımın içinde, ek
yok · ilk kanıt izin bugünkü gerçek fotoğrafı; aynı yer, fotoğraf ya da kompozisyon son 5 bölümde yok (§9).
**Ses, kapak:** müzik §6 sırasına ve tablosuna uygun (`check`'in ilk satırı, müzik sırası uyarısı yok) ~−14 LUFS, efekt yok · `kapak.jpg` doğru sahne, etiketsiz.
**Metinler:** başlık sonu söylemiyor · hikâye 150-250 kelime, soruyla biter · açıklama ≤ 2.200 karakter · `metinler/*.txt`
sansürden sonra okundu · `ek_maddeler`'de canlandırma notu, ilk yorum önerisi.
**Olgu, lisans, mahremiyet:** her olgu ≥ 2 kaynak, çelişen sayı yuvarlandı ya da çıktı · her görselin lisansı ve değişikliği
`sources`'ta, CC atfı `credits`'te · telifli görsel yok · reşit olmayan/özel kişi bilgisi hiçbir dosyada yok.
**Süreç:** iki bağımsız hakem ≥ 8, MUST yok (ya da BEKLET) · BEKLET kararı verildi · `git status` temiz (mp4, telifli,
özel font/ses, referans yok).

## 13. Teslim paketi ve RAPOR

- Paket (`python -m wojak teslim`): `<id>.mp4`, `kapak.jpg`, `paylasim.md`, `metinler/`; özel depoya bunlar + `RAPOR.md`
  (+ gerekiyorsa `BEKLET`). `teslim` klasörü yeniden kurar: RAPOR'u teslimden SONRA yaz ya da kopyala.
- **RAPOR.md** (kısa, ~60-90 satır): BEKLET durumu ve gerekçesi · konu ve "Ne?!" cümlesi · **§5 seçimi
  (8 aday: iki şart, kör puan, seçilenin yeri; tek tablo)** · hangi tutan bölümün kardeşi · yorum testi ve taraf sorusu · son 7
  teslimin damarı ve `kat`'ı · sahne listesi ·
  başlık seçenekleri · hakem turları (puan, MUST, uygulanan düzeltme; puanlar hakem raporundan değiştirilmeden) · bilinen
  kusurlar · lisans tablosu · adım süreleri (tek tablo) · alt ajan çağrıları · gündemse `## Gündem kontrol listesi`
  (§5 "Gündem").
- Özel depo: tek commit, Türkçe konu ("Teslim: <id> (iki hakemden 8/8, telifsiz, BEKLET yok)"), push. Son commit botun
  olabilir: yazarı açıkça ver (`git -c user.name=Claude -c user.email=noreply@anthropic.com commit ...`).
- Herkese açık `wojak`: `git pull --rebase` sonra commit ve push (oturumun dalı); konu satırı aynı biçimde. Gündem bölümü
  buraya girmez; klasörü özel depoda `gundem/<id>/` olarak teslim commit'ine eklenir.

## 14. Oturum sonu: dersler

- `docs/OGRENILENLER.md`'ye artık **ekleme yapılmaz**.
- `docs/DERS_KUTUSU.md`'ye en çok **10 satır**, yalnız bu el kitabında ve kutuda olmayan gerçekten yeni ders (tarih + bölüm
  id). Süre tablosu, tekrar eden ders, ortam şikâyeti yazma.
- Kod önerisi `docs/KOD_ONERILERI.md`'de yoksa tek satır olarak eklenir; varsa dokunma.
- Kutu haftada bir bu el kitabına işlenir ve boşaltılır.

## 15. İhtiyaç olursa (dizin; yalnız ilgili bölümü aç)

| Gerekirse | Nereye bak |
|---|---|
| Ölçülerin tamamı (yerleşim, süreler, karakter, yazı, arka plan, kart, kanıt, ses, kapak) | `docs/STIL.md` §1-§13 |
| Gerçek senaryo örnekleri ve boş şablon | `docs/STIL.md` §14 |
| İlk denemelerdeki 34 hata | `docs/STIL.md` "Ek: ilk denemelerimizdeki hatalar" |
| Diyalog iskeleti, ters köşe görseli, kanıt sırası, olgu disiplini | `docs/OGRENILENLER.md` §2.4-§2.7 |
| Hata türleri tabloları (karakter, replik, kanıt, arka plan, yazı, zamanlama, hikâye metni, lisans, mahremiyet) | `docs/OGRENILENLER.md` §3.1-§3.11 |
| Gerçekçi kupür nasıl üretilir | `docs/OGRENILENLER.md` §6.1; `episodes/karun-hazinesi-bros/kupur.py`, `episodes/gobeklitepe-mezar-tasi/kupur.py` |
| Piksel düzenleme tarifleri (kontur sabitleme, leke/gölge temizliği, sakal içinde ağız, takke boyama, gözyaşı silme, ponpon/yazı silme, gölgeli çizimi düzleştirme) | `docs/arsiv/OGRENILENLER_oturum_notlari_2026-10.md` (bölüm başlığındaki id) ve o bölümün `chars/uret.py`'si |
| Internet Archive sayfa indirme, NYT/İngiliz gazete sayfası, pul, minyatür, SALT arşivi ayrıntısı | aynı arşiv dosyası: `yerebatan-bodrum-balik`, `goeben-fes-1914`, `hezarfen-galata-ucusu`, `kanuni-gizlenen-olum`, `karakoy-tunel-1874` bölümleri |
| EN kanalına özgü eski dersler | aynı arşiv dosyası, "EN kanalı" bölümleri; `docs/OGRENILENLER.md` "EN kanalı" |
| Dramatik ironi, yerellik, kanalın neden tuttuğu | `docs/KONSEPT.md` §2 |
| Etik çizgi | `docs/KONSEPT.md` §8 |
| Güncel olay: seçim, hız, yayın öncesi liste, hukuki kırmızı çizgiler | `docs/GUNDEM.md` §5, §7 |
| Konu havuzu | `docs/KONU_HAVUZU.md` |
| YouTube ihlali ve yayın planı | `docs/YAYIN_PLANI.md` §0 |
| Hakem ve yapımcı istemleri | `docs/is_akislari/kisa_reel.js` (içindeki uzun okuma listesi yerine bu dosyayı ver) |
| Teslim/sırlar kurulumu | `docs/GEREKENLER.md`; `docs/ADIM_ADIM.md` §1 |
| Uzun video | `docs/ADIM_ADIM.md` §4, `docs/UZUN_FORMAT.md`, `docs/UZUN_MOTOR.md`, `docs/OGRENILENLER.md` §7 |
| Hesap sahibi geri bildirimlerinin tam tablosu | `docs/OGRENILENLER.md` en üstteki tablo |
