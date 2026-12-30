"""hacibektas-delikli-tas görselleri.   python episodes/hacibektas-delikli-tas/gorsel.py

kaynak/deliklitas-ocal-2014.jpg       -> arka.jpg (kayalar, tabelasız kırpım) ve kanit_1.jpg (tabela ve kayalar)
kaynak/deliklitas-cankurtaran-2007.jpg -> kanit_2.jpg (taşın başında sıra bekleyenler)
"""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

D = Path(__file__).parent / "img"
K = D / "kaynak"

o = Image.open(K / "deliklitas-ocal-2014.jpg").convert("RGB")
a = o.crop((2095, 560, 3840, 2880))
a = ImageEnhance.Color(a).enhance(1.35).point([round(255 * (i / 255) ** 0.92) for i in range(256)] * 3)      # orta tonlar açılır
a = np.array(a.resize((round(a.width * 1920 / a.height), 1920), Image.LANCZOS))
m = np.zeros(a.shape[:2], "uint8")                                # otların dibindeki beyaz çöp
b = a[730:815, 790:860].min(axis=2) > 170
m[730:815, 790:860] = b * 255
a = cv2.inpaint(a, cv2.dilate(m, np.ones((9, 9))), 5, cv2.INPAINT_TELEA)
Image.fromarray(a).save(D / "arka.jpg", quality=92)

k = o.crop((1092, 130, 1092 + 1480, 130 + 2631)).resize((1080, 1920), Image.LANCZOS)
ImageEnhance.Color(k).enhance(0.95).save(D / "kanit_1.jpg", quality=93)

c = Image.open(K / "deliklitas-cankurtaran-2007.jpg").convert("RGB")
c = c.crop((640, 0, 640 + 720, 1200)).resize((1152, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.4, 70, 3))
c = ImageEnhance.Brightness(ImageEnhance.Color(c).enhance(0.78)).enhance(1.12)
c.save(D / "kanit_2.jpg", quality=93)
print("tamam")
