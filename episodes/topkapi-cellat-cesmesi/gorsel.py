"""topkapi-cellat-cesmesi: arka plan ve kanıtlar (img/*.jpg ham Commons kopyalarından; 1920 px).

    python episodes/topkapi-cellat-cesmesi/gorsel.py

arka_aday1.jpg      'Topkapı First Courtyard general view in 2007 03 2558.jpg', Dosseman, CC BY-SA 4.0 (özgün 4288x2848).
                    Birinci avlu: çınar, sur, Ayasofya kubbesi. Kare kırpım, renk ve parlaklık hafif düşürüldü.
kanit_2.jpg         'Gate of Salutation Topkapi Istanbul 2010.jpg', Randam, CC BY-SA 3.0 (özgün 2560x1920). Kanıt 1: Orta Kapı.
kanit_cesme_alt.jpg 'Abdülhamid Han Çeşmesi (the Executioner's Fountain), Topkapi Palace, Istanbul Trunkey.jpg',
                    Osama Shukir Muhammed Amin FRCP(Glasg), CC BY-SA 4.0 (özgün 4016x6016). Son kare: bugünkü Cellat
                    Çeşmesi (kitabesinde Hamidiye Çeşmesi, 1307/1889). Yatay kırpım (tur 1 SHOULD): yaldızlı friz, kitabe ve tüm niş; alttaki pleksi
                    korkuluk, spot lambası ve taş kütük kadraj dışında; autocontrast + parlaklık 1,08.
Çıktılar: arka.jpg (1080x1080), kanit_a.jpg (kanıt 1), kanit_b.jpg (son kare).
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

ARKA = (300, 0, 1575, 1275)
RENK = 0.65
PARLAK = 0.9
K1 = (0, 0, 1920, 1440)
K2 = (60, 560, 1860, 1920)

HERE = Path(__file__).resolve().parent / "img"


def olc(im, ad):
    a = np.asarray(im.convert("RGB")).astype(float)
    hsv = np.asarray(im.convert("HSV")).astype(float)
    k = im.convert("L").resize((720, int(720 * im.height / im.width)))
    lap = np.asarray(k.filter(ImageFilter.FIND_EDGES)).astype(float)
    print(f"{ad}: {im.size} parlaklık {a.mean():.0f} doygunluk {hsv[..., 1].mean() / 255:.2f} kenar-var {lap.var():.0f}")


im = Image.open(HERE / "arka_aday1.jpg").convert("RGB")
im = im.crop(ARKA).resize((1080, 1080), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(RENK)
im = ImageEnhance.Brightness(im).enhance(PARLAK)
im.save(HERE / "arka.jpg", quality=92)
olc(im, "arka")

im = Image.open(HERE / "kanit_2.jpg").convert("RGB")
im = im.crop(K1).resize((1080, 810), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(0.7)
im.save(HERE / "kanit_a.jpg", quality=92)
olc(im, "kanit_a")

im = Image.open(HERE / "kanit_cesme_alt.jpg").convert("RGB")
im = im.crop(K2)
im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
im = ImageOps.autocontrast(im, cutoff=0.5)
im = ImageEnhance.Brightness(im).enhance(1.08)
im.save(HERE / "kanit_b.jpg", quality=92)
olc(im, "kanit_b")
