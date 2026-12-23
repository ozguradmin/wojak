# Konu Havuzu

Kanalda **daha önce yapılmamış** konular; yapılanlar ✅ ve sonucuyla (kat = ilk 48 saat ÷ komşu bölümlerin medyanı).
**Konu seçerken yalnız §A0'ı oku** (`sed -n '/^## A0/,/^## A\. /p' docs/KONU_HAVUZU.md`); ötesi, §A0 azaldığında bakılacak ham fikirdir.

> **Instagram verisi (2026-10, [`INSTAGRAM_ANALIZ.md`](INSTAGRAM_ANALIZ.md)):** 10M+ izlenen 19 reel'in 17'si Türkiye'de
> geçiyor; Türkiye efsane/gizem kategorisinde 12 reel'in 10'u 10M+ ve bu kategori Mart 2024'ten beri hiç denenmedi.
> Akışın en az %60'ı **A bölümünden** olsun; her konu "8 kelimelik dönüş testi"nden geçsin; yabancı (D/E) en fazla 4'te 1
> ve ancak küresel bir haber dalgası ya da Kırkağaç seviyesinde bir dönüş varsa.

Her konuda üretimden önce **en az 2 kaynakla doğrula** (`docs/URETIM_REHBERI.md` > 2).
"Kanca" sütunu başlık/ilk replik fikridir, bilgi değildir.

> **23.12 güncellemesi (bölümlerin gerçek izlenmesiyle):** konu artık el kitabı §5'e göre seçilir: iki şart (replikte özel ad
> yok; yer ya da nesne bugün Türkiye'de görülebiliyor) ve kör okuyucu puanı. Aşağıdaki ⭐ işaretleri eskidir, puan değildir.
> §A ve ötesindeki satırlar **doğrulanmamış fikirdir:** araştırmacı ≥ 2 kaynakla doğrular, efsane "anlatılana göre" diye
> anlatılır, tekrar grep'i yine yapılır.

## A0. Hazır konular: kaynağı bulundu, replikleri yazıldı, kör puanı verildi (23.12.2026)

Sıra kör puana göre (20 üzerinden, iki bağımsız okuyucunun ortalaması; el kitabı §5). Kıyas: aynı okuyucular 6 kat tutan
Ölüdeniz'e 13,0-13,5, 23 kat tutan Mardin'e 12,0-13,5, tutmayan Sokullu ile Gevher'e 9-10,5 verdi. Puan izlenme sözü değildir.

**Kullanım:** her gün en üstteki ✅'siz konulardan başla (seçim kuralı §5). Replikler taslaktır, dili düzeltebilirsin; **özel ad
ekleme, ilk cümleyi yumuşatma.** Araştırmacı kaynakları yeniden açıp yalnız eksik olguyu tamamlar; "Dikkat" satırı bağlayıcıdır.
Fotoğrafı `python tools/commons.py bilgi "<dosya adı>"` ile doğrula, indirip gözle bak. Kullandığın konunun başlığına ✅ ve bölüm
adını yaz, aynı teslim commit'ine koy. Efsane "anlatılana göre" diye anlatılır.

### 1. Van, Meher Kapı · kör puan 15,3
- **Başlık:** Van'da yılda bir gece açıldığı anlatılan kaya kapı
- **Replikler:** "Baba, kaya açıldı, içerisi altın dolu!" · "Yılda bir gece açılır, çabuk çık oradan" · "Bir heybe daha doldurayım, hemen geliyorum" · [kart: Bir yıl sonra] · "Bekle, kapı açıldı, kızım neden taş olmuş?"
- **Hikâye:** Anlatılana göre çoban kız yılda bir gece açılan kapıdan girip altın toplar, kapı kapanır. Bir yıl sonra heybesiyle taş kesilmiş bulunur.
- **Son kare:** `Door of Mher 001.jpg` (CC BY-SA 4.0)
- **Dikkat:** Kahraman kız, çoban değneği için dönen erkek değil. Niş aslında 2.800 yıllık yazıtlı bir Urartu tapınağı: bunu açıklamada söyle. Ermeni geleneğinde başka bir anlatısı var, tartışmaya girme.
- **Taraf sorusu:** Sen olsan ikinci heybe için içeride kalır mıydın? · **Kardeşi:** Sarıkız (6,4 kat)
- **Kaynak:** https://kureansiklopedi.com/tr/detay/meher-kapisi-c8ac0 · https://www.dha.com.tr/yerel-haberler/van/tusba/meher-kapi-projesine-tkb-destegi-urartu-miras-2874678

