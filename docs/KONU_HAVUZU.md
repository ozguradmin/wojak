# Konu Havuzu

Kanalda **daha önce yapılmamış** konular; yapılanlar ✅ ve sonucuyla (kat = ilk 48 saat ÷ komşu bölümlerin medyanı).
**Konu seçerken yalnız §A0'ın başını oku** (ilk 10 konu: `awk '/^## A0/{p=1} p&&/^### /{if(++n>10)exit} p' docs/KONU_HAVUZU.md`);
ötesi, §A0 azaldığında bakılacak ham fikirdir.

> **1.1.2027 (hesap sahibi): masal değil, gerçek olay.** Bu dosyada artık yalnız **gerçekten yaşanmış, belgeli** olaylar durur (el
> kitabı §5, birinci şart). Efsaneler ve rivayetler `docs/arsiv/KONU_HAVUZU_efsaneler.md`'ye taşındı: oradan konu seçilmez.

Her konuda üretimden önce **en az 2 bağımsız kaynakla doğrula** (`docs/URETIM_REHBERI.md` > 2); yabancı konu (D/E) en fazla 4'te 1 ve
ancak küresel bir haber dalgası varsa.

## A0. Hazır konular: gerçekten yaşandı; kaynağı, kısa replikleri ve kör puanı hazır (1.1.2027)

Puan, birbirini görmeyen **en az üç kör okuyucunun ortalamasıdır** (20 üzerinden), en yüksek puan üstte; yalnız savaş (damar 4) ve
saray (damar 5) konuları haftada birer tane çıksın diye araya serpildi. Aynı okumalarda bilinen bölümler
11'e oturtuldu (Ölüdeniz ve Mardin ~12, Sokullu ~9). Puan zayıfı ayıklar, en iyiyi söylemez: 1 puanlık fark sıra belirlemez; tek okuma
2-3 puan şaşabilir. Sözlerini değiştirdiğin konuyu iki ayrı okuyucuya ver, ortalamasını yaz (`python tools/kor_okuma.py --no 44
--tohum 2`, sonra `--tohum 3`).

**Kullanım:** her gün en üstteki 8 konu adaydır (seçim kuralı el kitabı §5). Replikler taslaktır, dili düzeltebilirsin; **uzatma, kişi adı
ekleme, ilk cümleyi yumuşatma.**
- **Gerçek mi:** olayın yılı, yeri ve "oldu" diyen kaynakların özeti; repliklerde neyin kurgu olduğu. Araştırmacı önce bunu iki kaynağı açıp
  yeniden doğrular; son replikteki dönüş belgeli çıkmazsa konu düşer, yedeğe geçilir. 44-53 1.1.2027 gecesi replik replik denetlendi, düzeltmeleri işlendi.
- **Fotoğraf:** ilk yazan **ilk kanıttır** (tam ekran). `docs/hazir_gorsel/` ile başlayanlar depoda hazır (kaynağı ve lisansı
  oradaki `KAYNAK.md`'de); ötekilerde `python tools/commons.py bilgi "<dosya adı>"` ile lisansı doğrula, indirip gözle bak.
- **Dikkat** satırı bağlayıcıdır.
- Kullandığın konuyu listeden **çıkar**, aşağıdaki "Kullanılanlar"a tek satır olarak yaz (yer ✅ bölüm adı, tarih), aynı teslim commit'ine koy:
  böylece listenin başı hep kullanılmamış konulardır.

### 44. Trabzon, pastayla uyutulan üsten kaçan pilot (1989) · kör puan 17,4 · damar 2
- **Başlık:** 1989'da nöbetçileri pastayla uyutup Trabzon'a kaçan pilot
- **Replikler:** "Nöbetçileri pastayla uyuttum!" · "Pastada ne vardı?" · "Uyku ilacı... Uçağı da kaçırıyorum" · [kart: Ertesi sabah, Trabzon] · "Moskova uçağı ve pilotu istiyor" · "Uçağı verin... Pilotu vermeyin"
- **Hikâye:** 1989'da bir Sovyet savaş pilotu, üsteki nöbetçilere uyku ilaçlı pasta yedirip MiG-29 uçağıyla Trabzon'a kaçar. Türkiye uçağı geri verir, pilotu vermez.
- **Gerçek mi:** Evet; Batılı ve Rus kaynaklar aynı şeyi yazıyor. 19 Mayıs 1989 akşamı "oğlum oldu" diyerek üç katlı çilekli pastayı gece nöbetindekilere (nöbetçi pilotlar, teknisyenler, muhafız odası) kendi eliyle dağıttı; 7 kişi hastaneye kaldırıldı, hepsi iyileşti. Yemeyenler: "rejimdeyim" diyen pilot, filo komutanı ve uçağın başındaki nöbetçi; onunla boğuşup vuruldu, yaralı uçtu, 20 Mayıs 05.10'da Trabzon'a indi. Moskova o gün **uçağı ve pilotu** birlikte istedi (TASS). Uçak iki günden kısa sürede geri verildi, pilot verilmedi: Türk mahkemesi beraat ettirdi, ABD'ye gitti. Kurgu olan: konuşmalar.
- **Fotoğraf:** 1) `MiG-29 at Farnborough.jpg` (kamu malı, 1988; 2860x1900, kızıl yıldızlı uçak yakından, çok güçlü) · 2) `Mikoyan-Gurevich MiG-29 "blue 10" Russian Air Force, Farnborough UK, September 1988. (5589824688).jpg` (CC BY-SA 2.0, Andrew Thomas; 3120x1991) · 3) `Trabzon Airport 03.jpg` (CC BY-SA 3.0, Stolbovsky; bugünkü salon). Arka plan: pist ya da üs, gece
- **Dikkat:** Fotoğraftaki aynı tip uçak, o uçak değil; açıklamada yaz. `Alex Zuyev in Aircraft.jpg` kullanma: 1980'lerden kare, Commons'a "kendi eseri" diye konmuş, lisansı şüpheli. Pilotun adı replikte ve başlıkta geçmez (2001'de öldü). Ülke kavgasına, casusluğa girme. Yaralanan nöbetçiyle şaka yok. "Pilot bizde kalsın" deme: Türkiye onu alıkoymadı, yalnız geri vermedi.
- **Taraf sorusu:** Sen olsan pilotu geri verir miydin?
- **Kaynak:** https://theaviationist.com/2026/05/09/alexander-zuyevs-great-escape-part-1/ · https://theaviationist.com/2026/05/10/alexander-zuyevs-great-escape-part-2/ · https://www.deseret.com/1989/5/21/18807729/soviet-pilot-defects-to-turkey-in-a-mig-29 (o günün haberi) · https://rg.ru/2019/05/20/istoriia-predatelstva-30-let-nazad-kapitan-zuev-ugnal-mig-29-v-turciiu.html · https://aif.ru/society/history/migom_v_turciyu_kak_voennyy_letchik_zuev_sbezhal_k_amerikanskoy_mechte

### 45. İstanbul, Kurtuluş: bir evin damına düşen uçak (1909) · kör puan 17,1 · damar 1
- **Başlık:** 1909'da İstanbul'da bir evin damına düşen uçak
- **Replikler:** "Damımıza gökten adam düştü!" · "Yaşıyor mu?" · "Yaşıyor, uçağı da bahçede" · [kart: Uçağı almaya gelince] · "Ne yapıyorsunuz, evimi yıktınız!" · "Parasını ödeyin... Sonra uçağınızı alın!"
- **Hikâye:** 1909'da İstanbul'da gösteri uçuşu yapan ünlü bir pilot, rüzgâra kapılıp bir evin üstüne düşer. Ev sahibi kadın, uçağı almaya gelen askerlere "Evimi yıktınız, önce parasını ödeyin" diye bağırır.
- **Gerçek mi:** Evet, kadının sözleri de belgeli (dönem gazetesinden, Belleten makalesi): "Ne yapıyorsunuz? Evimi yıktınız! Parasını ödeyin! Sonra balonunuzu alın!" 12 Aralık 1909; pilot eve çarptı, uçak bahçeye parçalanarak düştü, pilot hafif yaralandı. Kurgu olan: ilk üç replik.
- **Fotoğraf:** 1) **düşen uçağın kendisi**, 12 Aralık 1909'da Taksim kışlasının üstünde: [`docs/hazir_gorsel/1909_taksim_ucak.jpg`](hazir_gorsel/KAYNAK.md) (kamu malı, 607x375) · 2) kaza yeri: `docs/hazir_gorsel/1909_kaza_yeri.jpg` (kamu malı, 607x309, `kirp: false`) · 3) `Bleriot XI Thulin A 1910 b.jpg` (CC BY 3.0, J.Klank; 1010x694, aynı tip uçak havada, renkli)
- **Dikkat:** Kadın uçağa "balon" demiş; replikte anlaşılsın diye "uçağınızı" yazıyor, asıl sözü sabit yorumda ver (o günlerde çoğu kişi uçak görmemişti). Okuyucular "para pazarlığı sonu söndürüyor" dedi: son söz aslıyla da denenebilir, "Sonra balonunuzu alın!" "İstanbul'daki ilk uçuş" deme, ondan on gün önce uçan vardı. Mahallenin kimliğine vurgu yok.
- **Taraf sorusu:** Kadın haklı mıydı, yoksa önce pilota mı koşmalıydı?
- **Kaynak:** https://belleten.gov.tr/tam-metin/3482/eng · https://www.air-journal.fr/2020-12-12-le-12-decembre-1909-dans-le-ciel-violente-chute-de-bleriot-lors-dune-demonstration-le-vent-en-cause-5224548.html

### 46. İstanbul, saraydan çıkan on dokuz tabut (1595) · kör puan 17,3 · damar 5
- **Başlık:** İstanbul 1595: saraydan çıkan on dokuz tabut
- **Replikler:** "Saraydan on dokuz tabut çıkıyor!" · "Salgın mı var?" · "Hayır... Hepsi kardeş" · "Kim yaptı bunu?" · "Ağabeyleri... Dün padişah oldu"
- **Hikâye:** 1595'te İstanbul'da tahta çıkan padişah, aynı gece on dokuz erkek kardeşini boğdurtur. Ertesi gün saraydan on dokuz tabut çıkar; sandukalar bugün Ayasofya'nın bahçesindeki türbededir.
- **Gerçek mi:** Evet. 27 Ocak 1595 cuma günü tahta çıktı, o gece on dokuz kardeşi boğduruldu, cenazeler ertesi gün çıktı ve halkta büyük tepki oldu (TDV). Kurgu olan: tabutları gören iki kişi.
- **Fotoğraf:** 1) `Sultan 3.Murad Türbesi 2.jpg` (CC BY-SA 3.0, Randam; 2560x1920, türbenin içi, büyüklü küçüklü yeşil sandukalar; küçük sandukalar görünsün) · 2) `Sultan III. Murat Türbesi 2020-01-11 12.52.20 1792048053.JPG` (CC BY-SA 4.0, Kemal KOZBAEV; türbe ve Ayasofya dışarıdan)
- **Dikkat:** Ölenlerin çoğu çocuk: ton ağır, şaka yok, öldürme gösterilmez, müzik sakin. "Ağabeyleri" birkaç ağabey sanılabiliyor: "En büyük ağabeyleri..." de olur (doğru, en büyük oğuldu). Türbe öldürtenin değil **babasının** türbesi, içinde on dokuzdan çok sanduka var: "hepsi bu on dokuz" deme. Kişi adı açıklamada geçebilir.
- **Taraf sorusu:** Taht için kardeşini öldürtmek o günün kuralı mıydı, suç mu? · **Kardeşi:** kapıyı cellat sanıp açmayan şehzade (4,1 kat)
- **Kaynak:** https://islamansiklopedisi.org.tr/mehmed-iii · https://islamansiklopedisi.org.tr/murad-iii-turbesi · https://www.thecollector.com/sultan-mehmed-iii-executed-nineteen-brothers/

