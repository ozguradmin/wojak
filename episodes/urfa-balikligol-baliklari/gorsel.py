"""urfa-balikligol-baliklari: arka plan ve kanıt fotoğraflarını hazırlar.

    python episodes/urfa-balikligol-baliklari/gorsel.py <ham klasörü>

Ham dosyalar Wikimedia Commons'tan (tools/commons.py indir --genislik 3840); lisans ve atıf episode.yaml'da.
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance

IMG = Path(__file__).resolve().parent / "img"
HAM = Path(sys.argv[1])


def hazirla(ham, ad, kutu, boy, renk=1.0, parlak=1.0, kontrast=1.0):
    im = Image.open(HAM / ham).convert("RGB")
    print(ham, im.size, end=" -> ")
    im = im.crop(kutu)
    im = im.resize((round(im.width * boy / im.height), boy), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(renk)
    im = ImageEnhance.Brightness(im).enhance(parlak)
    im = ImageEnhance.Contrast(im).enhance(kontrast)
    im.save(IMG / ad, quality=90)
    print(ad, im.size)


hazirla("B01.jpg", "arka.jpg", (0, 0, 2736, 3648), 2400, renk=0.7, parlak=1.08)                              # göl, kemerler, balıklar
hazirla("C1.jpg", "kanit_1.jpg", (1500, 0, 3039, 2736), 1920, renk=1.05, parlak=1.05)                      # yeme üşüşen balıklar
hazirla("B14.jpg", "kanit_2.jpg", (1700, 0, 3140, 2560), 1920)                                            # göl kıyısındaki cami
hazirla("B05.jpg", "kanit_3.jpg", (1500, 0, 2822, 2350), 1920, renk=1.15, parlak=0.96, kontrast=1.2)       # suyun içinde balıklar

a = np.array(Image.open(IMG / "arka.jpg"))                                                               # ağaçların üstündeki projektör direği
m = np.zeros(a.shape[:2], "uint8")
m[10:142, 742:790] = 255
Image.fromarray(cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA)).save(IMG / "arka.jpg", quality=92)
