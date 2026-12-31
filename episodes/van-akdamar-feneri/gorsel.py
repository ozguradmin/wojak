"""van-akdamar-feneri: arka plan ve kanıt fotoğraflarını hazırlar.

    python episodes/van-akdamar-feneri/gorsel.py <ham klasörü>

Ham dosyalar Wikimedia Commons'tan (tools/commons.py indir --genislik 3840); lisans ve atıf episode.yaml'da.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

IMG = Path(__file__).resolve().parent / "img"
IMG.mkdir(exist_ok=True)
HAM = Path(sys.argv[1])


def ac(ham):
    return ImageOps.exif_transpose(Image.open(HAM / ham)).convert("RGB")


def kaydet(im, ad, boy, renk=1.0, parlak=1.0, kontrast=1.0):
    im = im.resize((round(im.width * boy / im.height), boy), Image.LANCZOS)
    for f, v in ((ImageEnhance.Color, renk), (ImageEnhance.Brightness, parlak), (ImageEnhance.Contrast, kontrast)):
        im = f(im).enhance(v)
    im.save(IMG / ad, quality=90)
    print(ad, im.size)


# arka plan: adanın kayalık burnu ve göl; hikâye gece geçtiği için akşam ışığına çekildi
im = ac("kiyi.jpg").crop((1216, 690, 3648, 2432))
a = np.asarray(ImageEnhance.Color(im).enhance(0.42)).astype(float)
a = 255 * (a / 255) ** 0.95 * np.array([0.87, 0.93, 1.08])
im = Image.fromarray(np.clip(a, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.2))
kaydet(im, "arka.jpg", 1700)

kaydet(ac("ada.jpg").crop((880, 500, 2540, 2160)), "kanit_1.jpg", 1500, parlak=1.08, kontrast=1.06)
kaydet(ac("kaya.jpg").crop((900, 100, 3100, 2300)), "kanit_2.jpg", 1500, parlak=1.05, kontrast=1.05)
kaydet(ac("kis.jpg").crop((1060, 1130, 2460, 2530)), "kanit_3.jpg", 1400, parlak=1.03)