### 47. Erzincan, depremde kaçmayan mahkûmlar (1939) · kör puan 16,8 (1.1'de yeni sözlerle yeniden okundu: 45 ile aynı puan) · damar 1
- **Başlık:** 1939 Erzincan depreminde kaçmayan mahkûmlar
- **Replikler:** "Deprem hapishaneyi yıktı, kaçabiliriz!" · "Dur, enkazdan ses geliyor" · "Hâkim o! Çocukları da içeride" · "Kazın!" · [kart: Akşam sayımında] · "Kaç mahkûm kaçtı?" · "Hiçbiri efendi... Bıraktığın gibiyiz"
- **Hikâye:** 27 Aralık 1939'da Erzincan'da deprem cezaevini yıkar ama sağ kalan mahkûmlar kaçmaz. Enkazdan, aralarında şehrin hâkimi de olan yüzlerce kişiyi çıkarır; akşam sayımı tam çıkar.
- **Gerçek mi:** Evet, **son söz o günün gazetesinde:** "Bir tanesi bile kaçmamış.. Müddeiumumî geçerken sesleniyorlar: Merak etme efendi, bıraktığın gibiyiz" (Son Posta, 5 Ocak 1940; müddeiumumî = savcı). Hâkim: "Beni, karımı, çocuklarımı mahpuslar kurtardı" (Vakit, 3 Ocak 1940). Sayım: "Birer birer sayıldı: Tamam!" (Cumhuriyet, 6 Ocak 1940). Nisan 1940'ta 3804 sayılı kanunla 241 mahkûmun cezası büyük ölçüde indirildi. Kurgu olan: enkaz başındaki konuşma, sayımdaki soru.
- **Fotoğraf:** dönem gazeteleri hazır, hepsi kamu malı ([`docs/hazir_gorsel/`](hazir_gorsel/KAYNAK.md), `kirp: false`): 1) `1939_cumhuriyet_manset.jpg` (631x396; "Erzincan tamamen enkaz yığını haline geldi", telefonda çok net) · 2) `1940_fedakar_mahkumlar_kupur.jpg` (269x197; başlığı "Fedakâr mahkûmlar") · 3) `1940_kurtulan_mahkumlar_kupur.jpg` (251x433; "Fakat kaçmadılar") ya da `1940_tan_gazetesi.jpg` (1600x2069, manşet)
- **Dikkat:** "Bizi hapse atan hâkim" diye kesin yazma: gazete yalnız "belki içlerinden birçoğu da giydikleri hükmü bu hâkimin ağzından dinlemişlerdi" diyor (Vakit, 3 Ocak 1940); bu cümleyi sabit yorumda ver, tartışmayı o açar. "Bir günlüğüne salındılar" ve "hepsi affedildi" yanlış; yıkıntıda ölen mahkûmlar da oldu. "İyi insanlardı" deme, ağır suçtan yatanlar vardı. Aynı sitedeki `1939-erzincan-depremi.jpg` dergi fotoğrafıdır, serbest değil.
- **Taraf sorusu:** Sen olsan kaçar mıydın, kazar mıydın?
- **Kaynak:** https://www.malumatfurus.org/erzincan-depreminde-mahkumlar-1-gun-serbest-birakildi/ · https://tbbdergisi.barobirlik.org.tr/ViewPDF-1939-erzincan-depremi-kurtarma-calismalarinda-yer-alan-mahkumlarin-affi-baglaminda-turkiyedeki-af-uygulamasi-1489

### 48. Çanakkale, bomba diye atılan konserve (1915) · kör puan 17,1 · damar 4
- **Başlık:** 1915 Çanakkale: bomba diye atılan konserveye teşekkür
- **Replikler:** "Siperimize bomba attılar!" · "Patlamadı... Et konservesi bu!" · "Demek hediye, tütün yollayalım" · [kart: Düşman siperinde] · "Komutanım, teşekkür mektubu geldi!" · "Neye teşekkür? Bomba atmayı gösteriyordum!"
- **Hikâye:** 1915'te Çanakkale'de bir subay, askerlerine bomba atmayı göstermek için karşı sipere et konservesi fırlatır. Türk askerleri bunu hediye sanıp tütün ve teşekkür mektubu yollar.
- **Gerçek mi:** Evet, **mektubun kendisi duruyor** (Avustralya Savaş Anıtı): Türk askerlerinin Fransızca yazdığı teşekkür; 17. Tabur'dan bir subay bomba atmayı öğretirken Quinn's Post'ta konserve fırlatmış, karşıdan bir paket tütünle mektup gelmiş. Subay olayı kendi mektubunda da anlatmış (Shepparton Advertiser, 13 Aralık 1915): tarih 19 Ekim 1915, Türkler teşekkür edip bir de "iyi bir bıçak" istemiş (arama özetinden; sayfa otomatik okumaya kapalı, üretim günü `web_search` ile yeniden bak). Kurgu olan: konuşmalar, "bomba attılar" ilk tepkisi.
- **Fotoğraf:** 1) `RN and ANZACs at Quinn's Post.jpg` (kamu malı, Ernest Brooks, Mayıs 1915; 1300x940, o siper; sağ alttaki damgayı kırp) · 2) `StateLibQld 2 134763 Soldier poised with his rifle at Quinn's Post, Gallipoli.jpg` (kamu malı, 1000x663) · 3) `NZ soldiers at Quinn's Post, Gallipoli 1915 (16310179077).jpg` (CC BY 2.0, Archives New Zealand, 3725x2914)
- **Dikkat:** "Bomba sandılar" diye yazma, belgeli değil: "bomba diye atılan" doğru. 1. fotoğraf aynı siper ama olaydan aylar önce (tabur 20 Ağustos 1915'te geldi): "o an" deme. Mektubun taraması telifli, gösterme; var olduğunu yaz. Türk askeri gülünç olmasın: gülünen şey yanlış anlaşma. Savaşın seyri anlatılmaz.
- **Taraf sorusu:** Karşı siperden konserve gelse yer miydin?
- **Kaynak:** https://www.awm.gov.au/collection/C1304617 · https://www.awm.gov.au/collection/U51457 (tabur) · https://www.sbs.com.au/language/turkish/en/article/letter-from-turkish-soldiers-in-1915/m1dwolm4r · https://www.greatwarforum.org/topic/292712-one-of-many-incidents/ (1915 gazetesi)

### 49. İstanbul, oğluna hastalık bulaştıran anne (1718) · kör puan 16,8 · damar 1
- **Başlık:** 1718'de İstanbul'da oğluna hastalık bulaştıran anne
- **Replikler:** "Oğluma çiçek hastalığı bulaştırın!" · "Hanımım, çocuk ölebilir!" · "Biliyorum... İğneyi batırın" · [kart: Günler sonra] · "Şarkı söylüyor, yemek istiyor" · "Aşı tuttu... Çiçek artık dokunamaz"
- **Hikâye:** 1718'de İstanbul'da bir elçinin eşi, küçük oğlunu yaşlı kadınların bildiği yöntemle çiçek hastalığına karşı aşılatır, sonra yöntemi ülkesine taşır.
- **Gerçek mi:** Evet. Anne 23 Mart 1718 tarihli mektubunda oğlunun şarkı söyleyip oynadığını, akşam yemeğini sabırsızlıkla beklediğini yazdı. İğneyi yaşlı bir kadın yaptı, çocuk ağlayınca öteki kolu elçilik cerrahı tamamladı. Mektup aşıdan beş gün sonra yazıldı; aşının tuttuğu o gün daha belli değildi, bu yüzden kart "Günler sonra". 1721'de kızını da ülkesinde aşılattı. Kurgu olan: hizmetçiyle konuşma.
- **Fotoğraf:** 1) `Lady Mary Wortley Montagu with her son, Edward Wortley Montagu, and attendants by Jean Baptiste Vanmour.jpg` (kamu malı, yak. 1717; 2400x1820, anne ve **o çocuk**) · 2) Galata ya da elçilik çevresinin dönem gravürü
- **Dikkat:** Hafif hastadan alınan irinle yapılan aşılama (variolasyon); sonraki bilinen inek çiçeği aşısı değil, karıştırma. Bugünkü aşı tartışmasına girme, öğüt verme. Çocuğun yaşını yazma: kaynaklar "beşine basmamış" ile "altı" arasında ayrışıyor. Yaşlı kadının kimliğine vurgu yok.
- **Taraf sorusu:** O iğneyi sen batırtır mıydın, çocuğu alıp kaçar mıydın?
- **Kaynak:** https://www.nature.com/articles/s41599-020-0431-6 · https://fordham.edu/Halsall/mod/montagu-smallpox.asp · https://hekint.org/2020/07/13/lady-mary-wortley-montagu-and-smallpox/

### 50. Kayseri, Kültepe'deki 4 bin yıllık karı koca kavgası · kör puan 16,4 · damar 1
- **Başlık:** Kayseri'de 4 bin yıllık karı koca kavgası
- **Replikler:** "4 bin yıllık mektupta kavga var!" · "Savaş mı çıkmış?" · "Hayır, bir kadın kocasına yazmış" · "Ne demiş?" · "Evde yemek bırakmadın... Çocuklar aç!"
- **Hikâye:** Kayseri Kültepe'de bulunan yaklaşık 4 bin yıllık kil mektuplarda bir kadın, tüccar kocasına ambarı boşaltıp gittiğini, çocuklara yedirecek arpa kalmadığını yazar. Kocası da onun çok harcadığından yakınır.
- **Gerçek mi:** Evet. Kadın Asur'dan Kültepe'deki (Kaniş) kocasına yazıyor: ambarı boşaltmış, ardından kıtlık çıkmış, gümüş istiyor. Başka bir mektubunda "gel, ben hayattayken yüzünü göreyim" diyor. Kurgu olan: okuyan iki kişinin konuşması.
- **Fotoğraf:** 1) `Cuneiform tablet- caravan account MET DP-13441-004.jpg` (CC0, 3321x4000; aynı dönemin tüccar tableti, siyah fon, çok net) · 2) `Itur-ili - Business Letter - Walters 481462 - View A.jpg` (kamu malı, 1082x1800; tüccar mektubu) · 3) Kültepe kazı alanı (`Kültepe` kategorisi)
- **Dikkat:** Fotoğraftakiler aynı dönemin başka tabletleri: "o mektup" deme. Kadını ya da kocayı aşağılayan şaka yok; güzelliği sıradan bir ev kavgası olması.
- **Taraf sorusu:** Kadın mı haklı, kocası mı?
- **Kaynak:** https://archaeology.org/issues/november-december-2023/features/assyrian-women-of-letters/ · C. Michel, Women of Assur and Kanesh (2020)

### 51. Ankara, törende duran ilk yerli araba (1961) · kör puan 16,2 · damar 1
- **Başlık:** Ankara 1961: İlk yerli araba törende neden durdu?
- **Replikler:** "İlk yerli arabanın benzinini boşaltın!" · "Yarın paşa binecek ama!" · "Trene dolu depoyla almıyorlar" · [kart: Ertesi gün, törende] · "Neden durduk?" · "Paşam... Benzin bitti"
- **Hikâye:** 1961'de Eskişehir'de dört buçuk ayda yapılan ilk yerli otomobiller trenle Ankara'ya gönderilirken yangın çıkmasın diye benzinleri boşaltılır. 29 Ekim'de cumhurbaşkanı biner, araba az sonra durur: depo doldurulmamıştır.
- **Gerçek mi:** Evet; "Paşam, benzin bitti" direksiyondaki mühendisin belgeli sözü. Lokomotif buharlıydı, kıvılcımdan korkuldu. Yolda benzin almaları unutuldu; törende ilk arabaya alelacele benzin kondu, ikincisine tam konacakken cumhurbaşkanı bindi. Kurgu olan: istasyondaki konuşma.
- **Fotoğraf:** 1) `Devrim car in August 2026.jpg` (CC BY-SA 4.0, Kurmanbek; 1963x1473, arabanın **kendisi**, önden) · 2) `Devrim at Tülomsaş.jpg` (kamu malı, Makalp; 1365x1028)
- **Dikkat:** Kaç metre gittiği kaynaklarda 10, 100 ve 200 diye değişiyor: sayı verme, "az sonra" de. "Sabotajdı, engellediler" iddiasına ve partilere girme. "Paşa" yeter, ad yok.
- **Taraf sorusu:** Suç benzini unutanda mıydı, aceleye getirende mi?
- **Kaynak:** https://www.haberturk.com/turkiye-nin-otomobili-bir-devrim-hikyesi-2553284 · https://hurriyetdailynews.com/turkeys-first-national-car-turns-57-138413 · https://milliyet.com.tr/galeri/devrim-54-yasinda-2139397

### 52. Yalova, bir dal için yürütülen köşk (1930) · kör puan 16,1 · damar 1
- **Başlık:** 1930'da Yalova'da bir dal için yürütülen köşk
- **Replikler:** "O dalı kesmeyin, köşkü yürütün!" · "Bir dal için koca köşk mü?" · "Altına tramvay rayı döşeyin" · [kart: Üç gün sonra] · "Yıkıldı mı?" · "Hayır... Beş metre yürüdü!"
- **Hikâye:** 1930'da Yalova'da köşke dayanan çınarın dalını kesmek yerine köşk, altına ray döşenip yaklaşık beş metre kaydırılır. Köşk ve çınar bugün hâlâ yerindedir.
- **Gerçek mi:** Evet. 8-10 Ağustos 1930; temelin altına tramvay rayları döşendi, bina 4,80 metre kaydırıldı. Kurgu olan: ustabaşıyla bahçıvanın konuşması.
- **Fotoğraf:** 1) `Atatürk Yürüyen Köşk, Yalova, Türkiye.jpg` (CC BY-SA 4.0, vlyalcin; 3024x2800, köşk ve çınar yan yana, çok güçlü)
- **Dikkat:** Atatürk çizilmez, ağzına söz konmaz; replikte anılmaz, adı hikâye metninde geçer. Köşkün bugünkü işletmesiyle ilgili tartışmaya girme. "Dal çatıyı deliyordu" gibi ayrıntı ekleme.
- **Taraf sorusu:** Sen dalı mı keserdin, köşkü mü yürütürdün?
- **Kaynak:** https://ataturkansiklopedisi.gov.tr/bilgi/yalova-ataturk-kosku/?pdf=3267 · https://www.cumhuriyet.com.tr/haber/ataturkun-yuruyen-koskundeki-400-yillik-cinar-bakima-alindi-1108781 · https://hurriyetdailynews.com/walking-mansion-now-open-to-visitors-52898

