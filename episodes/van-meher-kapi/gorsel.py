"""van-meher-kapi görselleri: Commons'tan indirilen dört gerçek fotoğrafın kırpımı ve renk düzeltmesi.

    python episodes/van-meher-kapi/gorsel.py <ham klasörü>

Ham dosyalar (tools/commons.py indir ... --genislik 3840):
  h6.jpg "Door of Mher 001.jpg" · h7.jpg "Door of Mher 002.jpg" · h2.jpg "Door of Mher.JPG"
Yalnız arka planda bugünkü boyalı duvar yazıları çevredeki kaya dokusuyla kapatılır; kanıt fotoğraflarına dokunulmaz.
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageOps

HAM = Path(sys.argv[1])
IMG = Path(__file__).resolve().parent / "img"


def kes(ad, x0, y0, x1, y1):
    im = ImageOps.exif_transpose(Image.open(HAM / ad)).convert("RGB")
    w, h = im.size
    return im.crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)))


def renk(im, doygun=1.0, parlak=1.0):
    return ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(doygun)).enhance(parlak)


def yaz(im, ad, en_fazla=2400):
    im.thumbnail((en_fazla, en_fazla), Image.LANCZOS)
    im.save(IMG / ad, quality=90)
    print(ad, im.size)


def yazi_kapat(im):
    """Boyalı yazı kutularında parlak (beyaz) ya da mavimsi pikselleri çevre dokusuyla doldurur (1815x2400 koordinatı)."""
    im = im.resize((1815, 2400), Image.LANCZOS)
    a = np.array(im)
    m = np.zeros(a.shape[:2], np.uint8)
    for x0, y0, x1, y1 in [(1395, 1500, 1815, 1640), (1195, 1140, 1440, 1225), (680, 1060, 1010, 1200)]:
        k = a[y0:y1, x0:x1].astype(int)
        yerel = cv2.GaussianBlur(k.mean(-1).astype(np.float32), (0, 0), 40)
        beyaz = (k.mean(-1) > yerel + 14) & (np.ptp(k, axis=-1) < 32)
        mavi = k[..., 2] > k[..., 0] - 6
        m[y0:y1, x0:x1] = (beyaz | mavi) * 255
    m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    return Image.fromarray(cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA))


# arka plan: kapı karenin üst yarısında, altı açık kaya (konuşan orayı kapatır)
yaz(renk(yazi_kapat(kes("h6.jpg", 0.18, 0.365, 0.82, 1.0)), 0.95, 0.80), "arka.jpg")
yaz(renk(kes("h7.jpg", 0.435, 0.235, 0.655, 0.755), 0.9, 1.05), "kanit_1.jpg")   # kapının kendisi
yaz(renk(kes("h2.jpg", 0.50, 0.16, 0.90, 0.69), 1.05, 1.06), "kanit_2.jpg")      # kayanın bütünü
