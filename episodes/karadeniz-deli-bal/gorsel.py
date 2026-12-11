"""karadeniz-deli-bal: arka plan ve kanıt 1 (*_kaynak.jpg -> arka.jpg, kanit_1.jpg). Son kare (kanit_2) Strabon sayfası.

    python episodes/karadeniz-deli-bal/gorsel.py

arka_kaynak.jpg     'Kaçkar Mountains Forest.jpg', Muhammet Canca, 2018, CC BY-SA 4.0; 1920 px kopya (özgün 4032x3024)
kanit_1_kaynak.jpg  'Rhododendron ponticum - Eastern Black Sea Rhododendron, Giresun 2018-08-20 01.jpg', Zeynel Cebeci,
                    2018, CC BY-SA 4.0; 1920 px kopya (özgün 4250x2833)
strabon_sayfa.jpg   H. L. Jones (çev.), The Geography of Strabo V (Loeb, 1928), s. 401; Internet Archive
                    geographyofstrab0005hora_l1u3, page/n412_w2000.jpg (ABD'de 1928 yayını: kamu malı)
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = Path(__file__).resolve().parent / "img"


def olc(im, ad):
    a = np.asarray(im.convert("RGB")).astype(float)
    hsv = np.asarray(im.convert("HSV")).astype(float)
    k = im.convert("L").resize((720, int(720 * im.height / im.width)))
    lap = np.asarray(k.filter(ImageFilter.FIND_EDGES)).astype(float)
    print(f"{ad}: {im.size} parlaklık {a.mean():.0f} doygunluk {hsv[..., 1].mean() / 255:.2f} kenar-var {lap.var():.0f}")


# Arka plan: Kaçkar'da sisli kayalık sırt ve altında ladin ormanı; sağ alttaki toprak yığını ve boru kadraj dışında.
im = Image.open(HERE / "arka_kaynak.jpg").convert("RGB")
im = im.crop((0, 380, 1010, 1390)).resize((1080, 1080), Image.LANCZOS)   # gökyüzü şeridi az (görsel hakem SHOULD)
im = ImageEnhance.Color(im).enhance(1.12)
im = ImageEnhance.Brightness(im).enhance(1.12)
im.save(HERE / "arka.jpg", quality=92)
olc(im, "arka")

# Kanıt 1 (neden): Giresun'da orman gülü (Rhododendron ponticum) çiçeği; salkım kadrajın ortasında, yapraklarla.
im = Image.open(HERE / "kanit_1_kaynak.jpg").convert("RGB")
im = im.crop((470, 260, 1670, 1167)).resize((1080, 816), Image.LANCZOS)
im.save(HERE / "kanit_1.jpg", quality=92)
olc(im, "kanit_1")

# Kanıt 2 (son kare): Strabon 12.3.18, Loeb 1928 s. 401: yalnız olayın cümlesi (satır 18-24, "Heptacomitae cut down three
# maniples ... they attacked them and easily disposed of them."), tam satırlar, tam sütun genişliği. 537 px alt sınırı
# için üstte ve altta aynı sayfanın boş alt kenarından (y 2040-2200) kesilen kâğıt şeridi: nesnesiz kenarı uzatma (ayna yok,
# metin eklenmedi). Yalnız autocontrast. (Görsel hakem tur 2 SHOULD: daha az satır, ilgili cümle odakta.)
from PIL import ImageOps
sayfa = Image.open(HERE / "strabon_sayfa.jpg").convert("RGB")
metin = sayfa.crop((30, 1037, 1160, 1380))          # satır 18 üstündeki boşluk - satır 24 altındaki boşluk
serit = sayfa.crop((30, 2045, 1160, 2195))          # sayfanın boş alt kenarı (150 px)
ek = 112
im = Image.new("RGB", (metin.width, metin.height + 2 * ek))
im.paste(serit.resize((metin.width, metin.height)), (0, ek))     # metnin altında da kâğıt (geçiş bölgesi için)
im.paste(serit.crop((0, 0, metin.width, ek)), (0, 0))
im.paste(serit.crop((0, 150 - ek, metin.width, 150)), (0, ek + metin.height))
maske = Image.new("L", metin.size, 255)             # birleşme çizgisi görünmesin: üst/alt 14 px yumuşak geçiş
for y in range(14):
    for yy in (y, metin.height - 1 - y):
        maske.paste(int(255 * y / 14), (0, yy, metin.width, yy + 1))
im.paste(metin, (0, ek), maske)
im = ImageOps.autocontrast(im, cutoff=0.5)
im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
im.save(HERE / "kanit_2.jpg", quality=92)
olc(im, "kanit_2")