### 2. İstanbul, Topkapı Sarayı Cellat Çeşmesi · kör puan 15,0
- **Başlık:** Topkapı Sarayı'nda cellatların el yıkadığı anlatılan çeşme
- **Replikler:** "O çeşmeye elini sürme, cellat orada elini yıkarmış" · "Bir şey olmaz amca, su bu, akar gider" · "Yanındaki taşa da kestiği başları dizermiş" · "Bekle, ben az önce o sudan mı içtim?"
- **Hikâye:** Anlatılana göre cellatlar infazdan sonra ellerini bu çeşmede yıkar, yanındaki ibret taşına kesik başlar konurdu.
- **Son kare:** `Fountain Executioner Topkapi March 2008.JPG` (CC BY-SA 4.0, Gryffindor); dikey yedek: `Abdülhamid Han Çeşmesi (the Executioner's Fountain), Topkapi Palace, Istanbul Trunkey.jpg` (CC BY-SA 4.0)
- **Dikkat:** El yıkama rivayettir. İbret taşının bugün yerinde olduğunu söyleme (bir kaynak kaldırıldığını, çeşmenin de 1889'da taşındığını yazıyor). Kesik baş gösterilmez.
- **Taraf sorusu:** Sen bu çeşmeden su içer miydin? · **Kardeşi:** Mardin'in kan izi (23 kat)
- **Kaynak:** https://istanbulansiklopedisi.org/handle/rek/7811 · https://www.nefes.com.tr/cellat-cesmesinin-nerede-oldugunu-biliyor-musunuz-cellat-elini-orada-yikarmis-kestigi-kelleyi-bu-tasin-ustune-koyarmis-167003

### 3. Sivas, Kangal Balıklı Çermik · kör puan 14,5
- **Başlık:** Sivas'ta balıkların yarayı temizlediği anlatılan kaplıca
- **Replikler:** "Sakın ayağını sokma, o balıklar et yiyor!" · "Ayağım zaten yara içinde, biraz serinlesin" · "Bak, hepsi yarana üşüştü, çek ayağını!" · [kart: Birkaç gün sonra] · "Bekle, ayağımdaki yara nereye gitti?"
- **Hikâye:** Anlatılana göre ayağı yaralı bir çoban sıcak suya girer, küçük balıklar yarasını temizler, yara iyileşir.
- **Son kare:** `Balikli Kaplica, Kangal - panoramio.jpg` (CC BY 3.0, Alen Ištoković); dikey yedek: `Balikli Kaplica Thermal spring - panoramio.jpg`
- **Dikkat:** Sağlık vaadi yok: "iyileştirir" deme, "anlatılana göre" de. Balıklar yalnız deri döküntüsünü kemirir. Kesin yıl verme.
- **Taraf sorusu:** Sen ayağını o havuza sokar mıydın?
- **Kaynak:** https://www.hurriyet.com.tr/mahmure/doktor-baliklar-sifa-dagitiyor-34657308 · https://termalrehber.com/kaplicalar/balikli-cermik/ · https://www.kangal.bel.tr/icerik/kangal-balikli-kaplica

### 4. Sinop, Tarihi Cezaevi · kör puan 14,0
- **Başlık:** Sinop Cezaevi'nden kaçan idam mahkûmunun hatası
- **Replikler:** "Bir yıldır her gece parmaklığı kesiyorum, sakın ses etme" · "Kessen ne olacak, duvarın altı deniz" · "Bir şey olmaz, çarşaftan ip yaptım" · [kart: Birkaç gün sonra] · "Bekle, ekmek istediğim ev polisin evi mi?"
- **Hikâye:** 1969'da bir idam mahkûmu bir yıl boyunca parmaklığı keser, çarşaftan iple duvarı aşıp denize atlar. Birkaç gün sonra ekmek isterken yakalanır.
- **Son kare:** `Sinop 14426.jpg` (CC BY-SA 2.0, Panegyrics of Granovetter: parmaklıklı pencereler); yedek: `Sinop Prison cell doors 9398.jpg` (CC BY-SA 4.0, Dosseman)
- **Dikkat:** Adını ve suçunu anma (yakınları yaşıyor olabilir). Polisin evi ayrıntısı tek kaynakta: "anlatılana göre" de. "Kimse kaçamadı" deme, üç firar anlatılıyor.
- **Taraf sorusu:** Sen olsan kapıyı çalıp ekmek ister miydin? · **Kardeşi:** Alanya'nın üç taşı (5,8 kat)
- **Kaynak:** https://www.gzt.com/tarih/turkiyenin-alcatrazi-sinop-cezaevi-2739649 · https://aslibora.blogspot.com/2014/10/basn-one-egilmesin-sinop-cezaevi.html

### 5. Marmaris, Orhaniye Kızkumu · kör puan 14,0
- **Başlık:** Marmaris'te denizin ortasında aniden biten kum yolu
- **Replikler:** "Korsanlar geldi baba, kaçacak tek yer deniz" · "Eteğine kum doldur, döke döke denizde yürü" · "Bir şey olmaz, bu kum karşıya kadar yeter" · [kart: Bir süre sonra] · "Bekle, eteğimde kum bitti, kıyı neden hâlâ uzakta?"
- **Hikâye:** Anlatılana göre korsanlardan kaçan ve yüzme bilmeyen kız, eteğindeki kumu denize döküp üstünde yürür. Kum karşıya varmadan biter.
- **Son kare:** `Kiz kumu 1380682 Nevit.jpg` (CC BY-SA 3.0: denizin ortasında yürüyen insanlar); yedek: `Kızkumu 02.jpg` (CC BY-SA 4.0)
- **Dikkat:** Boğulma gösterilmez. Kum yolu doğal bir oluşum, açıklamada bir cümleyle söyle.
- **Taraf sorusu:** Sen olsan denize mi yürürdün, kıyıda mı saklanırdın? · **Kardeşi:** Ölüdeniz (6,0 kat)
- **Kaynak:** https://www.aa.com.tr/tr/yasam/su-ustunde-yuruyormus-hissi-veren-kizkumu-plajina-ziyaretci-akini/874444 · https://www.hurriyet.com.tr/gundem/turistler-buraya-denizin-ustunde-yurumek-icin-akin-ediyor-40443423

### 6. Avanos, Özkonak yeraltı şehri · kör puan 14,0
- **Başlık:** Avanos'ta tarlasına verdiği su kaybolan çiftçi
- **Replikler:** "Baba, saatlerdir su veriyoruz, tarla hâlâ kupkuru" · "Fare deliğidir oğlum, kazmayı getir" · "Bu deliğin sonu yok, kolum yetişmiyor" · [kart: Birkaç saat sonra] · "Bekle, tarlamın altında neden odalar var?"
- **Hikâye:** 1972'de bir çiftçi, tarlasına verdiği suyun nereye kaybolduğunu ararken yeraltı şehrini bulur.
- **Son kare:** `Özkonak Underground City.jpg` (CC BY-SA 3.0)
- **Dikkat:** Bulan kişinin adı verilmez. "60 bin kişi" gibi sayılar tartışmalı, kullanma.
- **Taraf sorusu:** Sen o deliğe girer miydin, yoksa kapatır mıydın? · **Kardeşi:** Çatalhöyük'ün sekisi (3,8 kat)
- **Kaynak:** https://en.wikipedia.org/wiki/%C3%96zkonak_underground_city · https://showcaves.com/english/tr/subterranea/Ozkonak.html · https://www.atlasobscura.com/places/ozkonak-underground-city

### 7. Konya, Karapınar obrukları · kör puan 14,0
- **Başlık:** Konya'da bir gecede tarlayı yutan çukur
- **Replikler:** "Baba, gece tarladan gök gürültüsü gibi ses geldi" · "Yat uyu kızım, tarla bir yere kaçmaz" · [kart: Sabah olunca] · "Dur, bir adım daha atma!" · "Bekle, tarlamız nereye gitti?"
- **Hikâye:** Karapınar'da çiftçiler gece gök gürültüsü gibi bir ses duyar, sabah tarlada dev bir çukur açılmıştır.
- **Son kare:** `Meyil obruğu.JPG` (CC BY-SA 4.0, Okhilal); yedek: `Trockene Riesendoline bei Çıralı (Karapinar, Provinz Konya).jpg` (CC BY-SA 4.0, Christian1311)
- **Dikkat:** Fotoğraf daha eski, doğal bir obruktur: "o tarla" deme, "Karapınar'daki obruklardan biri" de. Kişi adı yok.
- **Taraf sorusu:** Sen o tarlaya bir daha girer miydin? · **Kardeşi:** Cennet-Cehennem çukuru (4,1 kat)
- **Kaynak:** https://www.trthaber.com/haber/yasam/konyada-obruk-olustu-375413.html · https://www.karar.com/sehir-haberleri/bir-gunde-iki-devasa-obruk-tam-100-metre-capinda-10-metre-derinliginde-1890676

### 8. Tarsus, Yedi Uyuyanlar (Ashab-ı Kehf) Mağarası · kör puan 13,5
- **Başlık:** Tarsus'taki mağarada bir gece uyuyanların uyandığı gün
- **Replikler:** "Askerler peşimizde, mağarada uyursak bizi bulamazlar" · "Bir şey olmaz, sabah inip ekmek alırım" · [kart: Sabah olunca] · "Bu para üç yüz yıllık, sen bunu nereden buldun?" · "Bekle, biz bu mağarada kaç gece uyuduk?"
- **Hikâye:** Anlatılana göre zalim hükümdardan kaçan gençler mağarada uyur. Biri ekmek almaya inince parasının yüzyıllar öncesinden kaldığı anlaşılır.
- **Son kare:** `Tarsus 15.jpg` (CC BY-SA 4.0, Leon petrosyan); yedek: `ASHAB-I KEHF MAGARASI - SEVEN SLEEPERS CAVE MERSIN TARSUS.jpg` (CC0)
- **Dikkat:** Dinî konu, ton saygılı, şaka yok. "Gerçek mağara budur" deme: Efes ve Afşin de aynı adı taşıyor. **Ramazan'a uygun** (2027'de yaklaşık 8 Şubat - 9 Mart); o zamana sakla.
- **Taraf sorusu:** Sen o fırıncı olsan adama inanır mıydın?
- **Kaynak:** https://goturkiye.com/faith/cave-of-the-seven-sleepers-eshab-i-kehf · https://hurriyetdailynews.com/seven-sleepers-cave-49095