### 53. Osmanlı dağlarında doğum yapan rehine (1902) · kör puan 15,8 · damar 2
- **Başlık:** 1902'de haydutların kaçırdığı rehine doğum yapınca
- **Replikler:** "Reis, kaçırdığımız kadın doğuruyor!" · "Dağın başında mı?!" · "Ağlarsa askerler yerimizi bulur" · [kart: Gece yarısı] · "Reis nereye kayboldu?" · "İçeride... Bebeği kucağında uyutuyor"
- **Hikâye:** 1902 başında Osmanlı topraklarında, fidye için kaçırılan iki kadından biri dağda doğum yapar. Gece uyanan anne, bebeği haydutların reisinin kucağında, ateşin başında uyurken bulur.
- **Gerçek mi:** Evet, annenin kendi yazısı var (McClure's dergisi, Ağustos 1902, "Born Among Brigands"): "The chief sat near the fire ... Baby was sweetly resting in this man's strong arms"; bebek 4 Ocak 1902 gecesi doğmuş; haydutlar tek tek içeri girip elini sıkmış, kutlamış. Eylül 1901'de kaçırıldılar, 14 bin altın lira fidye ödendi, Şubat 1902'de bebekle birlikte bırakıldılar (gün kaynaklarda 2 ve 23 Şubat diye ayrışıyor: gün yazma). Kurgu olan: haydutların kendi arasındaki sözler.
- **Fotoğraf:** 1) **anne ve dağda doğan bebeği**, esaret günlerinden: [`docs/hazir_gorsel/1902_rehine_anne_bebek.jpg`](hazir_gorsel/KAYNAK.md) (kamu malı, McClure's 1902; 686x1298, dikey, çok güçlü) · 2) `Miss stoun case.jpg` (kamu malı, 1902 kartpostalı: ormanda iki rehine) · 3) `Katerina Tsilka.jpg` (kamu malı, 800x948)
- **Dikkat:** Yalnız "haydutlar" de: örgütün ve halkların adı siyasi kavga çıkarır. Yer bugün Türkiye'de değil, başlığa "Osmanlı" yazılabilir. Haydutları kahraman yapma, kadın günlerce ölüm korkusu yaşadı.
- **Taraf sorusu:** Bebeğe iyi davranması, kaçırmasını affettirir mi?
- **Kaynak:** https://archive.org/details/sim_new-mcclures-magazine_1902-08_19_4 · https://en.wikipedia.org/wiki/Miss_Stone_Affair · https://www.americanheritage.com/node/54371?issue=54359

### 54. Çanakkale, düşmanın uzattığı sigara (1915) · kör puan 16,6 · damar 4
- **Başlık:** 1915 Çanakkale: düşmanın sigara ikram ettiği gün
- **Replikler:** "Düşman bana sigara uzatıyor!" · "Alma, tuzaktır!" · "Bugün ateş yok, ölüleri gömüyoruz" · [kart: Dokuz saat sonra] · "Ateşkes bitti, nişan al!" · "Ona mı?.. Sigarası hâlâ ağzımda"
- **Hikâye:** 24 Mayıs 1915'te Çanakkale'de iki taraf ölülerini gömmek için dokuz saatlik ateşkes yapar, karşı karşıya gelenler birbirine sigara verir. Ateşkes bitince savaş yeniden başlar.
- **Gerçek mi:** Evet. Sabah 07.30'dan 16.30'a; subaylar sigara ve çikolata değiş tokuş etti, çoğu işaretle anlaştı. Ateşkes bitince çatışma sürdü. Kurgu olan: konuşan iki asker, son söz.
- **Fotoğraf:** 1) `C041680003h (22112358312).jpg` (bilinen kısıtlama yok, State Library NSW; **o gün** çekilmiş, mezar kazanlar; çift kare, tekine kırp) · 2) Arıburnu'nun bugünkü hâli
- **Dikkat:** Aynı günün öteki karelerinde cesetler görünüyor, **kullanma** (`C041680002h`, `C041680004h`, "Graphic Content" yazanlar). Kaynaşma havası yok: resmî, hüzünlü bir ara. Sigara yakın plan gösterilmez.
- **Taraf sorusu:** Sen o sigarayı alır mıydın?
- **Kaynak:** https://www.anzacmemorial.nsw.gov.au/24-may-truce-gallipoli · https://nzhistory.govt.nz/media/photo/gallipoli-armistice

### 55. İzmir'den Amerika çölüne giden develer (1856) · kör puan 15,8 · damar 1
- **Başlık:** 1856'da İzmir'den Amerika çölüne götürülen develer
- **Replikler:** "Şerif, çölde canavar gördüm!" · "Nasıl bir şey?" · "Kambur, kocaman, tükürüyor!" · "Deve o... Ordu getirmişti" · "Nereden getirmişti?" · "İzmir'den... Gemiyle"
- **Hikâye:** 1856'da Amerikan ordusu, çölde yük taşısınlar diye İzmir'den gemiyle deve götürür. Deneme yarım kalır, develerin bir kısmı çöle bırakılır; yıllarca onları görenler korkuyla anlatır.
- **Gerçek mi:** Evet. İlk gemi Şubat 1856'da İzmir'den 33 deveyle yola çıktı, 29 Nisan'da Teksas'a vardı; ikinci seferde 41 deve daha alındı. Başıboş develer 1890'lara dek tek tük görüldü. Kurgu olan: şerifle konuşma.
- **Fotoğraf:** 1) `Heap - Embarkation of Camels.png` (kamu malı, 1857; devenin gemiye zorla bindirilişi) · 2) `US Camel Corp 1 (cropped).jpg` (kamu malı; birliğin bilinen tek fotoğrafı, deveye kırp) · 3) `Gertrudis Serna & Hadji Ali.jpg` (kamu malı; gelen deve bakıcısı ve eşi)
- **Dikkat:** Sırtında iskelet taşıyan "Kızıl Hayalet" **efsanedir, kullanma**. Bütün develer İzmir'den değil (Mısır ve Tunus'tan da alındı): "İzmir'den aldıkları develer" de.
- **Taraf sorusu:** Develeri çöle bırakmak doğru muydu?
- **Kaynak:** https://www.smithsonianmag.com/history/whatever-happened-wild-camels-american-west-180956176/ · https://archive.aramcoworld.com/issue/200203/camels.west.htm · https://www.nps.gov/parkhistory/online_books/region_111/vol2-3f.htm

### 56. İstanbul, burnu kesilen imparatorun dönüşü (705) · kör puan 15,8 · damar 5
- **Başlık:** Burnu kesilen imparator İstanbul'a su yolundan girdi (705)
- **Replikler:** "İmparatorun burnunu kesin, dönemesin!" · [kart: On yıl sonra] · "Efendim, surların önünde burunsuz biri var" · "Kapılar kilitli, giremez" · "Su kanalından girmiş..." · "Tahtınızı... Geri almaya gelmiş"
- **Hikâye:** 695'te devrilen imparatorun burnu kesilip sürgüne yollanır: kusurlu biri tahta çıkamaz. 705'te geri döner, surların altındaki kullanılmayan su kanalından şehre girip tahtını geri alır.
- **Gerçek mi:** Evet, dönem vakayinameleri (Theophanes, Nikephoros). Surların önünde üç gün sonuçsuz kaldı, birkaç adamıyla su kanalından savaşmadan girdi. 711'de yeniden devrildi. Kurgu olan: muhafızla konuşma.
- **Fotoğraf:** 1) `Mutilation of Justinian II - Giovanni Boccaccio, translated by Laurent de Premierfait (cropped).jpg` (kamu malı, yak. 1480 minyatür; 448x510, tahtta burun kesme, kan yok) · 2) `Valens Aqueduct Istanbul.jpg` (CC BY-SA 2.0, Salim Virji; 2304x3072)
- **Dikkat:** Minyatür sonradan yapılmış hayalî resim. Girişin bu kemerden olduğu kesin değil: "surların altındaki su kanalı" de. Kesme anı gösterilmez, yara yakın plan olmaz.
- **Taraf sorusu:** Sen olsan geri döner miydin, sürgünde mi kalırdın?
- **Kaynak:** https://en.wikipedia.org/wiki/Justinian_II · https://www.universalis.fr/encyclopedie/justinien-ii-rhinotmete/

### 57. İstanbul, dünyanın bittiği sanılan gece (1910) · kör puan 15,1 · damar 3
- **Başlık:** 1910'da İstanbul'da dünyanın bittiği sanılan gece
- **Replikler:** "Yıldız dünyaya çarptı!" · "Dükkânı kapat, eve koş!" · "Hakkını helal et komşu" · "Helal... Borcunu da sildim" · [kart: Sabah olunca] · "Fırtınaymış, dünya duruyor" · "Borcun da... Duruyor"
- **Hikâye:** 18 Mayıs 1910'da Halley kuyruklu yıldızı geçerken İstanbul'da fırtına çıkar. Halk yıldızın dünyaya çarptığını sanıp dükkânları kapatır, helalleşir.
- **Gerçek mi:** Evet, dönem gazeteleri yazdı (Yeni Gazete 19 Mayıs 1910; The Times 20 ve 25 Mayıs): çığlıklar, kapanan dükkânlar, vedalaşmalar, damlarda yıldızı izleyenler. Kurgu olan: borç şakası.
- **Fotoğraf:** 1) `Halley's Comet - May 29 1910.jpg` (kamu malı, E. E. Barnard; 908x688, **o yıldızın** 1910'daki fotoğrafı) · 2) 1910 dolayı İstanbul çarşısı
- **Dikkat:** Makalede intihar ve Mersin'de ölenler de geçiyor, **anma**. "Herkes gaz maskesi taktı" İstanbul için belgesiz. Dindarlıkla alay yok.
- **Taraf sorusu:** Dünya yarın bitiyor deseler, borcunu siler miydin?
- **Kaynak:** https://dergipark.org.tr/tr/download/article-file/5072971 (Fettahoğlu 2025, gazete alıntılarıyla) · Yeni Gazete 19.5.1910 ve The Times 20.5.1910 (makalede künyesi var)

### 58. Burdur, tarladan çıkan 25 milyon dolarlık heykel · kör puan 14,9 · damar 2
- **Başlık:** Burdur'da tarladan çıkan 25 milyon dolarlık heykel
- **Replikler:** "Tarladan imparator çıktı, saklayın!" · "Devlete haber verelim" · "Olmaz, gece satıyoruz" · [kart: Altmış yıl sonra] · "Heykeliniz ünlü bir müzede" · "Ne kadar ediyormuş?" · "Yirmi beş milyon... Dolar"
- **Hikâye:** 1960'larda Burdur'un bir köyünde tarladan çıkan bronz imparator heykelleri gizlice satılır. Biri New York'taki ünlü bir müzede sergilenir; 25 milyon dolar değer biçilen heykel 2023'te Türkiye'ye döner.
- **Gerçek mi:** Evet, savcılık soruşturması ve müze kayıtları var. Gövde New York'tan 2023'te, ona ait olduğu düşünülen baş Kopenhag'dan sonra döndü. Kazanlardan ikisi 70'li yaşlarında gelip heykele baktı, çok pişmandılar. Kurgu olan: tarladaki konuşma, haberi getiren kişi.
- **Fotoğraf:** 1) `Bronze head of Septimius Severus, from Asia Minor, c. 195-211 AD, Ny Carlsberg Glyptotek, Copenhagen (13648215765).jpg` (CC BY-SA 2.0, Carole Raddato; 3034x4750, geri dönen **baş**) · 2) `Antica roma, imperatore-filosofo, forse marco aurelio, 180-200 dc ca. 01.jpg` (CC BY 3.0, Sailko; aynı yerden kaçırılıp 2025'te dönen başka heykel) · 3) `Boubon - panoramio.jpg` (CC BY-SA 3.0, kursadturkeli; boş kaideler)
- **Dikkat:** Köylülerden yaşayanlar var: ad, köy adı, "hırsız" yok. 25 milyon **gövdenin** değeri, fotoğraftaki başın değil. Başın o gövdeye ait olduğunu müze kesin saymıyordu: "ona ait olduğu düşünülen" de. Müze adı replikte geçmez.
- **Taraf sorusu:** Tarlandan böyle bir heykel çıksa haber verir miydin?
- **Kaynak:** https://artdaily.com/news/163686/Tracing-treasures-of-ancient-Rome-to-a-village-that-looted-its-own-heritage · https://en.wikipedia.org/wiki/Bubon_sculpture_of_Septimius_Severus · https://www.hurriyetdailynews.com/new-digs-breathe-life-into-2-800-year-old-boubon-city-230260

### 59. Şanlıurfa, inşaattan çıkan 11 bin yıllık adam (1993) · kör puan 14,8 · damar 1
- **Başlık:** Urfa'da 1993'te inşaattan çıkan 11 bin yıllık adam
- **Replikler:** "Çukurda bir adam bize bakıyor!" · "Düştüyse yardım edin, çıkarın!" · "Çıkaramayız... Taştan bu" · "Kaç yıllık?" · "On bir bin... Gözleri hâlâ parlıyor"
- **Hikâye:** 1993'te Şanlıurfa'da Balıklıgöl yakınındaki inşaat çalışmasında gerçek boyda bir insan heykeli bulunur. Gözleri siyah volkan camındandır; bilinen en eski insan boyu heykellerden biridir.
- **Gerçek mi:** Evet (Şanlıurfa Müzesi): kireçtaşı, yaklaşık 1,80 metre, gözleri obsidyen, parçalar hâlinde bulundu. Kurgu olan: işçilerin konuşması, adam sanılması.
- **Fotoğraf:** 1) `Urfa man portrait.jpg` (CC BY-SA 4.0, Cobija; 1741x2132, yüz ve gövde üstü, çok güçlü) · 2) `Urfa Adamı.jpg` (CC BY-SA 4.0, Cobija; 3858x5182; göğüs üstüne kırp)
- **Dikkat:** Heykelin alt yarısı kadraja **girmez**. "Dünyanın en eski heykeli" değil. "Göbeklitepe'de bulundu" yanlış. Temel kazısı mı yol çalışması mı belli değil: "inşaat çalışması" de.
- **Taraf sorusu:** Çukurda onu sen görsen işi durdurur muydun?
- **Kaynak:** https://www.livescience.com/archaeology/urfa-man-an-11-500-year-old-life-size-statue-of-a-man-holding-his-penis · https://www.anatolianarchaeology.net/urfa-man-the-first-life-size-sculpture-in-human-history/

