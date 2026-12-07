"""en-norwegian-rocket-1995 karakterleri:  python episodes/en-norwegian-rocket-1995/chars/uret.py

A (sol, radar subayi rolu, kurgu): hf clayshoaf/Wojaks 5_Doomer/13644 (606x719, bere, yorgun yuz). Beredeki rozet (polis arma) duz bere
  renginle kapatildi. yon kaydi: sag (bakis.jpg ile dogrulandi: sol konumda render sagda/iceri bakar; sol kaydi disari bakiyordu, hakem MUST'i).
B (sag, devlet baskani/savunma yetkilisi rolu, kurgu; gercek kisi degil): hf clayshoaf/Wojaks 5_Front_Wojak/13380 'Businessman Wojak'
  (500x500, gozluk, takim). Kenarlara pay verildi, 2x LANCZOS. Dosya SOLA bakar (goz bebekleri solda).
  b_sok.png (ters kose, ayni kutu): gozluk ici temizlenip iri yuvarlak goz + kucuk goz bebegi (solda), yeni yuvarlak gozluk cercevesi,
  kalkik kalin kaslar, alin cizgileri yerine mavi cizgiler, "O" agiz, basin onunde (solda) kontur disinda 3 damla.
"""
from __future__ import annotations
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
SS = 3
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)
BLUE = (70, 130, 205, 255)
PAD = 90  # b icin yanlara pay (orijinal piksel)


def k(x, y):
    return ((x + PAD) * SS, y * SS)


def enlarge(im, f):
    out = im.resize((int(im.width * f), int(im.height * f)), Image.LANCZOS)
    return out.filter(ImageFilter.UnsharpMask(2, 60, 2))


def b_padded():
    im = Image.open(SRC / "b_src.png").convert("RGBA")
    c = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    c.alpha_composite(im, (PAD, 0))
    return c


def b_sakin():
    return enlarge(b_padded(), 2)


def b_sok():
    im = Image.open(SRC / "b_src.png").convert("RGBA")
    a = np.array(im)
    lum = a[..., :3].sum(-1)
    dark = (lum < 250) & (a[..., 3] > 128)
    light = (lum >= 250) & (a[..., 3] > 0)
    # goz kutulari: koyu pikselleri sil, soluk gozluk golgesini de beyazla
    for (x0, y0, x1, y1) in [(135, 142, 362, 198)]:
        z = np.zeros(dark.shape, bool); z[y0:y1, x0:x1] = True
        a[z & (a[..., 3] > 0)] = (255, 255, 255, 255)
    for (x0, y0, x1, y1) in [(120, 150, 225, 232), (270, 150, 378, 232)]:
        z = np.zeros(dark.shape, bool); z[y0:y1, x0:x1] = True
        m = z & light & (lum < 740)
        a[m] = (255, 255, 255, 255)
    # kaslar (y 118-142), alin cizgileri (y 66-112), agiz (y 310-328)
    for (x0, y0, x1, y1) in [(120, 112, 215, 142), (285, 112, 372, 142), (150, 64, 350, 112), (195, 305, 310, 332)]:
        z = np.zeros(dark.shape, bool); z[y0:y1, x0:x1] = True
        a[z & (lum < 735) & (a[..., 3] > 0)] = (255, 255, 255, 255)
    im = Image.fromarray(a)
    c = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    c.alpha_composite(im, (PAD, 0))
    W, H = c.size
    big = c.resize((W * SS, H * SS), Image.LANCZOS)
    L = Image.new("RGBA", big.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    LW = 5 * SS
    # gozluk koprusu ve iki yuvarlak cerceve
    eyes = [(176, 169), (316, 169)]
    for cx, cy in eyes:
        r = 31
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=LW)
    d.arc([k(205, 150), k(287, 176)], 200, 340, fill=BLK, width=LW)
    # iri goz + kucuk goz bebegi (solda: iceri bakar)
    for cx, cy in eyes:
        r = 21
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=4 * SS)
        d.ellipse([k(cx - 15, cy - 6), k(cx - 3, cy + 6)], fill=BLK)
    # kalkik kalin kaslar (ic uclar burna dogru yukari)
    d.line([k(128, 128), k(160, 108), k(205, 98)], fill=BLK, width=6 * SS, joint="curve")
    d.line([k(288, 98), k(332, 108), k(364, 128)], fill=BLK, width=6 * SS, joint="curve")
    # alin: duzensiz mavi cizgiler
    for pts in [[(165, 50), (200, 44), (240, 50)], [(255, 48), (290, 42), (330, 49)],
                [(172, 70), (210, 64), (245, 71)], [(262, 68), (300, 62), (336, 70)]]:
        d.line([k(x, y) for x, y in pts], fill=BLUE, width=4 * SS, joint="curve")
    # O agiz
    d.ellipse([k(232, 296), k(272, 346)], fill=(95, 35, 35, 255), outline=BLK, width=5 * SS)
    # damlalar: basin onunde (solda), kontur disinda ~20 px
    for x, y, h in [(62, 120, 50), (42, 190, 54), (66, 262, 48)]:
        w = h * 0.62
        d.polygon([k(x, y - h * 0.55), k(x - w / 2, y + h * 0.1), k(x + w / 2, y + h * 0.1)], fill=BLUE)
        d.ellipse([k(x - w / 2, y - w / 2 + h * 0.1), k(x + w / 2, y + w / 2 + h * 0.1)], fill=BLUE)
    base = c.resize((W * SS, H * SS), Image.LANCZOS)
    base.alpha_composite(L)
    out = base.resize((W * 2, H * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    return out


def a_sakin():
    im = Image.open(SRC / "a2_src.png").convert("RGBA")
    a = np.array(im)
    # bere rozeti: duz bere rengiyle kapat
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    m = (xx - 481) ** 2 + (yy - 126) ** 2 < 70 ** 2
    col = a[100, 300].copy()
    a[m] = col
    im = Image.fromarray(a)
    return enlarge(im, 1.5)


if __name__ == "__main__":
    a_sakin().save(HERE / "a_sakin.png")
    b_sakin().save(HERE / "b_sakin.png")
    b_sok().save(HERE / "b_sok.png")
    print("ok")