### 9. Şanlıurfa, Halfeti / Savaşan köyü · kör puan 13,5
- **Başlık:** Şanlıurfa'da gölün ortasından çıkan minare
- **Replikler:** "Yarın bu köyde basacak toprak kalmayacak, yükle" · "Baba, camiyi de mi burada bırakıyoruz?" · "Su oraya kadar çıkmaz, yine gelir ezanını dinleriz" · [kart: Yıllar sonra] · "Bekle, suyun ortasındaki minare bizim caminin mi?"
- **Hikâye:** 2000'de baraj su tutunca köy sular altında kalır, caminin minaresi suyun üstünde kalır.
- **Son kare:** `Savaşyan Köyü. Halfeti Şanlıurfa.jpg` (CC BY-SA 4.0, Beytullah eles; dikey 4000x6000, gözle bakıldı)
- **Dikkat:** Köyün adı Savaşan. Mezarlıklar hakkında iddia yok, baraj siyasetine girme.
- **Taraf sorusu:** Sen olsan köyünü bırakıp gider miydin?
- **Kaynak:** https://www.aa.com.tr/tr/yasam/batik-kent-savasan-koyu-cazibe-merkezi-oluyor/1435245 · https://www.trthaber.com/haber/kultur-sanat/sular-altinda-kalan-savasan-koyu-cazibe-merkezi-oluyor-410289.html