### 60. Çanakkale, kendi kendine ateş eden tüfekler (1915) · kör puan 16,1 · damar 4
- **Başlık:** 1915 Çanakkale: kendi kendine ateş eden tüfekler
- **Replikler:** "Boş siper bize ateş ediyor!" · "Tetiği kim çekiyor?" · "Kimse... Su kutusu bağlamışlar" · "Kutu dolunca tetik çekiliyor" · "Düşman gitmiş... Hepsi, bir gecede"
- **Hikâye:** Aralık 1915'te Çanakkale'de düşman askerleri gece gizlice çekilirken, kutuya su doldukça tetiği çekilen tüfekler bırakır. Boş siperden ateş sürer, yaklaşık 80 bin kişi fark edilmeden gider.
- **Gerçek mi:** Evet; düzeneğin dönem fotoğrafı var. Üstteki kutudan alttakine su damlıyor, ağırlaşan kutu tetiği çekiyor. Çekilme 19-20 Aralık gecesi bitti. Kurgu olan: siperdekilerin düzeneği bulduğu an.
- **Fotoğraf:** 1) **düzeneğin kendisi**: [`docs/hazir_gorsel/1915_damlali_tufek_G01291.jpg`](hazir_gorsel/KAYNAK.md) (kamu malı, C. E. W. Bean, 17 Aralık 1915; 640x435, `kirp: false`) · 2) `Periscope rifle Gallipoli 1915.jpg` (kamu malı, 3306x3298)
- **Dikkat:** Her tüfek **bir kez** ateş eder, "durmadan ateş etti" deme: çok tüfek vardı. Türk askeriyle alay yok; "kandırıldık" gibi söz ekleme. Zafer ya da yenilgi dili yok.
- **Taraf sorusu:** Sen boş siperi fark eder miydin?
- **Kaynak:** https://www.awm.gov.au/collection/G01291 · https://awm.gov.au/encyclopedia/gallipoli/drip_rifle · https://nzhistory.govt.nz/media/photo/drip-rifle-gallipoli

### 61. Konya Ereğlisi, babasının çadırına giren şehzade (1553) · kör puan 15,8 · damar 5
- **Başlık:** Konya 1553: babasının çadırına giren şehzade
- **Replikler:** "Şehzadem, babanız sizi öldürtecek!" · "Babam bana kıymaz" · [kart: Çadırın içinde] · "Babam nerede, siz kimsiniz?" · "Neden cevap vermiyorsunuz?" · "Veremezler... Hepsi dilsiz cellat"
- **Hikâye:** 1553'te Konya Ereğlisi yakınında padişah, tahta göz diktiği söylenen oğlunu ordugâha çağırır. Şehzade uyarılara aldırmayıp babasının çadırına girer; içeride onu cellatlar karşılar.
- **Gerçek mi:** Evet (TDV): uyarıldı, kılıcını ve hançerini teslim edip çadıra girdi, içeride dilsiz cellatlar üstüne atıldı. Kurgu olan: uyaran adamla konuşma; son sözü söyleyen ses.
- **Fotoğraf:** 1) `Bursa Şehzade Mustafa Türbesi 5970.jpg` (CC BY-SA 4.0, Dosseman; 3008x2000, kavuklu sanduka, çini duvar) · 2) `Bursa Şehzade Mustafa Türbesi 7989.jpg` (CC BY-SA 4.0, çiniler)
- **Dikkat:** Dizilerden bilinen konu: dizi sahnesi, saray dedikodusu ve suçlama (kim kışkırttı) yok. Öldürme gösterilmez. "Dilsiz" sözü alay gibi durmasın. Padişah çizilmez.
- **Taraf sorusu:** Uyarıldığı hâlde girmesi güven miydi, çaresizlik mi? · **Kardeşi:** kapıyı cellat sanıp açmayan şehzade (4,1 kat)
- **Kaynak:** https://islamansiklopedisi.org.tr/mustafa-celebi · https://islamansiklopedisi.org.tr/suleyman-i · https://islamansiklopedisi.org.tr/dilsiz

### 62. Ankara, elçiyi soyan uşağa ödenen sahte para (1944) · kör puan 14,4 · damar 2
- **Başlık:** 1944 Ankara: elçiyi soyan uşağa ödenen sahte para
- **Replikler:** "Uşağım ama elçinin kasasını açıyorum" · "Para mı çalıyorsun?" · "Savaş sırlarını... Düşmanına satıyorum" · [kart: Savaş bitince] · "Beyefendi, size ödenen paralar sahte" · "Ne... Hepsi mi?"
- **Hikâye:** 1943-44'te Ankara'da bir elçinin uşağı, gizli belgelerin fotoğrafını çekip karşı tarafa yaklaşık 300 bin sterline satar. Savaştan sonra paraların çoğunun sahte olduğu ortaya çıkar.
- **Gerçek mi:** Evet. Elçi banyodayken anahtarlarını balmumuna bastı, belgeleri lambanın altında fotoğrafladı. Aldığı paranın çoğu toplama kampında basılan sahte sterlindi. Kurgu olan: konuştuğu kişi.
- **Fotoğraf:** 1) `Forged British Bank Note from Operation Bernhard - www.joyofmuseums.com - International Spy Museum.jpg` (CC BY-SA 4.0, Joyofmuseums; 2009x1244, o sahte sterlinlerden) · 2) `5£ Bernhard forgery with watermark.jpg` (kamu malı, 1523x1914)
- **Dikkat:** "Çoğu sahte" (hepsi değil). Ülkeler "elçi" ve "karşı taraf" diye geçer. Toplama kampı ayrıntısı şakaya karışmaz.
- **Taraf sorusu:** Sahte parayla ödenen casus mağdur sayılır mı?
- **Kaynak:** https://warfarehistorynetwork.com/article/wwii-nazi-spies-cicero/ · https://www.cia.gov/resources/csi/static/Footnote-to-Cicero.pdf · https://www.bankofengland.co.uk/museum/online-collections/blog/operation-bernhard

### 63. İzmir Bergama, kireç diye yakılan heykeller (1865) · kör puan 14,4 · damar 1
- **Başlık:** Bergama'da kireç diye yakılan heykeller (1865)
- **Replikler:** "Mermer heykelleri fırına atıyorlar!" · "Pişirip ne yapacaklar?" · "Kireç... Torbayla satıyorlar" · "Kalanını ülkeme götüreyim, izin verin" · [kart: Yıllar sonra] · "Heykeller nerede şimdi?" · "Berlin'de... Bize temeli kaldı"
- **Hikâye:** 1860'larda Bergama'da antik mermerler kırılıp kireç ocağında yakılır. Bunu gören yabancı bir yol mühendisi sonra kazı izni alır, dev sunağın kabartmaları gemilerle Berlin'e taşınır.
- **Gerçek mi:** Evet. Mühendis 1864-65'te kireç ocaklarını gördü; kazı 1878'de başladı, kabartmalar izinle Berlin'e gitti. Kurgu olan: ocak başındaki konuşma.
- **Fotoğraf:** 1) `Fundament des Pergamonaltars um 1879.jpg` (kamu malı, 2047x1445; **geride kalan temel**) · 2) `Berlin - Pergamonmuseum - Altar 01.jpg` (CC BY-SA 3.0, Lestat; 4483x1367, müzedeki sunak)
- **Dikkat:** Sunağın kabartmalarının yakıldığı kanıtlı değil: "antik mermerler" de. Kazı ve taşıma izinliydi: "çaldılar" deme. Ülke kavgası açma.
- **Taraf sorusu:** Götürülmeseydi kurtulur muydu?
- **Kaynak:** https://digi.ub.uni-heidelberg.de/diglit/harrison1902/0321/text_ocr · https://wissenschaft.de/artikel/comic-in-marmor

### 64. İstanbul, Kız Kulesi'ndeki siyanür · kör puan 14,3 · damar 3
- **Başlık:** Kız Kulesi'nin siyanür deposu olduğu yıllar
- **Replikler:** "Kız Kulesi'ne çıkmak yasak!" · "Neden, prenses mi yatıyor?" · "Hayır, içi siyanür dolu" · "Şehrin ortasında mı?!" · "Yanından her gün vapur geçiyor..."
- **Hikâye:** İstanbul'da Kız Kulesi bir dönem siyanür deposu olarak kullanılır. 1992'de belediye meclisinin kararıyla zehir Tuzla'ya taşınır.
- **Gerçek mi:** Evet: akademik makale (1992 kararı, Tuzla) ve Kültür Bakanı'nın 2021'deki sözü ("kısa bir dönem siyanür deposu"). Kurgu olan: konuşan iki kişi.
- **Fotoğraf:** 1) `Bosphorus Maidens Tower (7697727118).jpg` (CC BY-SA 2.0, michael clarke stuff; 3131x2256, denizin ortasında kule, kuleye kırp) · 2) `Maiden's Tower (Istanbul) (cropped).jpg` (kamu malı, Ali Sami, 1900; 1102x797)
- **Dikkat:** Ne zaman başladığı, kaç ton olduğu, ne için kullanıldığı **belgesiz**: "tonlarca", "gemi ilaçlama" deme. Yılan efsanesi anlatılmaz. Belediye ve parti adı yok.
- **Taraf sorusu:** Bugün bilseydin yanından geçen vapura biner miydin?
- **Kaynak:** https://dergipark.org.tr/en/download/article-file/161904 · https://www.birgun.net/haber/kiz-kulesi-nde-restorasyon-calismalari-basladi-357551

