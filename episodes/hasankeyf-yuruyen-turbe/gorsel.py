"""hasankeyf-yuruyen-turbe: arka plan ve kanıt fotoğraflarını hazırlar.

    python episodes/hasankeyf-yuruyen-turbe/gorsel.py <ham klasörü>

Ham dosyalar Wikimedia Commons'tan (tools/commons.py indir); lisans ve atıf episode.yaml'da.
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance

IMG = Path(__file__).resolve().parent / "img"
HAM = Path(sys.argv[1])


def ac(ad):
    return Image.open(HAM / ad).convert("RGB")


def kaydet(im, ad):
    im.save(IMG / ad, quality=90)
    print(ad, im.size)


def renk(im, doygunluk=1.0, parlaklik=1.0, kontrast=1.0):
    im = ImageEnhance.Color(im).enhance(doygunluk)
    im = ImageEnhance.Brightness(im).enhance(parlaklik)
    return ImageEnhance.Contrast(im).enhance(kontrast)


# arka plan: türbe eski yerinde (2013); direk ve araçlar kırpımın dışında kalsın diye dar kaynak, hafif yumuşatılmış
a = ac("arkaplan3_2013_01.jpg").crop((390, 0, 2010, 2880))
a = a.resize((1080, 1920), Image.LANCZOS)
m = Image.new("L", a.size, 0)
d = ImageDraw.Draw(m)
d.rectangle((768, 518, 812, 700), fill=255)      # türbenin sağındaki lamba direği
d.rectangle((1025, 655, 1080, 698), fill=255)    # sağ kenardaki araçlar
d.line([(0, 490), (40, 495), (410, 552)], fill=255, width=8)       # teller
d.line([(760, 528), (812, 543), (1080, 625)], fill=255, width=8)
a = Image.fromarray(cv2.inpaint(np.array(a), np.array(m), 5, cv2.INPAINT_TELEA))   # yumuşatma: episode.yaml blur
kaydet(renk(a, 0.68, 1.14), "arka.jpg")

# kanıt 1: türbe bugünkü yerinde, arkada baraj gölü (2020); sıkı dikey kırpım
k = ac("kanit1b_yeni_2020_VOA.jpg")
kaydet(renk(k.crop((0, 230, 1311, 2560)).resize((1215, 2160), Image.LANCZOS), 1.15, 1.08, 1.06), "kanit_1.jpg")

# kanıt 2: su gelmeden önce eski Hasankeyf, nehir kıyısındaki evler ve minare; dikey kırpım
k = ac("eski_kasaba.jpg")
o = k.width / 2048
kaydet(renk(k.crop(tuple(round(v * o) for v in (185, 90, 950, 1450))).resize((1080, 1920), Image.LANCZOS), 1.15, 1.03, 1.05), "kanit_2.jpg")

# kanıt 3: eski Hasankeyf vadisi göl altında (2020)
k = ac("kanit3_su_2020_VOA.jpg")
kaydet(renk(k.crop((1500, 0, 2940, 2560)).resize((1215, 2160), Image.LANCZOS), 1.25, 1.12, 1.15), "kanit_3.jpg")
