"""bergama-asklepion-kapi: arka plan ve kanıt fotoğraflarını hazırlar.

    python episodes/bergama-asklepion-kapi/gorsel.py <ham klasörü>

Ham dosyalar Wikimedia Commons'tan (tools/commons.py indir --genislik 3840); lisans ve atıf episode.yaml'da.
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageOps

IMG = Path(__file__).resolve().parent / "img"
HAM = Path(sys.argv[1])


def ac(ham):
    return ImageOps.exif_transpose(Image.open(HAM / ham)).convert("RGB")


def kaydet(im, ad, boy, renk=1.0, parlak=1.0, kontrast=1.0, gama=1.0):
    im = im.resize((round(im.width * boy / im.height), boy), Image.LANCZOS)
    if gama != 1:
        im = im.point([round(255 * (i / 255) ** gama) for i in range(256)] * 3)
    for f, v in ((ImageEnhance.Color, renk), (ImageEnhance.Brightness, parlak), (ImageEnhance.Contrast, kontrast)):
        im = f(im).enhance(v)
    im.save(IMG / ad, quality=90)
    print(ad, im.size)


def temizle(ad, cizgiler, kirp=None):
    """Gökyüzünden geçen elektrik teli ve direk: çizgi maskesi + cv2.inpaint."""
    im = Image.open(IMG / ad)
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    for x0, y0, x1, y1, w in cizgiler:
        d.line([(x0, y0), (x1, y1)], fill=255, width=w)
    a = cv2.inpaint(np.asarray(im)[..., ::-1].copy(), np.asarray(m), 7, cv2.INPAINT_TELEA)[..., ::-1]
    im = Image.fromarray(a)
    (im.crop(kirp) if kirp else im).save(IMG / ad, quality=90)


k = ac("yol.jpg")                                       # arka plan: sütunlu kutsal yol; iki uçta birer sütun
o = k.width / 1920
kaydet(k.crop((0, round(70 * o), k.width, round(1270 * o))), "arka.jpg", 1700, renk=0.95, parlak=1.06, gama=0.74)
kaydet(ac("tunel.jpg"), "kanit_1.jpg", 2200, parlak=1.06, gama=0.85)
k = ac("propylon.jpg")                                  # ana giriş kapısından kalanlar
o = k.width / 960
kaydet(k.crop((round(395 * o), round(50 * o), round(772 * o), k.height)), "kanit_2.jpg", 1900, parlak=1.02)
kaydet(ac("sunak.jpg"), "kanit_3.jpg", 2100, kontrast=1.06)
temizle("arka.jpg", [(1832, 768, 1832, 812, 14), (2249, 758, 2249, 848, 12), (1700, 796, 1760, 787, 9), (1838, 776, 1965, 790, 9),
         (2136, 796, 2136, 845, 10), (1691, 786, 1691, 892, 13), (1682, 797, 1700, 797, 12), (2498, 741, 2720, 713, 9), (2498, 754, 2720, 724, 9)], (0, 90, 2720, 1700))