### 65. Çanakkale, parola soran zırhlı (1915) · kör puan 15,1 · damar 4
- **Başlık:** 1915 Çanakkale: parolayı bilmeden batırılan zırhlı
- **Replikler:** "Düşman zırhlısı parolayı soruyor!" · "Bilmiyoruz ki, yandık!" · "Sen de ona parola sor" · "Şaşırdılar, cevap arıyorlar!" · "Torpidoları bırak!" · "Koca zırhlı... Battı bile"
- **Hikâye:** 13 Mayıs 1915 gecesi Çanakkale'de bir Türk savaş gemisi, kendisine ışıkla parola soran zırhlıya aynı soruyu geri sorar. Nöbetçiler şaşırırken üç torpido atılır, zırhlı birkaç dakikada batar.
- **Gerçek mi:** Evet (arşiv belgeli makale): fenerle parola soruldu, "aynı işaretle cevap verin" denildi, karşı taraf şaşırdı, 300 metreden üç torpido isabet etti. 700 kişilik mürettebattan 570'i öldü. Kurgu olan: köprüdeki sözler.
- **Fotoğraf:** 1) `HMS Goliath during the First World War IWM Q21299.jpg` (kamu malı, 3508x2646; **o zırhlı**) · 2) `MuavenetiMilliye.jpg` (kamu malı, 545x382; batıran gemi, küçük)
- **Dikkat:** 570 ölü: sevinç, alay, zafer çığlığı yok. "Geri sor" emrini kimin verdiği tartışmalı (Alman subay, Türk kaptan): "komutan" de, girme. Gemi adı replikte yok.
- **Taraf sorusu:** O an senin aklına ne gelirdi?
- **Kaynak:** https://dergipark.org.tr/tr/download/article-file/1033414 · https://en.wikipedia.org/wiki/HMS_Goliath_(1898)

### 66. İstanbul, açıldığı gün sallanan köprü (1973) · kör puan 14,3 · damar 3
- **Başlık:** 1973'te açıldığı gün sallanan Boğaz Köprüsü
- **Replikler:** "Boğaz Köprüsü sallanıyor, koşun!" · "Daha bugün açıldı!" · "Üstünde on binlerce kişi var" · "Hep birlikte yürüyünce sallanıyor" · "Durdurun... Köprüyü hemen kapatın!"
- **Hikâye:** 30 Ekim 1973'te İstanbul'da Boğaz Köprüsü açılınca on binlerce kişi yürüyerek geçer. Köprü sallanmaya başlar, kalabalık korkup koşar; köprü planlanandan yaklaşık üç saat önce kapatılır.
- **Gerçek mi:** Evet: 17.00 yerine 14.10'da kapatıldı; "salıncak gibi sallandı" (Milliyet). Kurgu olan: konuşanlar.
- **Fotoğraf:** 1) `The first Bosphorus Bridge (1973) in Istanbul.jpg` (CC BY-SA 4.0, Huseyinakbas63; 7203x5504, bugünkü hâli). Açılış gününün serbest fotoğrafı bulunamadı; bulunursa öne al
- **Dikkat:** "Yıkılıyordu" deme: asma köprü sallanır, hasar yok. Sonraki yaya yasağının nedeni başka ve ağır, **anma**. Köprünün bugünkü adı ve 2016 konu dışı.
- **Taraf sorusu:** Sen o gün koşar mıydın, durur muydun?
- **Kaynak:** https://www.milliyet.com.tr/gundem/bogaz-koprusu-nde-40-yas-heyecani-1492369 · https://mimdap.org/haberler/37-yyl-once-de-boyle-sallandy/ · https://www.sozcu.com.tr/hayatim/yasam-haberleri/inci-gerdanlik-47-yasinda/

### 67. İstanbul, aslanıyla gezen paşa (1786) · kör puan 14,3 · damar 1
- **Başlık:** 1786'da İstanbul'da aslanıyla gezen paşa
- **Replikler:** "Sokakta bir aslan geziyor!" · "Kaçın, kafesten çıkmış!" · "Kaçmamış, sahibiyle yürüyor" · "Aslanla gezen deli kim?" · "Şşt... Donanmanın paşası"
- **Hikâye:** 1780'lerde İstanbul'da donanmanın başındaki paşa, gezintiye evcil aslanıyla çıkar. Yabancı ressamlar onu aslanıyla birlikte çizer.
- **Gerçek mi:** Evet: 1798 tarihli gravürün yazısı paşanın gezintiye evcil aslanıyla çıktığını söyler (Harvard Sanat Müzeleri); başka bir seyyahın kitabında da yanında aslan yatar. Kurgu olan: sokaktaki iki kişi.
- **Fotoğraf:** 1) `Hassan Pacha Sultan Pacha - Choiseul-gouffier Gabriel Florent Auguste De - 1822.jpg` (kamu malı, 960x1500; paşa ve aslanı) · 2) `İstanbul - Kasımpaşa, Beyoğlu - Mart 2013 r5.JPG` (CC BY-SA 3.0, VikiPicture; aslanlı heykel, kırp)
- **Dikkat:** Tasma, saldırı, divanda kaçışan vezirler **belgesiz**. Hayvanı eziyet içinde gösterme, özendirme.
- **Taraf sorusu:** Komşunun evcil aslanı olsa taşınır mıydın? · **Kardeşi:** güvenlik kamerasındaki aslan (5,6 kat)
- **Kaynak:** https://harvardartmuseums.org/collections/object/197036 · https://www.lacivertdergi.com/gundem/makaleler/2018/04/14/aslanla-gezen-bir-osmanli-cezayirli-hasan-pasa

### 68. Çerkezköy, yol parası veren haydutlar (1891) · kör puan 14,1 · damar 2
- **Başlık:** 1891'de Çerkezköy'de treni soyan haydutlar
- **Replikler:** "Treni haydutlar durdurdu!" · "Zenginler insin, rehinsiniz!" · [kart: Fidye ödenince] · "Serbestsiniz, gidin" · "Bu altınlar ne?" · "Yol paranız... Yolda aç kalmayın"
- **Hikâye:** 31 Mayıs 1891 gecesi haydutlar Çerkezköy yakınında rayları söküp Avrupa trenini durdurur, zengin yolcuları dağa kaldırır. Fidyeyi alınca rehinelerle öpüşüp vedalaşır, ellerine yol parası verirler.
- **Gerçek mi:** Evet; yol parası (kişi başı beş lira) ve vedalaşma arşivli makalede. Baskın dönem dergisinde de var (Spectator, 6 Haziran 1891). Kurgu olan: konuşmalar, "yolda aç kalmayın".
- **Fotoğraf:** 1) **esirler haydut kampında**, gece ateş başında, 1891 gravürü: [`docs/hazir_gorsel/1891_haydut_kampi.jpg`](hazir_gorsel/KAYNAK.md) (kamu malı, 863x599) · 2) Çerkezköy ya da Sinekli istasyonu
- **Dikkat:** Yaralanan bir demiryolcu sonradan öldü: haydutu sevimli yapma. Kimlik ve millet vurgusu yok. Rehine sayısı kaynaklarda değişiyor, sayı verme.
- **Taraf sorusu:** O parayı alır mıydın, yüzlerine mi atardın?
- **Kaynak:** https://dergipark.org.tr/tr/download/article-file/681809 · https://archive.spectator.co.uk/article/6th-june-1891/3/there-has-been---an-outburst-of-brigandage-near-co

### 69. Bodrum, altın taçlı kadın (1989) · kör puan 13,8 · damar 1
- **Başlık:** Bodrum'da 1989'da bulunan altın taçlı kadın
- **Replikler:** "Mezarda altın taçlı bir kadın!" · "Adı ne, kimmiş?" · "Hiçbir yerde yazmıyor" · "Kafatası sağlam, yüzünü yapalım" · [kart: Aylar sonra] · "2300 yıl sonra... Bize bakıyor"
- **Hikâye:** 1989'da Bodrum'da, içinde altın taçlı bir kadının iskeleti olan soyulmamış bir lahit bulunur. Uzmanlar kafatasından kadının yüzünü yeniden yapar.
- **Gerçek mi:** Evet (Bodrum Sualtı Arkeoloji Müzesi): MÖ 4. yüzyıl, altın taç ve takılar, birden çok doğum yapmış bir kadın; yüz canlandırması İngiltere'de yapıldı. Kurgu olan: konuşanlar.
- **Fotoğraf:** 1) `Bodrum Museum Carian Princess 3656.jpg` (CC BY-SA 4.0, Dosseman; 4928x3280, nişteki canlandırma; heykele **dikey kırp**)
- **Dikkat:** "Prenses" ve "Kraliçe Ada" kanıtsız: "altın taçlı kadın" de. Kazı mı inşaat mı belli değil: "kazıda" de. Kemik yakın plan yok.
- **Taraf sorusu:** Mezarından çıkarılıp müzeye konması doğru mu?
- **Kaynak:** https://www.dailysabah.com/life/history/visitors-flock-to-see-carian-princess-tomb-golden-artifacts-at-newly-renovated-bodrum-castle · https://www.hurriyetdailynews.com/carian-princess-tomb-gold-jewelry-in-her-new-hall-157696

### 70. Ordu, kendi gemisini batıran tayfa (1921) · kör puan 14,4 · damar 4
- **Başlık:** 1921'de Ordu'da kendi gemisini batıran tayfa
- **Replikler:** "Kendi gemimizi batırın!" · "Kaptan, delirdin mi?" · "Düşman geliyor, batık sansın" · [kart: Düşman gidince] · "Koca gemi dipte kaldı!" · "Suyunu boşaltın... Yola devam!"
- **Hikâye:** 1921'de Ordu'da cephane taşıyan küçük bir gemi, düşman savaş gemileri yaklaşınca yükü boşaltılıp kendi tayfasınca batırılır. Düşman gidince yüzdürülür ve yola devam eder.
- **Gerçek mi:** Evet (Rüsumat No. 4). Günü ve kararı kimin verdiği kaynaklarda değişiyor. Gemi aynı yıl başka bir olayda Eynesil açığında battı. Kurgu olan: konuşmalar.
- **Fotoğraf:** 1) `Rüsumat No. 4 tam gemi modeli.JPG` (CC0, Cobija; 3096x2292, bacasında "4" yazan maket) · 2) Ordu kıyısı. Üretimden önce geminin dönem fotoğrafını bir kez daha ara
- **Dikkat:** "Dünyada tek" iddiası belediye sözü, kullanma. Millet adı ve hakaret yok. Halkın cephaneyi taşıdığını hikâye metninde yaz.
- **Taraf sorusu:** Sen kaptan olsan batırır mıydın?
- **Kaynak:** https://www.haberturk.com/ordu-haberleri/38897972-orduda-kahramanlik-destani-rusumat-no-4-anma-etkinligi-duzenlendi · https://www.turkiyetoday.com/culture/remnants-of-heroic-ottoman-vessel-rusumat-4-from-turkish-war-of-independence-times-discovered-30857 · https://en.wikipedia.org/wiki/R%C3%BCsumat_No_4

### 71. İstanbul, kendi uçağını trenle götüren pilot (1930) · kör puan 13,4 · damar 1
- **Başlık:** İstanbul 1930: kendi uçağını trenle götüren pilot
- **Replikler:** "Kendi yaptığım uçağı uçurmam yasak!" · "Neden, uçmuyor mu?" · "Uçuyor... Bakacak uzman yokmuş" · "Ne yapacaksın peki?" · [kart: Aylar sonra] · "Trenle götürdüm... Uçarak döndüm!"
- **Hikâye:** 1930'da İstanbul'da bir pilot, kendi yaptığı uçağa uçuş izni alamaz: inceleyecek uzman yoktur. Uçağı söküp trenle Prag'a gönderir, belgesini orada alır, uçarak döner.
- **Gerçek mi:** Evet: uçak Şubat 1931'de trenle gitti, 23 Nisan'da belge alındı, 5 Mayıs'ta uçarak döndü. Kurgu olan: konuştuğu kişi.
- **Fotoğraf:** 1) `Milliyet 1930 eylul 29 Vecihi Hurkus (Vecihi XIV).jpg` (kamu malı, 1344x1021; **o uçak**, gazeteden) · 2) `Vecihi K-VI.png` (kamu malı, 2273x1398; önceki uçağı, çok net)
- **Dikkat:** Torunları yaşıyor. "Hapse atıldı" deme, bu olayla ilgisi yok. Devleti suçlayan dil yok. Uçağı kaçırmadı, izinle gönderdi.
- **Taraf sorusu:** İzin vermeyen memur haklı mıydı?
- **Kaynak:** https://www.haberturk.com/vecihi-hurkus-969977 · https://en.wikipedia.org/wiki/Vecihi_H%C3%BCrku%C5%9F

### 72. Efes, kafatasında üç delik · kör puan 13,4 · damar 1
- **Başlık:** Efes'te üç delikli kafatası: gladyatörler ne yiyordu?
- **Replikler:** "Bu kafatasında üç delik var!" · "Kurşun mu?" · "Gladyatör mızrağı... 1800 yıllık" · "Kemiğinden ne yediği de belli" · "Et mi?" · "Hayır... Arpayla fasulye"
- **Hikâye:** 1993'te Efes'te bir gladyatör mezarlığı bulunur. Bir kafatasındaki üç delik üç dişli mızraktandır; kemik incelemesi gladyatörlerin çoğunlukla tahıl ve bakliyat yediğini gösterir.
- **Gerçek mi:** Evet (Viyana Tıp Üniversitesi'nin kemik incelemesi, 2014'te yayımlandı). Mezarlıkta 60'tan fazla genç erkek var. Kurgu olan: konuşanlar.
- **Fotoğraf:** 1) `Relief depicting two gladiators fighting while a referee looks on, found in the gladiator graveyard at Ephesus, Ephesus Museum, Turkey (17277590191).jpg` (CC BY-SA 2.0, Carole Raddato; 4638x1884, **o mezarlıktan**) · 2) `Funerary carved relief of a Roman gladiator found at Ephesus, Ephesus Museum, Turkey (17070030647).jpg` (CC BY-SA 2.0, Carole Raddato; 3079x4829)
- **Dikkat:** Kafatası fotoğrafı gösterme. Yedikleri sıradan halktan çok farklı değildi: "yalnız onlar böyle yerdi" deme.
- **Taraf sorusu:** Sence arenada kas mı önemliydi, yağ mı?
- **Kaynak:** https://archive.archaeology.org/0811/abstracts/gladiator.html · https://pmc.ncbi.nlm.nih.gov/articles/PMC4198250

