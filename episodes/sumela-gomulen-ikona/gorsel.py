"""sumela-gomulen-ikona: arka plan ve kanıt görsellerini hazırlar.

    python episodes/sumela-gomulen-ikona/gorsel.py

Ham dosyalar (img/ altında, Commons'tan indirildiği gibi):
  kanit1_aday2.jpg        "Sümela Manastır.jpg", Rotadefterim, 2022, CC BY-SA 4.0 (1920x1080 küçük resim) -> arka.jpg
  varvara_01_ham.jpg      "Aya Varvara, Sumela (1) 01.jpg", Jaba1977, 2023, CC BY-SA 4.0 (1920x2880 küçük resim) -> kanit_1.jpg
  varvara_08_ham.jpg      "Aya Varvara, Sumela (1) 08.jpg", Jaba1977, 2023, CC BY-SA 4.0 (1920x1280 küçük resim) -> kanit_2.jpg
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

IMG = Path(__file__).resolve().parent / "img"


def olc(im, ad):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    mx, mn = a.max(-1), a.min(-1)
    doy = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0).mean()
    k = im.convert("L").resize((720, round(720 * im.height / im.width)))
    lap = np.asarray(k.filter(ImageFilter.Kernel((3, 3), [0, 1, 0, 1, -4, 1, 0, 1, 0], 1, 128))).astype(np.float32)
    print(f"{ad}: {im.size}, parlaklık {np.asarray(im.convert('L')).mean():.0f}, doygunluk {doy:.2f}, Laplace {lap.var():.0f}")


def arka():
    im = Image.open(IMG / "kanit1_aday2.jpg").convert("RGB")
    im = im.crop((420, 0, 1500, 1080))
    im = ImageEnhance.Color(im).enhance(RENK)
    im = ImageEnhance.Brightness(im).enhance(PARLAK)
    # üstteki koyu mağara ağzı: üst yarıya yukarıdan aşağı sönen gama 0,75 (kenar yumuşak, karartma değil açma)
    acik = im.point(lambda v: round(255 * (v / 255) ** 0.75))
    maske = Image.linear_gradient("L").resize(im.size).point(lambda v: max(0, 255 - v * 2))
    im = Image.composite(acik, im, maske)
    im.save(IMG / "arka.jpg", quality=92)
    olc(im, "arka.jpg")


def kanit_1():
    # "AYA VARVARA KİLİSESİ" levhası ve yosunlu kaya; sağ alttaki ziyaretçi kırpım dışında
    im = Image.open(IMG / "varvara_01_ham.jpg").convert("RGB")
    im = im.crop((105, 2180, 1005, 2862)).resize((1080, 818), Image.LANCZOS).crop((0, 1, 1080, 817))
    im = ImageOps.autocontrast(im, cutoff=1)
    im = im.point(lambda v: round(255 * (v / 255) ** 0.62))
    im.save(IMG / "kanit_1.jpg", quality=92)
    olc(im, "kanit_1.jpg")


def kanit_2():
    # Aya Varvara (Aziz Barbara) şapeli, sisli gün; sağ alttaki ahşap korkuluğun yalnız ucu kalır
    im = Image.open(IMG / "varvara_08_ham.jpg").convert("RGB")
    im = im.crop((260, 144, 1760, 1280)).resize((1080, 818), Image.LANCZOS).crop((0, 0, 1080, 816))
    im = ImageOps.autocontrast(im, cutoff=1)
    im = ImageEnhance.Color(im).enhance(1.2)
    im = im.point(lambda v: round(255 * (v / 255) ** 0.85))
    im.save(IMG / "kanit_2.jpg", quality=92)
    olc(im, "kanit_2.jpg")


RENK, PARLAK = 0.75, 1.22

if __name__ == "__main__":
    arka()
    kanit_1()
    kanit_2()
