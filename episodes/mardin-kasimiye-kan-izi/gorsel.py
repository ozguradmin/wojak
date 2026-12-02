"""Kasımiye kan izi görselleri: arka plan ve iki kanıt (kaynaklar img/*_kaynak*.jpg, Commons CC BY-SA).

arka.jpg    : Dosseman 'Mardin Kasim Pasha Medresesi 2481' – iç avlu + havuz. Kare kırpım (sol taş ayak ve beyaz pano
              dışarıda), duvardaki küçük lamba yandaki duvar dokusuyla örtülür, renk 1,1 (taş zaten soluk).
kanit_1.jpg : Nevit Dilmen 'Mardin Kasımiye Medresesi' (2008) – portal ve iki kubbe. Üstteki kablolar ve alttaki
              yayalar/araba kırpımla dışarıda; parlaklık 0,93.
kanit_2.jpg : Dosseman 'Mardin Kasim Pasha Medresesi 2507' – selsebilli eyvanın duvarı (lekeli taş yüzey); alttaki
              ziyaretçiler kırpımla dışarıda; özgün 3008 px dosyadan kırpım (533,0,1629,815), küçültme 0,99x, autocontrast %0,2 + parlaklık 1,08.
Çalıştır: python episodes/mardin-kasimiye-kan-izi/gorsel.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

D = Path(__file__).parent / "img"


def olc(im, ad):
    a = np.asarray(im.convert("RGB")).astype(float) / 255
    mx, mn = a.max(axis=2), a.min(axis=2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0).mean()
    g = im.convert("L").resize((720, int(720 * im.height / im.width)))
    lap = np.asarray(g.filter(ImageFilter.FIND_EDGES)).astype(float).var()
    print(f"{ad}: {im.size} parlaklık {np.asarray(im.convert('L')).mean():.0f} doygunluk {sat:.2f} kenar var {lap:.0f}")


def arka():
    im = Image.open(D / "arka_kaynak.jpg").convert("RGB")
    # lamba (1240-1268, 510-542) solundaki duvar dokusuyla örtülür
    im.paste(im.crop((1200, 508, 1232, 546)), (1238, 508))
    im = im.crop((700, 30, 1700, 1030)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.1)
    im.save(D / "arka.jpg", quality=92)
    olc(im, "arka")


def kanit_1():
    im = Image.open(D / "kanit_1_kaynak2.jpg").convert("RGB").crop((440, 210, 1920, 960))
    im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(0.93)  # beyaza yakın gökyüzü
    im.save(D / "kanit_1.jpg", quality=92)
    olc(im, "kanit_1")


def kanit_2():
    # özgün 3008x2000 (tur 1 SHOULD: 1920 küçük resimden 1,46x büyütme blok izi bırakıyordu); sol taş ayak şeridi daraltıldı
    im = Image.open(D / "kanit_2_ozgun.jpg").convert("RGB").crop((533, 0, 1629, 815))
    im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=0.2)
    im = ImageEnhance.Brightness(im).enhance(1.08)
    im.save(D / "kanit_2.jpg", quality=92)
    olc(im, "kanit_2")


if __name__ == "__main__":
    arka()
    kanit_1()
    kanit_2()