### 73. Ege, tahta toplu sahte savaş gemisi (1915) · kör puan 14,1 · damar 4
- **Başlık:** 1915 Çanakkale: batan gemide topa tutunan denizciler
- **Replikler:** "Gemi batıyor, şu topa tutun!" · "Delirdin mi, top dibe çeker!" · "Bu çekmez... Tahtadan" · "Biz savaş gemisi değil miyiz?" · "Yolcu gemisiyiz... Düşmanı kandırıyorduk"
- **Hikâye:** Mayıs 1915'te Ege'de bir yolcu gemisi, tahta toplarla savaş gemisi gibi gösterilir. Denizaltı onu gerçek sanıp vurur; denize düşenler yüzen tahta toplara tutunup adaya çıkar.
- **Gerçek mi:** Evet: gemi, kılık, batırılma ve toplara tutunanlar belgeli. Kurgu olan: konuşma.
- **Fotoğraf:** 1) `SS Merion (cropped).jpg` (kamu malı, yak. 1902 kartpostalı, **626x222 küçük**; yolcu gemisi hâli). Kılık değiştirmiş hâlinin serbest fotoğrafı aranmalı (İngiliz sahte savaş gemileri, 1914-15); bulunmazsa konuyu sonraya bırak
- **Dikkat:** Gemi çelikti, **tahta olan toplar ve üst yapı**. Boğaz'ın içinde değil Ege'de. 4 kişi öldü.
- **Taraf sorusu:** Sahte gemiyle kandırmak zekâ mı, tayfayı harcamak mı?
- **Kaynak:** https://en.wikipedia.org/wiki/SS_Merion · https://www.eaglespeak.us/2008/10/sunday-ship-history-churchills-dummy.html

