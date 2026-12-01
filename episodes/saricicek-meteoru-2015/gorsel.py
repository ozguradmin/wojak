"""Sarıçiçek göktaşı: arka plan ve kanıt görselleri (kaynaklar img/kaynak_*.jpg, Commons; lisanslar episode.yaml sources).

arka.jpg     'SARI YAYLA BİNGÖL.jpg' (Şeyhi Abdulhamid, CC BY-SA 4.0): ağıl ve kulübe dışarıda kalacak kare kırpım,
             renk 0,72, parlaklık 0,94.
kanit_1.jpg  'Vesta Full-Frame.jpg' (NASA/JPL-Caltech/UCLA/MPS/DLR/IDA, PD-USGov-NASA): tam küre 816 px yüksekliğe
             küçültülür, gama 0,8, yanlar uzayın siyahıyla 1080'e tamamlanır.
kanit_2.jpg  PIA15904 'HAMO and LAMO Images of Antonia Crater' (NASA/JPL-Caltech/UCLA/MPS/DLR/IDA, NASA Photojournal /
             images.nasa.gov, kamu malı): sağdaki LAMO karesi (Antonia kareyi dolduruyor) 38,3 derece döndürülüp düz
             kareye getirilir, içinden 4:3 kırpılır, 1080x816.
(Tur 1 MUST: önceki ilk kanıt, benzer bir howardit, hikâyeyi taşımıyordu; çıkarıldı.)
Çalıştır: python episodes/saricicek-meteoru-2015/gorsel.py
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

D = Path(__file__).parent / "img"


def olc(im, ad):
    k = im.convert("RGB").resize((720, int(720 * im.height / im.width)))
    hsv = np.array(k.convert("HSV")).astype(float) / 255
    g = np.array(k.convert("L")).astype(float)
    lap = (np.roll(g, 1, 0) + np.roll(g, -1, 0) + np.roll(g, 1, 1) + np.roll(g, -1, 1) - 4 * g)[1:-1, 1:-1]
    print(f"{ad}: {im.size} parlaklık {g.mean():.0f} doygunluk {hsv[..., 1].mean():.2f} laplace {lap.var():.0f}")


def arka():
    im = Image.open(D / "kaynak_arka.jpg").convert("RGB")
    im = im.crop((700, 0, 700 + 947, 947)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.72)
    im = ImageEnhance.Brightness(im).enhance(0.94)
    im.save(D / "arka.jpg", quality=92)
    olc(im, "arka")


def kanit_1():
    im = Image.open(D / "kaynak_vesta.jpg").convert("RGB").resize((816, 816), Image.LANCZOS)
    im = im.point(lambda v: round(255 * (v / 255) ** 0.8))  # gama: telefonda koyu kalmasın
    tuval = Image.new("RGB", (1080, 816), (0, 0, 0))
    tuval.paste(im, (132, 0))
    tuval.save(D / "kanit_1.jpg", quality=92)
    olc(tuval, "kanit_1")


def kanit_2():
    im = Image.open(D / "kaynak_antonia.jpg").convert("L")  # 2550x1500; sağdaki LAMO karesi 45 derece eğik
    ust, sag, alt = (1713, 24), (2523, 664), (1885, 1470)  # karenin köşeleri (koyu olmayan bölgenin uçları)
    aci = math.degrees(math.atan2(sag[1] - ust[1], sag[0] - ust[0]))
    cx, cy = (ust[0] + alt[0]) / 2, (ust[1] + alt[1]) / 2
    im = im.rotate(aci, resample=Image.BICUBIC, center=(cx, cy))
    x0, y0 = int(cx - 490), int(cy - 490)
    im = im.crop((x0, y0 + 110, x0 + 980, y0 + 850)).resize((1080, 816), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=0.3).convert("RGB")
    im.save(D / "kanit_2.jpg", quality=92)
    olc(im, "kanit_2")


if __name__ == "__main__":
    arka()
    kanit_1()
    kanit_2()
