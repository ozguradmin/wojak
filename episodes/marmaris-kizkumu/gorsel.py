"""marmaris-kizkumu: arka plan ve kanıt fotoğraflarını hazırlar.

    python episodes/marmaris-kizkumu/gorsel.py <ham klasörü>

Ham dosyalar Wikimedia Commons'tan (tools/commons.py indir --genislik 3840); lisans ve atıf episode.yaml'da.
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageOps

IMG = Path(__file__).resolve().parent / "img"
IMG.mkdir(exist_ok=True)
HAM = Path(sys.argv[1])


def ac(ham):
    return ImageOps.exif_transpose(Image.open(HAM / ham)).convert("RGB")


def kaydet(im, ad, kutu, boy, renk=1.0, parlak=1.0, kontrast=1.0):
    im = im.crop(kutu)
    im = im.resize((round(im.width * boy / im.height), boy), Image.LANCZOS)
    for f, v in ((ImageEnhance.Color, renk), (ImageEnhance.Brightness, parlak), (ImageEnhance.Contrast, kontrast)):
        im = f(im).enhance(v)
    im.save(IMG / ad, quality=90)
    print(ad, im.size)


def yama(a, noktalar, dx=0, dy=0, yumusak=9):
    """Çokgenin içini (dx, dy) ötedeki parçayla, kenarı yumuşak kapatır."""
    m = np.zeros(a.shape[:2], "float32")
    cv2.fillPoly(m, [np.array(noktalar)], 1)
    m = cv2.GaussianBlur(m, (0, 0), yumusak)[..., None]
    return (a * (1 - m) + np.roll(a, (-dy, -dx), axis=(0, 1)) * m).astype("uint8")


def kutu(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


# 1-4. sahne: kum yolu, denizin ortasına uzanıyor; kıyıdaki yatlar ve evler kapatıldı
a = np.array(ac("Kızkumu 08.jpg"))
kx = np.arange(980, 2540, 12)                                                      # karşı kıyıdaki yatlar, evler, iskele: orman
ky = np.interp(kx, [980, 1300, 1500, 2050, 2250, 2540], [1433, 1440, 1445, 1449, 1456, 1454]) + 2 * np.sin(kx / 31) + 2 * np.sin(kx / 13)
a = yama(a, [(980, 1290), (2540, 1290)] + [(int(x), int(y)) for x, y in zip(kx, ky)][::-1], dy=-168, yumusak=3)
kaydet(Image.fromarray(a), "arka.jpg", (300, 1150, 3500, 2878), 1920, renk=0.95, parlak=1.5)

# 6. sahne: kumun bittiği yerden açık deniz; şamandıra ipi ve tekneler kapatıldı
a = np.array(ac("Kızkumu 03.jpg"))
ip = [(0, 1740), (380, 1759), (990, 1770), (1520, 1793), (2116, 1832), (2822, 1882), (3839, 1940)]
a = yama(a, [(x, y - 34) for x, y in ip] + [(x, y + 34) for x, y in ip[::-1]], dy=110)
a = yama(a, kutu(2060, 1400, 2460, 1550), dx=420)
kaydet(Image.fromarray(a), "arka_2.jpg", (0, 1300, 3500, 2878), 1920, renk=0.68, parlak=1.5)

kaydet(ac("Kızkumu 09.jpg"), "kanit_1.jpg", (900, 760, 3000, 2860), 1500, renk=1.1, parlak=1.05, kontrast=1.05)
# heykelin arkasındaki iki ziyaretçi (biri çocuk) mahremiyet için silindi
im = ac("Kızkumu plajındaki heykel 1.jpg").crop((230, 0, 2498, 4032)).resize((1080, 1920), Image.LANCZOS)
a = np.array(im)
a = yama(a, [(660, 640), (748, 640), (748, 804), (656, 804), (654, 740), (650, 700)], dx=108, yumusak=3)
a = yama(a, [(608, 608), (642, 608), (642, 650), (632, 646)], dx=60, yumusak=2)
kaydet(Image.fromarray(a), "kanit_2.jpg", (0, 0, 1080, 1920), 1920)
kaydet(ac("Kizkumu 1380680.JPG"), "kanit_3.jpg", (760, 1570, 1580, 2390), 1300, renk=1.15, parlak=1.12, kontrast=1.25)
