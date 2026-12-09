"""kanlidivane-aslan-cukuru: arka plan ve iki kanıt (*_kaynak*.jpg -> arka.jpg, kanit_1.jpg, kanit_2.jpg).

    python episodes/kanlidivane-aslan-cukuru/gorsel.py

arka_kaynak.jpg          'Kanlıdivane sinkhole 9034.jpg', Dosseman, CC BY-SA 4.0; özgün 3280x4928'den (0,1300,3280,4580)
                         kare kırpılıp 2000 px'e küçültülmüş kopya (üstteki gökyüzü ve kilise kalıntısı dışarıda)
kanit_1_kaynak.jpg       'Kanlıdivane sinkhole 9041.jpg', Dosseman, CC BY-SA 4.0; özgün 4928x3280, yarı boyda (2464x1640) kopya
kanit_2_kaynak_1600.jpg  'Kanlıdivane sinkhole figures 2013 9168.jpg', Dosseman, CC BY-SA 4.0 (özgün 1600x1065)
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


# Arka plan: obruğun kenarından içeri bakış: karşıda kızıl dik duvar ve mağara ağzı, dipte çalılık. Modern öğe yok.
im = Image.open(HERE / "arka_kaynak.jpg").convert("RGB").resize((1080, 1080), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(0.8)
im = ImageEnhance.Brightness(im).enhance(1.28)
im.save(HERE / "arka.jpg", quality=92)
olc(im, "arka")

# Kanıt 1 (nerede): obruğun bütünü; kenarda antik kentin kalıntıları, kızıl duvarlar, dipte bitki örtüsü.
im = Image.open(HERE / "kanit_1_kaynak.jpg").convert("RGB")
im = im.crop((510, 550, 1953, 1640)).resize((1080, 816), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(0.85)
im.save(HERE / "kanit_1.jpg", quality=92)
olc(im, "kanit_1")

# Kanıt 2 (son kare): obruğun iç (güney) duvarındaki nişte altı figürlü aile kabartması (1. yy.).
im = Image.open(HERE / "kanit_2_kaynak_1600.jpg").convert("RGB")
im = im.crop((305, 198, 1445, 937)).resize((1080, 700), Image.LANCZOS)
im = ImageEnhance.Brightness(im).enhance(1.12)
im.save(HERE / "kanit_2.jpg", quality=92)
olc(im, "kanit_2")