### 10. Niğde Müzesi, sarı saçlı mumya · kör puan 13,5
- **Başlık:** Niğde Müzesi'nde bin yıldır saçı sarı kalan kadın
- **Replikler:** "Usta gel, bu taşın altında biri yatıyor" · "Bin yıllık mezar burası, kemikten başka ne olacak" · "Kemik değil, uyuyor gibi" · "Bekle, saçları neden hâlâ sarı?"
- **Hikâye:** Ihlara'da bir kilisede bulunduğu anlatılan, saçları sarı kalmış yaklaşık bin yıllık mumya bugün Niğde Müzesi'nde.
- **Son kare:** `Nigde museum Female mummy 10th AD 0956.jpg`; dikey yedek: aynı adın `0958`'i (CC BY-SA 4.0, Dosseman)
- **Dikkat:** İnsan kalıntısı: saygılı ton. "Rahibe" olduğu kanıtlı değil. Müzedeki çocuk mumyaları anılmaz, gösterilmez. Nasıl bulunduğu belirsiz (yurt dışına kaçırılırken ele geçtiği yazılıyor): sahne temsilîdir.
- **Taraf sorusu:** Müzede mi kalmalı, yeniden mi gömülmeli? · **Kardeşi:** Çatalhöyük'ün sekisi (3,8 kat)
- **Kaynak:** https://www.hurriyet.com.tr/gundem/sarisin-rahibe-ve-4-cocuk-mumyasi-1000-yildir-bozulmuyor-mecbur-kalmadikca-acmiyoruz-40883696 · https://hurriyetdailynews.com/mummies-of-anatolia--71169

### 11. Erzincan, Kemaliye Taş Yol · kör puan 13,5
- **Başlık:** Kemaliye'de dedelerin torunlara bıraktığı yol
- **Replikler:** "Dede, bu dağı elle oymak ne kadar sürer?" · "Ben göremem oğlum, belki sen de göremezsin" · "O zaman neden oyuyoruz?" · "Benim dedem de bana aynı cevabı vermişti"
- **Hikâye:** Köylüler 1870'te kayayı elle oymaya başlar, yol 132 yıl sonra, 2002'de biter.
- **Son kare:** `Kemaliye Taş road.jpg` (CC BY-SA 4.0)
- **Dikkat:** Yapımda ölenler için belge yok, söyleme. Son bölümü devlet desteğiyle bitti.
- **Taraf sorusu:** Bitişini göremeyeceğin bir yola başlar mıydın?
- **Kaynak:** https://www.dha.com.tr/foto-galeri/132-yillik-tas-yol-suyla-doldu-2022282 · https://www.ntv.com.tr/yasam/yapimi-tam-132-yil-surmus-tas-yolu-buzla-kaplandi-1754769

### 12. Sapanca Gölü · kör puan 13,3
- **Başlık:** Sapanca Gölü'nün altında kaldığı anlatılan kasaba
- **Replikler:** "Gece yarısı tepeye kaç, kimseye bir şey söyleme" · "Neden baba, komşularıma ne olacak?" · "Kapı kapı gezdim, bir tas suyu bana çok gördüler" · [kart: Sabah olunca] · "Bekle, koca kasabanın yerinde neden göl var?"
- **Hikâye:** Anlatılana göre zengin kasabada dervişe kimse su vermez, yalnız fakir sapancı kapısını açar. Sabah kasabanın yerinde göl vardır.
- **Son kare:** `Sapanca Lake (2020).jpg` (CC BY-SA 4.0)
- **Dikkat:** "Sapancı" saban yapan ustadır, repliğe koyma. Göl aslında çok daha eski, doğal bir göldür.
- **Taraf sorusu:** Bir tas su için bütün kasaba cezalandırılır mı? · **Kardeşi:** Sarıkız (6,4 kat)
- **Kaynak:** https://sakarya.ktb.gov.tr/TR-107078/efsaneler.html · https://www.sapanca.bel.tr/sayfa/sapanca-kulturel

### 13. Antalya, Çıralı Yanartaş · kör puan 13,3
- **Başlık:** Antalya'da iki bin yıldır sönmeyen ateş
- **Replikler:** "Üç kova su döktüm, ateş hâlâ yanıyor!" · "Toprak at üstüne, orman tutuşacak" · "Attım, toprağın içinden yine çıktı" · "Bekle, bu ateş taşın içinden mi geliyor?"
- **Hikâye:** Çıralı'da kayaların arasından çıkan alev antik çağdan beri yanıyor.
- **Son kare:** `Eternal Flames Of Yanartas` (Commons curid 97977794; CC BY-SA 4.0, Free To Use Sounds; dikey 4000x6000)
- **Dikkat:** Söndürünce kendiliğinden yeniden yandığı yalnız gezi yazılarında: "anlatılana göre". Sebebi yerden çıkan doğal gaz. İzleyiciye ateşi söndürmeyi denemesini önerme.
- **Taraf sorusu:** Sen bu ateşin yanında gece kalır mıydın?
- **Kaynak:** https://www.kemer.bel.tr/en/historical-places/yanartas.html · https://www.discoverwildlife.com/environment/mount-chimaera-turkey

### 14. Demre, Kekova Batık Şehir · kör puan 13,3
- **Başlık:** Kekova'da denizin içine inen ev merdivenleri
- **Replikler:** "Anne kalk, yer sallandı, deniz kapıdan giriyor" · "Merdivenden yukarı kaç, sakın geri dönme" · "Bir şey olmaz, altınları alıp geliyorum" · [kart: Yüzyıllar sonra] · "Bekle, bu merdiven denizin içinde kimin evine iniyor?"
- **Hikâye:** Eski depremlerde kıyıdaki evlerin bir bölümü denize gömülür. Merdivenleri bugün suyun içinde görülür.
- **Son kare:** `Sunken City of Kekova - 2014.10 - panoramio.jpg` (CC BY 3.0, rheins); yedek: `Sunken city of Kekova - panoramio (10).jpg` (CC BY 3.0, Tanya Dedyukhina)
- **Dikkat:** Yıl verme, "eski depremlerde" de. Yakın tarihli deprem acısını çağrıştıran görüntü yok; sahne antik giysiyle.
- **Taraf sorusu:** Sen altınlar için geri döner miydin? · **Kardeşi:** Ölüdeniz (6,0 kat)
- **Kaynak:** https://kureansiklopedi.com/tr/detay/kekova-antalya-ffb43 · https://hurriyetdailynews.com/city-swallowed-by-sea-now-center-of-boat-tours-186035

