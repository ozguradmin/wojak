"""en-slotin-demon-core karakterleri:  python episodes/en-slotin-demon-core/chars/uret.py

A (sol, gozlemci fizikci/teknisyen rolu, kurgu): wl:grey_suit_wojak (900x870, gri takim). Saga bakar. Sagda 130 px pay (a_sok damlalari icin;
  a_sakin ile ayni tuval). a_sok.png = ters kose, ayni kutu: gozler/kasi/agiz silinir; iri yuvarlak goz + kucuk goz bebegi (sagda), ic ucu
  kalkik kalin kas, \"O\" agiz, alin cizgileri mavi, basin onunde (sagda) kontur disinda 3 damla.
B (sag, fizikci rolu, kurgu; gercek kisiyi temsil etmez): wl:suit_wojak (820x768, papyon, yelek, biyik). Saga bakar (motor aynalar).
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
PAD = 130


def pad_right(im):
    c = Image.new("RGBA", (im.width + PAD, im.height), (0, 0, 0, 0))
    c.alpha_composite(im, (0, 0))
    return c


def enlarge(im, f):
    out = im.resize((int(im.width * f), int(im.height * f)), Image.LANCZOS)
    return out.filter(ImageFilter.UnsharpMask(2, 60, 2))


def a_base():
    return pad_right(Image.open(SRC / "a_src.png").convert("RGBA"))


def a_sakin():
    return enlarge(a_base(), 1.4)


def a_sok():
    im = a_base()
    a = np.array(im)
    lum = a[..., :3].sum(-1)
    dark = (lum < 300) & (a[..., 3] > 128)
    def wipe(box):
        x0, y0, x1, y1 = box
        z = np.zeros(dark.shape, bool); z[y0:y1, x0:x1] = True
        a[z & (a[..., 3] > 0) & (lum < 740)] = (255, 255, 255, 255)
    for box in [(440, 250, 590, 355), (635, 270, 732, 360),   # gozler
                (405, 150, 715, 262), (640, 243, 735, 272),                      # alin cizgileri
                (520, 495, 690, 535)]:                        # agiz
        wipe(box)
    im = Image.fromarray(a)
    W, H = im.size
    big = im.resize((W * SS, H * SS), Image.LANCZOS)
    L = Image.new("RGBA", big.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    k = lambda x, y: (x * SS, y * SS)
    LW = 6 * SS
    # iri gozler
    for cx, cy, r in [(512, 300, 44), (693, 318, 37)]:
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=LW)
        pr = 10
        px = cx + r * 0.38
        d.ellipse([k(px - pr, cy - pr * 0.6 - 2), k(px + pr, cy + pr * 1.4 - 2)], fill=BLK)
    # kalkik kalin kaslar: ic uc (buruna dogru) yukari
    d.line([k(448, 248), k(495, 218), k(568, 200)], fill=BLK, width=17 * SS, joint="curve")
    d.line([k(655, 214), k(715, 226), k(745, 262)], fill=BLK, width=17 * SS, joint="curve")
    # alin: duzensiz mavi cizgiler
    for pts in [[(455, 160), (520, 150), (600, 158)], [(560, 140), (630, 133), (700, 142)],
                [(470, 180), (540, 172), (610, 179)], [(590, 164), (650, 160), (705, 168)]]:
        d.line([k(x, y) for x, y in pts], fill=BLUE, width=5 * SS, joint="curve")
    # O agiz
    d.ellipse([k(585, 505), k(645, 580)], fill=(95, 35, 35, 255), outline=BLK, width=6 * SS)
    # damlalar: basin onunde (sagda), kontur disinda ~20 px
    for x, y, h in [(792, 190, 62), (812, 300, 66), (790, 410, 60)]:
        w = h * 0.62
        d.polygon([k(x, y - h * 0.55), k(x - w / 2, y + h * 0.1), k(x + w / 2, y + h * 0.1)], fill=BLUE)
        d.ellipse([k(x - w / 2, y - w / 2 + h * 0.1), k(x + w / 2, y + w / 2 + h * 0.1)], fill=BLUE)
    big.alpha_composite(L)
    out = big.resize((int(W * 1.4), int(H * 1.4)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    return out


def b_sakin():
    im = Image.open(SRC / "b_src.png").convert("RGBA")
    c = Image.new("RGBA", (im.width + 90, im.height), (0, 0, 0, 0))
    c.alpha_composite(im, (45, 0))
    return enlarge(c, 1.5)


if __name__ == "__main__":
    a_sakin().save(HERE / "a_sakin.png")
    a_sok().save(HERE / "a_sok.png")
    b_sakin().save(HERE / "b_sakin.png")
    print("ok")