### 4. Avanos, Özkonak yeraltı şehri (1972) · kör puan 14,3 · damar 1
- **Başlık:** 1972'de Avanos'ta tarlasına verdiği su kaybolan çiftçi
- **Replikler:** "Baba, toprak suyu yutuyor!" · "Fare deliğidir, kaz orayı" · "Kolum dibine yetişmiyor" · "Işık tut bakayım" · "Baba... Aşağıda şehir var!"
- **Hikâye:** 1972'de bir çiftçi, tarlasına verdiği suyun nereye kaybolduğunu ararken yeraltı şehrini bulur.
- **Gerçek mi:** Evet: 1972'de bir çiftçi, tarlasının suyunun nereye gittiğini ararken odaya ulaştı; yer bugün ziyarete açık. Kurgu olan: oğluyla konuşması.
- **Fotoğraf (24.12'de bakıldı):** 1) `Özkonak Underground City.jpg` (CC BY-SA 3.0, Bernard Gagnon: yuvarlak taş kapı ve oda, çok güçlü) · 2) `Özkonak - Untergrundstadt 4.jpg` (CC BY-SA 3.0; dikey 1200x1600, tünel ağzı; sağ üstteki mavi oku kırp) · arka plan `Avanos özkonak.jpg` (CC BY-SA 4.0, Efe2707; 4884x3000, koyunlu kaya vadisi, sol yarısı). `Untergrundstadt 1` ve `2` tabela, kullanma
- **Dikkat:** Bulan kişinin adı verilmez. "60 bin kişi" gibi sayılar tartışmalı, kullanma.
- **Taraf sorusu:** Sen o deliğe girer miydin, yoksa kapatır mıydın? · **Kardeşi:** Çatalhöyük'ün sekisi (3,8 kat)
- **Kaynak:** https://en.wikipedia.org/wiki/%C3%96zkonak_underground_city · https://showcaves.com/english/tr/subterranea/Ozkonak.html · https://www.atlasobscura.com/places/ozkonak-underground-city

### 9. Şanlıurfa, Karahantepe · kör puan 13,3 · damar 1 (26.12'de 13 ve 12, 29.12'de 13, 14, 12 ve 13; 30.12'de 13, 14, 13, 15, 14, 14, 14 ve 13; 31.12'de 13, 15, 13, 13, 13 ve 13; 01.01'de 10, 15, 11, 12, 13 ve 12; okuyucular sonu bilgi cümlesi buluyor)
- **Başlık:** Şanlıurfa'da duvardan çıkan 11 bin yıllık insan başı
- **Replikler:** "Usta, duvardan biri bakıyor!" · "Taştır, kazmaya devam et" · "Taşın burnu olur mu?" · "Fırçayı ver, yavaş..." · [kart: Günler sonra] · "On bir bin yıldır bizi izliyormuş..."
- **Hikâye:** Kazıda toprağın altından kayaya oyulmuş bir oda ve duvardan uzanan bir insan başı çıkar. Yaklaşık 11.000 yıllık, ne için yapıldığı bilinmiyor.
- **Gerçek mi:** Evet: kazıda kayaya oyulmuş odanın duvarından uzanan insan başı bulundu (2021'de duyuruldu). Kurgu olan: işçilerin konuşması.
- **Son kare:** yakın plan: `Carved head. Structure AB, Pillars Shrine with Porthole Window to AD and Carved Head, Karahantepe (Karahan Tepe), Turkey.jpg` (CC BY-SA 4.0, 737x847); büyük kare: aynı adın `Structure AB, …` ile başlayanı (3888x3888), başa kırp
- **Dikkat:** Odadaki sütunlar kadraja girmesin (biçimleri sorun çıkarır), sağ alttaki filigran da. "Tapınak" kesin değil; uzaylı, kayıp uygarlık yorumu yok. 2025'te bulunan insan yüzlü dikilitaşla karıştırma.
- **Taraf sorusu:** Sen kazıcı olsan kazmaya devam eder miydin? · **Kardeşi:** Çatalhöyük'ün sekisi (3,8 kat)
- **Kaynak:** https://tastepeler.org/en/settlements/karahantepe · https://archaeology.org/news/2021/10/21/211022-turkey-karahan-tepe-pillars/

### Önce düzeltilecekler: gerçek olay, fotoğrafı hazır; sözleri (Sinop'ta sonu) yeniden yazılıp kör okumada 13'ü geçerse kullanılır

### 7. Sinop, Tarihi Cezaevi · kör puan 14,0, **sonu tek kaynaklı** (26.12'de iki okuma daha: 13 ve 15, 27.12'de 13 ve 13, 28.12'de 15 ve 15, 29.12'de 15, 13, 12 ve 13; önce mahkûmun ve yakınlarının hayatta olup olmadığına bak)
- **Başlık:** Sinop Cezaevi'nden kaçan idam mahkûmunun hatası
- **Replikler:** "Beni asacaklar, bu gece kaçıyorum" · "Duvarın altı deniz!" · "Çarşaftan ip yaptım" · [kart: Birkaç gün sonra] · "Açım, bir parça ekmek..." · "Buyur otur... Ben polisim"
- **Hikâye:** 1969'da bir idam mahkûmu bir yıl boyunca parmaklığı keser, çarşaftan iple duvarı aşıp denize atlar. Birkaç gün sonra ekmek isterken yakalanır.
- **Fotoğraf (24.12'de bakıldı):** 1) `Sinop Prison cell doors 9398.jpg` (CC BY-SA 4.0, Dosseman; sıra sıra demir kapılar, çok güçlü) · 2) `Sinop 14426.jpg` (CC BY-SA 2.0, Panegyrics of Granovetter; parmaklıklı pencereler, duvar) · 3) `Sinop Prison corridors 9392.jpg` (CC BY-SA 4.0, Dosseman; boş koğuş). Arka plan 2: "duvarın altı deniz" sözü duvarla anlaşılıyor
- **Dikkat:** **Son replik ("Ben polisim") tek kaynakta: 1.1.2027 kuralına göre bu hâliyle kullanılmaz.** İki kaynağı olan son: birkaç gün sonra ekmek isterken yakalanması. Sonu buna göre yaz, yeniden okut. Adını ve suçunu anma (yakınları yaşıyor olabilir). Polisin evi ayrıntısı tek kaynakta: "anlatılana göre" de. "Kimse kaçamadı" deme, üç firar anlatılıyor.
- **Taraf sorusu:** Sen olsan kapıyı çalıp ekmek ister miydin? · **Kardeşi:** Alanya'nın üç taşı (5,8 kat)
- **Kaynak:** https://www.gzt.com/tarih/turkiyenin-alcatrazi-sinop-cezaevi-2739649 · https://aslibora.blogspot.com/2014/10/basn-one-egilmesin-sinop-cezaevi.html

### 19. Konya, Karapınar obrukları · kör puan 12,0
- **Başlık:** Konya'da bir gecede tarlayı yutan çukur
- **Replikler:** "Baba, toprak gürlüyor!" · "Gök gürültüsüdür, yat" · [kart: Sabah olunca] · "Dur, sakın adım atma!" · "Baba, tarlamız nerede?"
- **Hikâye:** Karapınar'da çiftçiler gece gök gürültüsü gibi bir ses duyar, sabah tarlada dev bir çukur açılmıştır.
- **Son kare:** `Meyil obruğu.JPG` (CC BY-SA 4.0, Okhilal); yedek: `Trockene Riesendoline bei Çıralı (Karapinar, Provinz Konya).jpg` (CC BY-SA 4.0, Christian1311)
- **Dikkat:** Fotoğraf daha eski, doğal bir obruktur: "o tarla" deme, "Karapınar'daki obruklardan biri" de. Kişi adı yok.
- **Taraf sorusu:** Sen o tarlaya bir daha girer miydin? · **Kardeşi:** Cennet-Cehennem çukuru (4,1 kat)
- **Kaynak:** https://www.trthaber.com/haber/yasam/konyada-obruk-olustu-375413.html · https://www.karar.com/sehir-haberleri/bir-gunde-iki-devasa-obruk-tam-100-metre-capinda-10-metre-derinliginde-1890676

### 24. Aydın, Geyre (Afrodisias) · kör puan 11,7
- **Başlık:** Aydın'da evlerinin altından antik kent çıkan köy
- **Replikler:** "Amca, mezarda şıra süzüyorsun!" · "Dedem de burada süzerdi" · "Evin direği de mermer..." · "Köyde herkesinki öyle" · "Altınızda koca bir şehir var!"
- **Hikâye:** 1958'de yolunu kaybeden bir fotoğrafçı, antik lahitte üzüm şırası süzen bir köye varır. Köy, Afrodisias antik kentinin üstündedir.
- **Son kare:** `Aphrodisias 2013-03-27zzt.jpg` (CC BY-SA 4.0, Rabe!, 4457x3443: sütunların hemen arkasında eski köy evi)
- **Dikkat:** Köylüyle alay yok. Fotoğrafçının fotoğrafları telifli, kullanılmaz; adı replikte geçmez. "Üzüm ezme" ve "kahvede masa" deme. Köy yaklaşık 2 km öteye taşındı.
- **Taraf sorusu:** Sen olsan evini bırakır mıydın? · **Kardeşi:** Çatalhöyük'ün sekisi (3,8 kat)
- **Kaynak:** https://www.ntv.com.tr/sanat/galeri-ara-gulerin-dunyaya-tanittigi-koy-geyre,mKZ7XMdWEkuND89fzM2Pkg · https://www.haberturk.com/ara-guler-in-kesfettigi-kent-aphrodisias-2182669

### 27. Erzincan, Kemaliye Taş Yol · kör puan 11,3
- **Başlık:** Kemaliye'de dedelerin torunlara bıraktığı yol
- **Replikler:** "Dağı elimizle mi deleceğiz?" · "Başka yolumuz yok" · "Ne zaman biter dede?" · "Ben göremem, sen de..." · [kart: 132 yıl sonra] · "Bitti dede... Geçiyoruz"
- **Hikâye:** Köylüler 1870'te kayayı elle oymaya başlar, yol 132 yıl sonra, 2002'de biter.
- **Son kare:** `Kemaliye Taş road.jpg` (CC BY-SA 4.0)
- **Dikkat:** Yapımda ölenler için belge yok, söyleme. Son bölümü devlet desteğiyle bitti.
- **Taraf sorusu:** Bitişini göremeyeceğin bir yola başlar mıydın?
- **Kaynak:** https://www.dha.com.tr/foto-galeri/132-yillik-tas-yol-suyla-doldu-2022282 · https://www.ntv.com.tr/yasam/yapimi-tam-132-yil-surmus-tas-yolu-buzla-kaplandi-1754769

### 28. Şanlıurfa, Halfeti / Savaşan köyü · kör puan 11,3
- **Başlık:** Şanlıurfa'da gölün ortasından çıkan minare
- **Replikler:** "Su geliyor, evi boşaltın!" · "Bir ömür burada geçti" · "Döneriz anne, ağlama" · [kart: Yıllar sonra] · "Kayığı durdur... Evimiz tam altımızda"
- **Hikâye:** 2000'de baraj su tutunca köy sular altında kalır, caminin minaresi suyun üstünde kalır.
- **Son kare:** `Savaşyan Köyü. Halfeti Şanlıurfa.jpg` (CC BY-SA 4.0, Beytullah eles; dikey 4000x6000, gözle bakıldı)
- **Dikkat:** Köyün adı Savaşan. Mezarlıklar hakkında iddia yok, baraj siyasetine girme.
- **Taraf sorusu:** Sen olsan köyünü bırakıp gider miydin?
- **Kaynak:** https://www.aa.com.tr/tr/yasam/batik-kent-savasan-koyu-cazibe-merkezi-oluyor/1435245 · https://www.trthaber.com/haber/kultur-sanat/sular-altinda-kalan-savasan-koyu-cazibe-merkezi-oluyor-410289.html

### 30. Niğde Müzesi, sarı saçlı mumya · kör puan 10,7
- **Başlık:** Niğde Müzesi'nde bin yıldır saçı sarı kalan kadın
- **Replikler:** "Usta, burada biri uyuyor!" · "Bin yıllık mezar bu" · "Saçı bile duruyor usta" · "Işığı yaklaştır" · "Sapsarı... Hiç solmamış"
- **Hikâye:** Ihlara'da bir kilisede bulunduğu anlatılan, saçları sarı kalmış yaklaşık bin yıllık mumya bugün Niğde Müzesi'nde.
- **Son kare:** `Nigde museum Female mummy 10th AD 0956.jpg`; dikey yedek: aynı adın `0958`'i (CC BY-SA 4.0, Dosseman)
- **Dikkat:** İnsan kalıntısı: saygılı ton. "Rahibe" olduğu kanıtlı değil. Müzedeki çocuk mumyaları anılmaz, gösterilmez. Nasıl bulunduğu belirsiz (yurt dışına kaçırılırken ele geçtiği yazılıyor): sahne temsilîdir.
- **Taraf sorusu:** Müzede mi kalmalı, yeniden mi gömülmeli? · **Kardeşi:** Çatalhöyük'ün sekisi (3,8 kat)
- **Kaynak:** https://www.hurriyet.com.tr/gundem/sarisin-rahibe-ve-4-cocuk-mumyasi-1000-yildir-bozulmuyor-mecbur-kalmadikca-acmiyoruz-40883696 · https://hurriyetdailynews.com/mummies-of-anatolia--71169

### 39. Karaman, Manazan Mağaraları · kör puan 11,0
- **Başlık:** Karaman'da ölülerin çürümediği anlatılan mağara
- **Replikler:** "Yukarı kata sakın çıkma" · "Ne var ki orada?" · "Yatanlar hiç çürümüyor" · "Bin yıl olmuş amca" · [kart: Biraz sonra] · "Saçı hâlâ duruyor..."
- **Hikâye:** Mağaraların "Ölüler Meydanı" denen katında bulunan bedenin saçı ve giysisi duruyor. İlaçlanmamış, mağaranın kuru havasında kendiliğinden kurumuş.
- **Son kare:** **mağaranın dıştan fotoğrafı aranacak**
- **Dikkat:** İnsan kalıntısı ve belki reşit değil: beden gösterilmez, yaş ve aşk hikâyesi verilmez. Tarih için "yaklaşık bin yıl" de.
- **Taraf sorusu:** Müzede mi kalmalı, yeniden mi gömülmeli?
- **Kaynak:** https://www.turkiyegazetesi.com.tr/yasam/kaya-icine-oyulan-14-asirlik-manazan-magaralari-kesfedilmeyi-bekliyor-638558 · https://en.wikipedia.org/wiki/Karaman_Museum

### Fotoğrafı eksik olanlar: serbest fotoğrafı bulunursa kullanılır

Hepsi gerçekten yaşandı, sözleri kör okumada iyi puan aldı ya da hikâyesi güçlü; **serbest fotoğrafı yok**. Görsel bulunursa (dönem gazetesi, müze arşivi, Commons'a yeni yüklenen kare) iki kaynak açılıp sözleri yeniden okutulur, yukarıya alınır.

- **Haydarpaşa açığında yanan tanker (1979) · kör puan 13,9.** 15 Kasım 1979 sabahı iki gemi çarpıştı, patlama camları kırdı, yangın 14 Aralık'a dek sürdü; 43 denizci öldü, 3 kişi kurtuldu. Ton ağır. https://incidentnews.noaa.gov/incident/6255 · https://www.trthaber.com/haber/yasam/independenta-faciasinin-uzerinden-43-yil-gecti-723648.html
- **Nazilli'de başsız efe (1911) · 13,1 ve 12,1.** Vurulan efenin adamları tanınmasın diye başını kesip götürdü, karısı vücudundaki benden tanıdı. Yalnız takip müfrezesinin küçük kareleri var (`Takip müfrezesi1.jpg` 562x202, kamu malı). Benin yeri kaynaklarda değişiyor. https://www.star.com.tr/yazar/cakircali-mehmet-efe-ve-kuscubasi-esref-bey-yazi-753026/
- **Gerze'nin beyaz balinası (1992).** Kırım'daki askerî havuzdan kaçan beyaz balina Gerze limanına geldi, halk besledi, Ruslar geri aldı; ertesi yıl yine kaçıp aynı kasabaya döndü. "Casus" iddiası kanıtsız. https://www.dolphinproject.org/blog/one-whales-story-tichka-aydin/
- **Sokağa çıkılmayan gün (28 Ekim 1927).** İlk nüfus sayımı: top atılana kadar herkes evde, sokaklar bomboş. https://dergipark.org.tr/en/download/article-file/5157449
- **Yozgat kampında ruh tahtası (1917-18).** İki esir subay, uydurma ruh çağırmayla kamp komutanına define aratıp gizlice fotoğrafını çekti. Fotoğraf 1919 tarihli kitapta, çekeni 1975'te öldü: telifi belirsiz. Türk subayını gülünç gösterme. https://archive.org/details/roadtoendorbeing00joneiala
- **107 yıl sonra gelen mektup (1918-2025).** Rusya'da esir bir Samsunlu askerin Kızılay'a yazdığı mektup, köyün adı yanlış okunduğu için torunlarına 2025'te ulaştı. Torunları hayatta: izinsiz ad ve yüz yok. https://trtworld.com/article/f6ff4ce9e013
- **Beypazarı parsı (17 Ocak 1974).** Köylü bir kadının karşısına pars çıktı, köylüler peşine düşüp vurdu; uzun yıllar Anadolu'nun son parsı sanıldı (son değildi). https://bilimgenc.tubitak.gov.tr/makale/anadolu-leoparinin-soyu-nasil-tukendi
- **Satılık idrar (1961).** Almanya'ya gitmek isteyen işçiler sağlık muayenesi kapısında temiz idrar satın alıyordu (15-20 lira). "Satanın da hasta çıkması" fıkradır. https://www.bpb.de/themen/migration-integration/anwerbeabkommen/43217/mit-den-peitschenstriemen-der-armut-kam-ich-hierher/
- **Eskişehir'den kaçırılan bombardıman uçağı (11 Aralık 1942).** Gözaltındaki Amerikalı mürettebat bakım yaptığı uçağı öğle vakti kaldırıp Kıbrıs'a uçtu. Türk nöbetçiyi aptal gösterme. https://armyaircorps-376bg.com/west_wilbur_420612_escape.html
- **Haydarpaşa'da uçup giden baloncu (1845).** "Bak, beni bile kaldıramıyor!" dedi, balon hâlâ bağlıydı; ipler çözülünce fırladı, bir daha görülmedi. Dönem balon gravürü aranmalı. https://istanbulansiklopedisi.org/handle/rek/5944
- **Kendini esir alanları bağlayıp kaçan gemi (Alemdar, 27 Ocak 1921).** El konan geminin tayfası, başlarına konan yabancı askerleri bağlayıp rotayı Ereğli'ye çevirdi; asker sayısı kaynaklarda 5 ve 6. Geminin dönem fotoğrafı aranmalı. https://dergipark.org.tr/en/download/article-file/3396846
- **Işıkları sönen havaalanı (30 Ocak 1975).** İnişe geçen uçak ışıklar 22 saniye sönünce pas geçti, sonra Marmara'da kayboldu, 42 ölü. Çok ağır, yakınları yaşıyor; ancak saygılı bir anlatımla. https://en.wikipedia.org/wiki/Turkish_Airlines_Flight_345

### 43. Mardin, Deyrulzafaran'da oturarak gömülenler · kör puan 13,8 (31.12'de 15 ve 15; 01.01'de sekiz okuma: 13, 14, 13, 14, 14, 12, 13 ve 14; mezar odasının serbest fotoğrafı 01.01'de de bulunamadı)
- **Başlık:** Mardin'de oturarak gömülen din adamlarının odası
- **Replikler:** "Rahibi yatırmayın, oturarak gömün!" · "Mezarda neden otursun?" · "Çağrılınca ilk o kalkacak" · "Şu boş yer kimin?" · "Benim... Az kaldı"
- **Hikâye:** Manastırda patrik ve metropolitler, duvarların içindeki mezarlara taş bir kürsüye oturtularak, yüzleri doğuya bakacak biçimde gömülür.
- **Fotoğraf:** Azizler Evi'nin (mezar odası) serbest fotoğrafı daha aranacak; bulunmazsa seçme. Manastırın kendisi Commons'ta bol: `Mor Hananyo Monastery 1.jpg` … `12.jpg` ve `Mardin Mor Hananyo Monastery in 2000-2001 111.jpg` … (hepsi CC BY-SA 4.0)
- **Dikkat:** Süryani cemaatinin yaşayan ibadet yeri: saygılı ton, alay yok, yakın yıllarda gömülenlerin adı anılmaz. Boş yer ve son söz kurgu. Olgular ikinci kaynaktan denetlenecek.
- **Taraf sorusu:** Sen o odada yalnız kalabilir miydin?
- **Kaynak:** https://www.yapmamgerek.com/manastir/deyrulzafaran-manastiri · https://www.deyrulzafaran.com/azizler-evi

### 33. Ardahan Damal, dağdaki siluet · kör puan 13,3
- **Başlık:** Ardahan'da her yaz dağa düşen tanıdık yüz
- **Replikler:** "Baba, dağda bir yüz var!" · "Gölgedir oğlum" · "Kaşı var, burnu var..." · "Dur, ben onu tanıyorum" · "Paranın üstündeki yüz!"
- **Hikâye:** Her yaz 15 Haziran - 15 Temmuz arası akşamüstü bir tepenin gölgesi karşı yamaca düşer, Atatürk'ün yüzüne benzeyen bir siluet oluşur. İlk kez 1954'te bir çoban fark etti.
- **Son kare:** **siluetin fotoğrafı aranacak** (`Damal.JPG` yalnız kasabayı gösteriyor)
- **Dikkat:** Atatürk çizilmez, ağzına söz konmaz, siluet saygıyla gösterilir. Gölge oyunudur, "mucize" deme. **En uygun zamanı haziran ortası.**
- **Taraf sorusu:** Sen bu gölgeyi gözünle gördün mü?
- **Kaynak:** https://www.cnnturk.com/ataturk-silueti-gorulmeye-baslandi-477959 · https://www.hurriyetdailynews.com/natural-ataturk-silhouette-reappears-in-ardahan-222916

### 34. Giresun Çanakçı, Kuşköy · kör puan 12,9 (tek okuma)
- **Başlık:** Giresun'da ıslıkla konuşan köy
- **Replikler:** "Dağ ıslık çalıyor!" · "Komşum o, çaya çağırıyor" · "Islıkla mı konuşuyorsunuz?" · "Sus da dinle..." · [kart: Biraz sonra] · "Dağ beni adımla çağırdı!"
- **Hikâye:** Derin vadilerde sesini duyuramayan köylüler yüzyıllardır ıslıkla konuşur. Kuş dili 2017'de UNESCO'nun acil koruma listesine girdi.
- **Son kare:** **köyün fotoğrafı aranacak**
- **Dikkat:** "Herkes" değil, bilenler azalıyor: açıklamada söyle. Gerçek ıslık kaydı telifli olabilir, kullanma.
- **Taraf sorusu:** Sen annene ıslıkla ne derdin?
- **Kaynak:** https://www.ntv.com.tr/sanat/kus-dili-unesco-listesine-girdi,1kPf7xfiVUWwWiq7eWXxUw · https://en.wikipedia.org/wiki/Turkish_bird_language

### 37. Bursa, İznik Gölü bazilikası · kör puan 11,7
- **Başlık:** İznik Gölü'nde çocukların suyun altında gördüğü duvarlar
- **Replikler:** "Baba, gölde duvar var!" · "Uydurma, göl burası" · "Yemin ederim, üstünde yürüdüm!" · [kart: Yıllar sonra] · "Uçaktan bak... Suda kilise var!"
- **Hikâye:** Yüzen çocuklar göldeki duvarları yıllarca görür, kimse önemsemez. 2014'te hava fotoğrafında 1.600 yıllık bir yapı çıkar.
- **Son kare:** **fotoğraf aranacak** (havadan ya da bugünkü kuru hali); bulunamazsa bu konu geçilir
- **Dikkat:** Göl çekildi, kalıntı bugün karada. "Balıkçılar biliyordu" kaynaksız.
- **Taraf sorusu:** Çocuğun böyle dese inanır mıydın? · **Kardeşi:** Çatalhöyük'ün sekisi (3,8 kat)
- **Kaynak:** https://www.nationalgeographic.com/history/article/turkey-lakes-drought-archaeology-basilica-saint-neophytos · https://www.haberturk.com/iznik-golu-ndeki-bazilikanin-13-yuzyilda-gomulerek-terk-edildigi-ortaya-cikti-3208068

### Olay değil, tuhaf ama gerçek yer: yalnız yukarıda uygun olay kalmadıysa

### 1. Nevşehir, Avanos saç müzesi · kör puan 14,7
- **Başlık:** Avanos'ta tavanından binlerce saç sarkan mağara
- **Replikler:** "Tavandan saç sarkıyor!" · "Sakın dokunma, hepsi gerçek" · "Kimin bu saçlar?" · "Gelen kadınlar kendileri asıyor" · "Burada ablamın adı yazıyor..."
- **Hikâye:** 1979'da kasabadan ayrılan bir kadın, çömlekçiye hatıra olarak bir tutam saç bırakır. Sonra gelen kadınlar da adlarını yazdıkları kâğıtlarla saçlarını asar, mağaranın tavanı saçla kaplanır.
- **Fotoğraf:** Commons'ta yalnız bu ikisi var, ikisi de çok güçlü (24.12'de deneme karesi çizildi); üçüncüyü arama, 1,7 + 1,6 sn ile bitir:
  `Hair museum in Avanos Cappadochia 8652.jpg` (CC BY-SA 3.0, Nevit Dilmen, 4000x3000; ilk kanıt) · `Hair collection 0004.jpg` (aynı yazar
  ve lisans, 2002, 1600x1066; sarkan saç en iyi bunda). **Arka plan** ikincisinin aydınlatılmış hâli, ilk karede saçlar görünsün:
  `focus: [0.5, 0.3]`, `Color(0.65)` + orta tonları aç (el kitabı §9'daki 0,62'lik eğri)
- **Dikkat:** Kâğıtlarda gerçek ad ve adres var; tam kare kullanılınca okunmuyor (bakıldı), yakın kırpma. Çömlekçinin adı anılmaz. "Binlerce" de (16.000 tahmin). İçeride çekim yasak, bugün açık mı doğrulanmadı: "gidin çekin" deme.
- **Taraf sorusu:** Sen saçından bir tutam bırakır mıydın?
- **Kaynak:** https://www.ntv.com.tr/galeri/seyahat/dunyanin-en-ilginc-muzelerinden-biri-kapadokya-sac-muzesi,BVjHgsPDikW6qBj_gfjSlw · https://hurriyetdailynews.com/hair-museum-exhibits-thousands-of-hairs-156250

### Kullanılanlar
- Bergama, Asklepion'un kapısı ✅ `bergama-asklepion-kapi` (01.01; yeni sözlerle kör puan 13,5)
- Van, Akdamar Adası'nın feneri ✅ `van-akdamar-feneri` (31.12; yeni sözlerle kör puan 14)
- Nevşehir, Hacıbektaş Delikli Taş ✅ `hacibektas-delikli-tas` (30.12; yeni sözlerle kör puan 14,5)
- Mersin, Silifke Taşköprü ✅ `silifke-kopru-kurban` (29.12; listede yoktu, kör puan 14,5)
- Kütahya, Aizanoi fiyat duvarı ✅ `kutahya-aizanoi-fiyat-duvari` (28.12)
- Marmaris, Orhaniye Kızkumu ✅ `marmaris-kizkumu` (27.12)
- Şanlıurfa, Balıklıgöl balıkları ✅ `urfa-balikligol-baliklari` (26.12)
- Hasankeyf, Zeynel Bey Türbesi ✅ `hasankeyf-yuruyen-turbe` (25.12)
- Van, Meher Kapı ✅ `van-meher-kapi` (24.12)
- İstanbul, Topkapı Sarayı Cellat Çeşmesi ✅ `topkapi-cellat-cesmesi` (23.12)

### 13'ün altında kalan öteki gerçek konular (kaynağı var; replikleri yeniden yazılıp 13'ü geçerse kullanılır)

| Konu | Puan | Öz ve dikkat | Son kare |
|---|---|---|---|
| Mardin Dara'da toplu mezar | 12,8 | cam zeminin altındaki kemikler; 573-591 hikâyesi yorumdur, çocuk kemikleri var: saygılı ton | kemiklerin serbest fotoğrafı yok; dışarısı `Dara Nekropol Alanı.jpg` (CC0) |
| Fethiye, Kayaköy | 12,5 | yüz yıldır boş duran beş yüz ev ve saklanan anahtar; anahtar temsilîdir, siyasi ton yok | Commons "Kayaköy, Fethiye" kategorisi (174 dosya) |
| Mersin Aynalıgöl (Gilindire) | 12,5 | 1999'da kirpinin peşinden giren çoban dağın içinde göl bulur; ad verme | `Gilindire cave lake.jpg` (CC BY-SA 4.0) |
| Hatay Titus Tüneli | 12,0 | dağı elle delen esirler; "bin esir" rivayet, kapalı bölüm 130 m | `Titus Tunnel, Seleucia Pieria.jpg` (CC BY-SA 3.0) |
| Karaman Taşkale ambarları | 12,0 | uçuruma oyulmuş 250'den fazla ambar; çoğu artık kullanılmıyor | Commons "Taşkale Tahıl Ambarları" |
| Bodrum Kalesi, prangalı kürek mahkûmları | 12,2 (31.12: 13, 12, 12 ve 12) | 1993'te şövalyelerin çöplüğünde ayağı prangalı 14 iskelet; zindan kapısındaki "Tanrı burada yok" yazısını kullanma (1994'te kazındığı ileri sürüldü) | iskeletlerin serbest fotoğrafı yok (`Bodrumiskelet.jpg` Karya prensesi); zindan: `Castello di bodrum, torre gatineau, prigioni.JPG` (CC BY-SA 3.0) |

## A. Gerçek ama eksik: doğrulanacak ya da yazılacak olaylar (1.1.2027)

Hazır liste azaldığında önce buradan al. Her birinde neyin eksik olduğu yazılı; iki kaynak "oldu" demeden replik yazma.

- **Selimiye'deki ölü at (1855).** Kışla hastanesinin su yolunda haftalarca ölü bir at kalmış. Görsel güçlü: `Crimean War, Turkey; interior of the Barrack hospital, Scuta Wellcome V0015393.jpg` (CC BY 4.0). Eksik: at iki kaynakta ama zincir ince; "hastalar bu sudan öldü" denemez. https://journal.sciencemuseum.ac.uk/article/nightingale-and-martineau/
- **Çarşıyı soyan kadınlar (1850).** Biri dükkâncıyı oyalıyor, ötekiler kumaşı aşırıyor; minderlerin içinden yüzlerce parça mal çıkıyor; affedilip yine yapıyorlar. Kaynağı sağlam (arşivli makale). Eksik: replik ve çarşı gravürü. https://dergipark.org.tr/tr/download/article-file/3353553
- **Kendini Kıbrıs prensi yapan rahip (1880-1906).** İstanbullu rahip Paris'te uydurma şövalyelik sattı. Eksik: olay Paris'te; siyasi yanına girme. https://publicdomainreview.org/essay/a-princely-ploy/
- **Kumluca'nın gümüşleri (1963).** Köylülerin kaçak kazıda bulduğu kilise gümüşlerinin bir bölümü Amerika'da. `Museum Antalya, Sion treasure 01.jpg` (CC BY-SA 4.0). Eksik: "keçinin ayağı" ayrıntısı yalnız basında. https://traffickingculture.org/encyclopedia/case-studies/kumluca-silver/
- **Karadeniz'de kendi denizaltısını batıranlar (Eylül 1944).** Boğaz kapalı, çıkış yok; üç mürettebat kıyıya çıkıp yürüdü, yakalandı. `U-9 IWM HU 1012.jpg` aynı tip (kamu malı). Eksik: son replik. Kahramanlaştırma yok. https://www.hurriyet.com.tr/gundem/tarihi-kesif-sile-agva-aciklarinda-bulundu-41101529
- **Hamam böceği yarışları (1921).** İşgal İstanbul'unda Rus mültecilerin bahis yarışı. Eksik: ikinci sağlam kaynak, fotoğraf.
- **Tütünün ölüm cezası olduğu yıllar (1633).** Yasak ve idamlar belgeli; gece gezen padişah sahnesi değil.
- **İzmir Agorası'nda sayıyla yazılmış aşk.** Duvarda kömürle: "Sayısı 731 olan kadını seviyorum." Eksik: yazının serbest fotoğrafı. http://www.ancientgraffiti.org/Graffiti/graffito/AGP-SMYT00242
- **Ayasofya'da 160 yıl sonra açılan melek yüzü (2009).** Maskenin altından yüz çıktı. Dinî yapı tartışmasına girme. https://www.aa.com.tr/en/archive/mosaic-angel-figure-buried-for-centuries-in-ayasofya-wall-unveiled-/427143
- **1341'den 1926'ya bir gecede (31 Aralık 1925).** Akşam takvim 1341'di, sabah 1926. Hiç gün kaybolmadı, yalnız yılın numarası değişti. Eksik: geceyi yaşayan gerçek bir kişi. https://www.lexpera.com.tr/resmi-gazete/metin/RG801Y1926N260K698
- **Efes'te define rüyası (1864).** Birinin rüyası yüzünden yabancı kazısı durduruldu. Tek kaynak (kazıcının kendisi). https://archive.org/details/discoveriesatep00woodgoog
- **Açılmayan otel, kapanmayan yetimhane (Büyükada, 1898).** Kumarhane olarak yapıldı, izin çıkmadı, yetimhane oldu. https://en.wikipedia.org/wiki/Prinkipo_Greek_Orthodox_Orphanage
- **Boğaz'a buz geldiği günler (Şubat 1954).** Boğaz donmadı, Tuna'nın buzu geldi, vapurlar sıkıştı; gençler buza çıktı. Eksik: fotoğraf, adı bilinen tanık.
- **Herakles'in öteki yarısı.** Heykelin alt yarısı Antalya'da, üst yarısı Boston'da; 2011'de birleşti. Eksik: insan hikâyesi.
- **Başın alıcısı (1822).** Sergilenen paşa başını Londra'ya götürmek isteyen tüccardan önce eski adamı satın aldı. Tek tanık (Walsh). https://archive.org/details/narrativeajourn02walsgoog

**Yapılmayacaklar (baktık, elendi):** Kocatepe muhribi (1974) ve 1942 Ankara suikastı (siyasi), 1905 bombası, Gölcük köprüsü (şüpheliler yaşıyor), rasathanenin topa tutulması ve timsah tekne (tek ya da zayıf kaynak), Manisa Tarzanı, Sultanahmet Cezaevi, Troya küpeleri (tek kaynak).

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

- **"Gerçekten oldu"**: sıradan birinin başına gelen akıl almaz an (damına uçak düşen kadın, kaçmayan mahkûmlar); hazır listenin 1. damarı.
- **"Dosya kapandı"**: eski suç, kaçış ve kandırmacalar (Trabzon'a kaçan pilot, elçiyi soyan uşak); 2. damar.
- **"Tarihsel"** — kanalın adına dönüş: Çanakkale, Kore, Kurtuluş Savaşı'ndan insan hikâyeleri
  (kanalın ilk 6 videosundan "29 yıl ormanda yaşayan asker" 2.3M aldı).