### 15. Bursa, İznik Gölü bazilikası · kör puan 13,3
- **Başlık:** İznik Gölü'nde çocukların suyun altında gördüğü duvarlar
- **Replikler:** "Baba, gölün dibinde ev var, ayağım duvara değdi" · "Göl burası oğlum, uydurma" · "Yemin ederim, duvarın üstünde yürüdüm" · [kart: Yıllar sonra] · "Bekle, havadan çekilen fotoğraftaki bu yapı ne?"
- **Hikâye:** Yüzen çocuklar göldeki duvarları yıllarca görür, kimse önemsemez. 2014'te hava fotoğrafında 1.600 yıllık bir yapı çıkar.
- **Son kare:** **fotoğraf aranacak** (havadan ya da bugünkü kuru hali); bulunamazsa bu konu geçilir
- **Dikkat:** Göl çekildi, kalıntı bugün karada. "Balıkçılar biliyordu" kaynaksız.
- **Taraf sorusu:** Çocuğun böyle dese inanır mıydın? · **Kardeşi:** Çatalhöyük'ün sekisi (3,8 kat)
- **Kaynak:** https://www.nationalgeographic.com/history/article/turkey-lakes-drought-archaeology-basilica-saint-neophytos · https://www.haberturk.com/iznik-golu-ndeki-bazilikanin-13-yuzyilda-gomulerek-terk-edildigi-ortaya-cikti-3208068

### 16. Niğde, Alaaddin Camii taç kapısı · kör puan 13,0
- **Başlık:** Niğde'de cami kapısında yalnız yazın beliren kız yüzü
- **Replikler:** "Beyin kızına âşığım, yüzünü gizlice taşa oyacağım" · "Bey fark ederse yandın usta" · "Fark etmez, onu yalnız yaz güneşi gösterecek" · [kart: 800 yıl sonra, bir yaz sabahı] · "Bekle, kapının üstündeki taçlı kız kim?"
- **Hikâye:** Anlatılana göre taş ustası, kavuşamayacağı kızın yüzünü cami kapısına gizler. Yüz yalnız yaz sabahları ışık ve gölgeyle belirir.
- **Son kare:** **gölgeli fotoğraf aranacak** (kapının gölgesiz hali yetmez); bulunamazsa bu konu geçilir
- **Dikkat:** Yaz sabahı 09.00-11.00 arası görülüyor. Cami: saygılı ton.
- **Taraf sorusu:** Usta yüzü gizlemekte haklı mıydı? · **Kardeşi:** Sultanahmet'in minaresi (4,9 kat)
- **Kaynak:** https://en.wikipedia.org/wiki/Ni%C4%9Fde_Alaaddin_Mosque · https://yerel-haberler.haberturk.com/nigde-haberleri/800-yillik-selcuklu-camisi-meraklilarini-bekliyor-116895547

### 13'ün altında kalanlar (kaynağı var; replikleri yeniden yazılıp 13'ü geçerse kullanılır)

