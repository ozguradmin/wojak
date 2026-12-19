"""en-blood-crown-jewels-1671 karakterleri:  python episodes/en-blood-crown-jewels-1671/chars/uret.py

A (sol, Blood rolu, kurgu): wojakland pilgrim_craig (siyah sapka, beyaz yaka; 680x634) -> a_sakin.png (2x LANCZOS + UnsharpMask, yanlara pay).
B (sag, Kule muhafizi rolu, kurgu): wojakland Medieval_Man (yasli, zirh yelegi; 575x565) -> b_sakin.png (2x) ve b_sok.png
(ters kose, ayni kutu): iri yuvarlak goz + kucuk goz bebegi, kalkik kalin kaslar, "O" agiz, alinda mavi cizgiler (yalniz ten bolgesine),
basin disinda ter damlalari. Siluet ve kiyafet ayni.
"""
from __future__ import annotations
import sys
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import kit_varyant  # noqa: E402

SS = 3
PAD = 80
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)
SKIN = (255, 255, 255, 255)


def up2(im: Image.Image) -> Image.Image:
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(2, 60, 2))


def pad(im: Image.Image) -> Image.Image:
    out = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    out.alpha_composite(im, (PAD, 0))
    return out


def sil_kutu(im: Image.Image, box) -> Image.Image:
    a = np.array(im)
    dark = (a[..., :3].sum(-1) < 330) & (a[..., 3] > 0)
    lab, n = ndi.label(dark)
    areas = ndi.sum(dark, lab, range(1, n + 1))
    big = np.isin(lab, [i + 1 for i, v in enumerate(areas) if v > 9000])
    protect = ndi.binary_dilation(big, iterations=4)
    x0, y0, x1, y1 = box
    zone = np.zeros(dark.shape, bool)
    zone[y0:y1, x0:x1] = True
    kill = ndi.binary_dilation(dark & zone, iterations=3) & zone & ~protect & (a[..., 3] > 0)
    a[kill] = SKIN
    return Image.fromarray(a)


def draw_layer(base: Image.Image, fn) -> Image.Image:
    W, H = base.size
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    kit_varyant.SS = SS
    fn(d, lambda x, y: (x * SS, y * SS))
    return Image.alpha_composite(base, L.resize((W, H), Image.LANCZOS))


EYES = [(555, 395, 705, 485), (795, 405, 920, 495)]
BROWS = (530, 318, 930, 400)
MOUTH = (630, 660, 880, 740)


def sok(base: Image.Image) -> Image.Image:
    im = base
    for box in EYES + [BROWS, MOUTH, (505, 185, 930, 312)]:
        im = sil_kutu(im, box)
    a = np.array(base)
    skin = (a[..., :3].min(-1) > 235) & (a[..., 3] > 0)
    fore = np.zeros(skin.shape, bool)
    fore[150:315, 505:935] = True
    fore &= skin

    def f(d, k):
        for cx, cy, r in [(625, 440, 52), (862, 452, 46)]:
            d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=7 * SS)
            d.ellipse([k(cx + 8, cy - 4), k(cx + 28, cy + 16)], fill=BLK)
        d.line([k(550, 372), k(615, 340), k(700, 322)], fill=BLK, width=11 * SS, joint="curve")
        d.line([k(790, 330), k(860, 345), k(925, 385)], fill=BLK, width=11 * SS, joint="curve")
        d.ellipse([k(715, 668), k(795, 765)], fill=(70, 25, 25, 255), outline=BLK, width=8 * SS)
    out = draw_layer(im, f)
    W, H = base.size
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    for x, dx, y0, y1 in [(560, 4, 215, 305), (625, -3, 200, 300), (700, 3, 195, 295), (775, -3, 200, 300), (850, 3, 215, 300)]:
        d.line([(x * SS, y0 * SS), ((x + dx) * SS, y1 * SS)], fill=BLUE, width=11 * SS)
    L = L.resize((W, H), Image.LANCZOS)
    la = np.array(L)
    la[..., 3] = np.where(fore, la[..., 3], 0)
    out = Image.alpha_composite(out, Image.fromarray(la))

    def g(d, k):
        for xn, yn, r in [(1010, 400, 15), (1030, 490, 14), (1005, 580, 13)]:
            kit_varyant._drop(d, xn, yn, r)
    return draw_layer(out, g)


if __name__ == "__main__":
    a = Image.open(HERE / "src/blood_a_src.png").convert("RGBA")
    pad(up2(a)).save(HERE / "a_sakin.png")
    b = up2(Image.open(HERE / "src/warder_src.png").convert("RGBA"))
    pad(b).save(HERE / "b_sakin.png")
    pad(sok(b)).save(HERE / "b_sok.png")