| Konu | Puan | Öz ve dikkat | Son kare |
|---|---|---|---|
| Mardin Dara'da toplu mezar | 12,8 | cam zeminin altındaki kemikler; 573-591 hikâyesi yorumdur, çocuk kemikleri var: saygılı ton | kemiklerin serbest fotoğrafı yok; dışarısı `Dara Nekropol Alanı.jpg` (CC0) |
| Bursa Cumalıkızık, Cin Aralığı | 12,8 | işgalden kaçan köylüler 80 cm'lik aralıktan kaybolur, askerler "cin işi" der; sözlü rivayet, yalnız "askerler" de | aralığın fotoğrafı aranacak (`commons.py kategori "Streets in Cumalıkızık"`) |
| Aspendos: kralın kızı | 12,8 | kral kızı ikiye bölmeye karar verir, seven vazgeçer; yalnız "karar verir" | `Aspendos Amphitheatre.jpg` (CC BY-SA 3.0) |
| Ürgüp Üç Güzeller | 12,8 | kaçan prenses, çoban ve çocukları taş kesilir; kaynak ince | `Üç Güzeller-Ürgüp (1).jpg` (CC BY-SA 3.0) |
| Yozgat Gelin Kayası | 12,5 | eşkıyadan kurtulmak için taş olmayı dileyen gelin | serbest fotoğraf yok |
| Mersin Aynalıgöl (Gilindire) | 12,5 | 1999'da kirpinin peşinden giren çoban dağın içinde göl bulur; ad verme | `Gilindire cave lake.jpg` (CC BY-SA 4.0) |
| Bergama Asklepion | 12,5 | kapıdan çevrilen hasta yılan zehirli süt içip iyileşir; ölmek isteyen sürüm kullanılmaz | yılanlı sütun (Commons'ta ara) |
| Bozcaada Kalesi | 12,3 | iftirayla sandıkta denize atılan oğul; baltayla kesilen halat ayrıntısını doğrula | `Çanakkale Bozcaada Kalesi.jpg` (CC BY-SA 4.0) |
| Hatay Titus Tüneli | 12,0 | dağı elle delen esirler; "bin esir" rivayet, kapalı bölüm 130 m | `Titus Tunnel, Seleucia Pieria.jpg` (CC BY-SA 3.0) |

## A. Türkiye — gizem, efsane, yer (altın dönemin en güçlü damarı)

| | Konu | Kanca (başlık fikri) | Kanıt görseli |
|---|---|---|---|
| ✅ | Derinkuyu yeraltı şehri (1963'te bulundu) | Evini tamir ederken duvarın arkasında bir şehir buldu | **Örnek bölüm hazır:** `episodes/derinkuyu` |
| ✅ | Çanakkale'de "bulutun içinde kaybolan" İngiliz taburu (1/5 Norfolk, 1915) | Çanakkale'de bir bulutun içine girip kaybolan tabur | Yapıldı (referans seti; Instagram 198K) |
| ⭐ | Kayaköy (Fethiye) — boşaltılan hayalet köy | Bir gecede terk edilen 500 evlik köy | Köy fotoğrafları |
| ✅ | Divriği Ulu Camii'nde güneşin oluşturduğu "namaz kılan adam" gölgesi | Her öğleden sonra cami kapısında beliren gölge | Gölge fotoğrafı · **yapıldı (`3d-005-divrigi`)** |
| ✅ | Göbeklitepe | Piramitlerden yaklaşık 7.000 yıl önce yapılan tapınak | Yapıldı (`gobeklitepe-mezar-tasi`) |
| ✅ | Ağrı'daki "Nuh'un Gemisi" izi (Durupınar formasyonu) | 1959'da bir pilotun çektiği fotoğraf | Hava fotoğrafı · **yapıldı (`3d-010-durupinar`, 0,4 kat)** |
| ✅ | Yerebatan Sarnıcı'ndaki ters Medusa başları | Neden ters konuldular? | `yerebatan-bodrum-balik`'te kanıt olarak kullanıldı |
| | Hasankeyf'in sular altında kalması | 12.000 yıllık şehir artık suyun altında | Önce/sonra fotoğrafı |
| ✅ | Kız Kulesi efsanesi | Yılandan korunsun diye kuleye kapatılan kızı yılan soktu | Yapıldı (referans seti; Instagram 172K) |
| | Ayasofya'daki "terleyen sütun" | Parmağını sokup dilek tutulan delik | Sütun |
| ✅ | Hierapolis'teki "Cehennem Kapısı" (Pamukkale): giren hayvan düşüp ölür, rahipler sağ çıkar | "Bu kapıdan geçen kuş düşüyor, ben geçerim" | Plutonion kazısı (Commons); dönüş: yerden çıkan gaz · **yapıldı (`hierapolis-cehennem-kapisi`, 1,2 kat)** |
| ⭐ | Yanartaş / Khimaira (Olimpos): binlerce yıldır sönmeyen alevler | "Bu dağdaki ateş hiç sönmüyor mu?" | Çıralı alevleri (Commons) |
| ⭐ | Yedi Uyuyanlar (Efes, Tarsus, Afşin): mağarada uyuyup uyandığında parası geçmeyen gençler | "Biraz uyuyalım, yarın şehre ineriz" → kart "Yıllar sonra" | Mağara (Commons), minyatür (PD); efsane |
| ✅ | Cennet ve Cehennem obrukları (Silifke): Tayfon'un hapsedildiği anlatılan çukur | "Aşağı inme, orası cehennem" | Obruk (Commons) · **yapıldı (`cennet-cehennem-obrugu`, 4,1 kat)** |
| ✅ | Nemrut Dağı'nda bulunamayan kral mezarı | "Kralın mezarı bu tepenin altında mı?" | Dev başlar (Commons) · **yapıldı (`nemrut-kral-mezari`, 1,0 kat)** |
| | Giresun Adası ve Amazon efsanesi | "Bu adaya erkek ayak basamaz" | Ada (Commons); efsane |
| ✅ | Yedikule Zindanları'ndaki "Kanlı Kuyu": idam edilenlerin başlarının atıldığı anlatılan kuyu | "Gardiyan bey, bu kuyudan neden ses geliyor?" | Yedikule (Commons); rivayet; grafik yok · **yapıldı (`yedikule-kanli-kuyu`, 2,0 kat)** |
| ⭐ | Topkapı'daki Cellat Çeşmesi: cellatın idamdan sonra elini ve kılıcını yıkadığı anlatılan çeşme | "Su içeyim mi bu çeşmeden?" | Çeşme (Commons); rivayet |
| ✅ | Boğaz'ın dibinde ayakta duran çuvallar: dalgıcın gördüğü anlatılan, Sultan İbrahim dönemine bağlanan rivayet | "Bekle, dipteki çuvallar neden ayakta duruyor?" | Sarayburnu (Commons); rivayet, belgesiz; kurbanlarla alay yok · **yapıldı (`sarayburnu-cuvallar`, 0,7 kat)** |
| ⭐ | Yuşa Tepesi (Beykoz): 17 metrelik mezar | "Hocam, bu mezar neden bu kadar uzun?" | Türbe (Commons); dini ton saygılı |
| ✅ | Çatalhöyük: ölülerin evin tabanının altına gömülmesi (MÖ 7000) | "Bu evin altında kim yatıyor?" | Kazı (Commons); arkeoloji, doğrulanır · **yapıldı (`catalhoyuk-sekinin-alti`, 3,8 kat)** |
| | Doğubayazıt meteor çukuru: 1892'de gökten düşen ateşin açtığı anlatılan çukur | "Dün gece gökten ateş düştü" | Çukur (Commons); tarih tartışmalı |
| | Ayvalık Şeytan Sofrası: kayadaki "şeytanın ayak izi" | "Bu ayak izi kimin?" | Tepe (Commons); efsane |
| ✅ | Spil Dağı'ndaki Ağlayan Kaya (Niobe): ağlayan anneden taşa dönüşen kaya | "Bu kayadan neden hep su damlıyor?" | Kaya (Commons); mitoloji · **yapıldı (`manisa-aglayan-kaya`, 0,7 kat)** |
| | Karapınar obrukları (Konya): tarlada bir gecede açılan dev çukurlar | "Dün burada tarla vardı" | Obruk (Commons); kişi adı yok |
| | Van Gölü canavarı | "Gölde bir şey yüzüyor" | Göl (Commons); görüntüyü çeken kişi hayatta: adı ve görüntüsü yok |

## A+. Türkiye'nin bildiği efsaneler ve ünlü anekdotlar (yalnız bilinmeyen dönüşle; haftada en çok 1-2)

Ortak şablon: izleyici adı duymuş, bu ayrıntıyı bilmiyor; sıradan biri (usta, işçi, kâtip, köylü) konuşur. Dönüşü herkes
biliyorsa (seyahat/şefaat, gölge etme, Truva atı) B = 0: ya bilinmeyen belgeli bir ayrıntı bul ya da seçme. Yorum testini yap.

| | Konu | Kanca (ilk replik fikri) | Not |
|---|---|---|---|
| ✅ | Sultanahmet'in altı minaresi | Yapıldı (`sultanahmet-alti-minare`, 31.10) | 4,9 kat, 149 bin: tuttu. Yorumlar Mekke'ye yedinci minareyi hatırlattı (yorum testi) |
| ⭐ | Bursa Ulu Camii'nin 20 kubbesi: Niğbolu'dan sonra adanan 20 cami | "Padişahım, yirmi cami sözü vermiştiniz" | Ulu Cami iç mekân (Commons) |
| ⭐ | Selimiye'deki ters lale: arsasını satmayan kadın efsanesi | "Bu tarlayı satmam, lalelerim var" | Ters lale motifi (Commons); efsane |
| ✅ | Karagöz ile Hacivat: Bursa'da inşaatı şakalarıyla yavaşlatan iki işçi efsanesi | "Usta, bir fıkra daha, sonra çalışırız" | Ölüm efsanesi: mizah duruma, kişilere değil · **yapıldı (`bursa-karagoz-hacivat`, 0,5 kat)** |
| ⭐ | Evliya Çelebi'nin rüyası: "şefaat" diyecekken "seyahat" dedi | "Ya Resulallah, seya... şefaat!" | Seyahatname sayfası (PD); dini ton saygılı |
| ⭐ | Uzun Mehmet ve Zonguldak kömürü (1829): ödül ve şüpheli ölüm anlatısı | "Paşam, yanan bir taş buldum" | Ölüm "iddiaya göre"; Midas'la arka arkaya gelmesin |
| ⭐ | Zeugma'daki Çingene Kızı mozaiğinin kaçırılan parçaları ve dönüşü | "Hocam, bu mozaiğin yarısı nerede?" | Gaziantep (Commons); dönüş tarihini doğrula |
| ⭐ | Yorgun Herakles: üst yarısı yıllarca yurt dışında kalan heykel | "Hocam, heykelin üst yarısı yok" | Antalya Müzesi (Commons); dönüş tarihini doğrula |
| ✅ | Noel Baba'nın kemikleri: Demre'den İtalyan denizcilerin kaçırdığı aziz | "Bu mezarı açmayın, azizin mezarı" | Aralık için; Demre kilisesi (Commons) · **yapıldı (`demre-noel-baba-kemik-1087`, 1,3 kat)** |
| | Sinoplu Diyojen ve İskender: "Gölge etme" | "Ne istersen iste, dünya senin" | Sinop; PD tablo |
| | Gordion düğümü (Polatlı) | "Düğümü çözen Asya'nın kralı olacak" | Midas'la aynı yer: arka arkaya gelmesin |
| ✅ | Herostratos: ünlü olmak için Efes'teki Artemis Tapınağı'nı yakan adam | "Bu tapınağı yakarsam adım hiç unutulmaz" | Adı yasaklandı ama biliniyor; Efes (Commons) · **yapıldı (`herostratos-artemis-356`, 1,0 kat)** |
| | Ferhat ile Şirin: Amasya'da dağı delen Ferhat | "Şirin için bu dağı delip suyu getireceğim" | Amasya su kanalı (Commons); efsane |
| | Kırkpınar'ın adı: sabaha kadar güreşen pehlivanlar efsanesi | "Bir şey olmaz, sabaha kadar güreşiriz" | Güreş fotoğrafı (Commons, dönem) |
| | IV. Murad'ın gece teftişi ve tütün yasağı | "Efendi, bir nargile iç, kimse görmez" | Şiddet anlatılmaz; dönem gravürü (PD) |
| | Çanakkale'deki Truva atı aslında bir Hollywood filminden | "Bu at gerçek mi, Truva'dan mı kaldı?" | Film afişi telifli: yalnız kordon fotoğrafı |
| | Kleopatra plajı (Sedir Adası): Mısır'dan getirildiği anlatılan kum | "Bu kumu Mısır'dan gemiyle getirdik" | Ada (Commons); efsane |
| ✅ | Bodrum'daki Mausoleion: dünya harikasının taşları kale duvarında | "Şövalye efendi, bu taşları nereden buldunuz?" | Kale duvarı (Commons) · **yapıldı (`bodrum-mozole-1522`, 1,2 kat)** |
| | Mihrimah Sultan camileri ve 21 Mart güneş-ay efsanesi | "Hocam, bu cami neden bu kadar pencereli?" | Astronomi iddiası tartışmalı: efsane diye |

## B. Türkiye — deprem, mucize, kahramanlık (1.4M-1.7M getiren damar)

| | Konu | Kanca | Not |
|---|---|---|---|
| ⭐ | Aleyna Ölmez — Kahramanmaraş, 248 saat sonra kurtarıldı | 248 saat sonra enkazdan çıkan kızın ilk sözü | Haber görüntüleri |
| ⭐ | Nusret Mayın Gemisi (1915) | 26 mayınla tarihi değiştiren küçük gemi | Tarihsel; müze gemisi fotoğrafı |
| | 1999 Gölcük depremi — doğrulanmış bir kurtuluş hikâyesi | (haber arşivinden seç) | Hassas: aileler hayatta |
| | Kahramanmaraş — doğrulanmış "kayıp-bulunma" hikâyeleri | (AFAD/haber kaynaklı seç) | Uydurma "melek" hikâyelerinden kaçın; "iddiaya göre" dili |

## C. Türkiye — tarihî facia, suç, kader ironisi (2. damar; altın dönemde kezzap 28M, Kırkağaç 11M)

Kurallar: kurbanı **insan** olarak anlat (kim olduğu, hayalleri), failin ayrıntısını değil. Mizah yok, grafik görüntü yok.
Hassas kelimeler sansürlü (STIL). **Sert filtre:** ilgili herkes en az 10 yıl önce ölmüş ya da kimliksiz, çocuk merkezde
değil, dava kapanmış. Osmanlı ve erken Cumhuriyet dönemi en güvenlisi.

| | Konu | Kanca | Not |
|---|---|---|---|
| ✅ | Patrona Halil (1730): padişahı tahttan indiren hamam tellağı, birkaç hafta sonra kendisi öldürüldü | "Ağa, bugün hamamı kapatıyorum, işim var" | Kader ironisi; dönem gravürü (PD) · **yapıldı (`patrona-halil-1730`, 0,7 kat)** |
| | Kendi bilgin: Osmanlı/erken Cumhuriyet faciası, çözülmemiş eski ölüm, yer adıyla anılan "olay" | — | §5 tablosu ve sert filtre |
| ✗ | Münevver Karabulut (2009), Pınar Gültekin (2020), Yenidoğan çetesi | — | Sert filtreye takılır (yaşayan fail ya da aile, yakın tarih): seçme |

## D. Dünya — çözülemeyen gizemler (2025-26'da 100-170K; Türkiye bağlantısı olmadığı için tavan daha düşük)

| | Konu | Kanca |
|---|---|---|
| ✅ | Dyatlov Geçidi (1959) | Çadırı içeriden kesip çıplak ayakla kaçtılar — **örnek bölüm hazır:** `episodes/dyatlov-gecidi` |
| ⭐ | Elisa Lam / Cecil Oteli (2013) | Asansördeki son görüntü |
| ⭐ | Hinterkaifeck çiftliği (1922) | Çatıdan ayak sesleri geliyordu |
| | Somerton Adamı — "Tamam Shud" (1948) | Cebinden çıkan kâğıtta tek kelime vardı |
| | Sodder çocukları (1945) | Yangından sonra 5 çocuğun hiçbir izi bulunamadı |
| | Bodom Gölü (1960) | Çadırdaki 4 gençten sadece biri kurtuldu |
| | Mary Celeste (1872) | Masada yemekler duruyordu, mürettebat yoktu |
| | 1518 Dans Vebası (Strazburg) | İnsanlar ölene kadar dans etti |
| | Lady Be Good (1943) | 15 yıl sonra çölde bulunan bombardıman uçağı |
| | MH370 (2014) | 239 kişiyle iz bırakmadan kaybolan uçak |
| | Roanoke — "CROATOAN" (1590) | Bütün koloni kayboldu, geriye tek kelime kaldı |
| | Overtoun Köprüsü | Köpeklerin kendini attığı köprü |
| | Kaspar Hauser (1828) | Hayatı boyunca karanlık bir hücrede tutulan çocuk |

## E. Dünya — hayatta kalma, kahramanlık, vefa (izleyici yorumlarında en çok "saygı" alan tür)

| | Konu | Kanca |
|---|---|---|
| ⭐ | Tsutomu Yamaguchi | Hem Hiroşima'dan hem Nagazaki'den sağ kurtulan adam |
| ⭐ | Violet Jessop | Titanik, Olympic ve Britannic — üç gemi kazasından kurtulan kadın |
| ⭐ | Vesna Vulović (1972) | 10.000 metreden paraşütsüz düşüp yaşayan hostes |
| | Juliane Koepcke (1971) | Amazon'a düşen uçaktan tek kurtulan 17 yaşındaki kız |
| | Dashrath Manjhi | Karısı için 22 yıl dağı kazarak yol açan adam |
| | Wojtek | Polonya ordusunda onbaşı olan ayı |
| | Hachikō | Ölen sahibini 9 yıl istasyonda bekleyen köpek |
| | Desmond Doss | Eline silah almadan 75 askeri kurtaran sıhhiyeci |
| | 1914 Noel Ateşkesi | Düşman askerlerin siperden çıkıp futbol oynadığı gün |

## F. Gündem

Güncel olaylar bu listeye yazılmaz; her gün `python tools/gundem.py` ile taranır.
Kurallar: [`GUNDEM.md`](GUNDEM.md). **Gündem kancalı eski hikâyeler** (yıldönümü, yeni açılan belge,
yeni film/dizi) en güçlü grup: bu listedeki bir konu gündeme düşerse öne al.

## Seri fikirleri (düzenli izleyici için)

- **"Türkiye'nin Çözülemeyen Gizemleri #N"** — A ve C listesinden.
- **"Bir Yer, Bir Lanet"** — mekân odaklı (mağara, mezarlık, terk edilmiş köy).
- **"Tarihsel"** — kanalın adına dönüş: Çanakkale, Kore, Kurtuluş Savaşı'ndan insan hikâyeleri
  (kanalın ilk 6 videosundan "29 yıl ormanda yaşayan asker" 2.3M aldı).
