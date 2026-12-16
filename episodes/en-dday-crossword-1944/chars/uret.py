"""en-dday-crossword-1944 karakterleri:  python episodes/en-dday-crossword-1944/chars/uret.py

A (sol, MI5 subayi rolu, kurgu): wojakland 'Reporter Wojak' (447x464, fotr sapkali duz cizim), 3x LANCZOS + UnsharpMask -> a_sakin.png. Dosya saga bakar.
B (sag, ust rutbeli yetkili rolu, kurgu): wojakland 'English Wojak' (970x987), 2x -> b_sakin.png. Dosya saga bakar.
b_sok.png (ters kose, ayni kutu): goz/kas/agiz silinir, iri yuvarlak goz + kucuk goz bebegi, kalkik kalin kaslar, 'O' agiz,
  alinda mavi cizgiler, basin disinda ter damlalari. Koordinatlar kaynak (1x) piksel duzleminde; F ile carpilir.
"""
from __future__ import annotations
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import kit_varyant  # noqa: E402

F = 2
SS = 2
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)


def up(im: Image.Image, f: int = F) -> Image.Image:
    im = im.resize((im.width * f, im.height * f), Image.LANCZOS)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    return Image.merge("RGBA", (*rgb.split(), im.split()[3]))


def sil_kutu(im, box, fill=WHT, protect_big=40000):
    a = np.array(im)
    dark = (a[..., :3].sum(-1) < 420) & (a[..., 3] > 0)
    lab, n = ndi.label(dark)
    areas = ndi.sum(dark, lab, range(1, n + 1))
    big = np.isin(lab, [i + 1 for i, v in enumerate(areas) if v > protect_big])
    protect = ndi.binary_dilation(big, iterations=4)
    x0, y0, x1, y1 = [v * F for v in box]
    zone = np.zeros(dark.shape, bool)
    zone[y0:y1, x0:x1] = True
    kill = ndi.binary_dilation(dark & zone, iterations=3) & zone & ~protect & (a[..., 3] > 0)
    a[kill] = fill
    return Image.fromarray(a)


def b_sok(base):
    im = base.copy()
    for box in [(465, 325, 625, 428), (680, 335, 795, 432), (565, 582, 720, 612)]:
        im = sil_kutu(im, box)
    W, H = im.size
    Ly = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(Ly)
    k = lambda x, y: (x * F * SS, y * F * SS)
    w = lambda v: v * F * SS
    # iri yuvarlak goz + kucuk goz bebegi (dosya saga bakar: bebekler sagda)
    for cx, cy, r in [(545, 388, 58), (730, 398, 54)]:
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=int(w(5)))
        d.ellipse([k(cx + 4, cy - 12), k(cx + 34, cy + 18)], fill=BLK)
    # kalkik kalin kaslar (ic uclar burna dogru yukari)
    d.line([k(470, 335), k(530, 305), k(610, 280)], fill=BLK, width=int(w(9)), joint="curve")
    d.line([k(680, 288), k(740, 308), k(795, 345)], fill=BLK, width=int(w(9)), joint="curve")
    # O agiz
    d.ellipse([k(598, 588), k(668, 668)], fill=(70, 25, 25, 255), outline=BLK, width=int(w(5)))
    # alinda mavi ter cizgileri
    for pts, wd in [
        ([(500, 212), (505, 226), (499, 240), (503, 254)], 6),
        ([(550, 205), (556, 222), (549, 238), (554, 256)], 5),
        ([(610, 200), (605, 216), (612, 232), (607, 250)], 6),
        ([(665, 206), (671, 222), (664, 238), (669, 256)], 5),
        ([(720, 218), (715, 232), (722, 246), (717, 262)], 6),
    ]:
        d.line([k(x, y) for x, y in pts], fill=BLUE, width=int(w(wd)), joint="curve")
    kit_varyant.SS = SS
    for xn, yn, r in [(850, 400, 11), (868, 500, 10), (856, 600, 9)]:
        kit_varyant._drop(d, xn * F, yn * F, r * F)
    Ly = Ly.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, Ly)


if __name__ == "__main__":
    a = up(Image.open(HERE / "src/src_reporter.png").convert("RGBA"), 3)
    a.save(HERE / "a_sakin.png")
    b = up(Image.open(HERE / "src/src_english_wojak.png").convert("RGBA"))
    b.save(HERE / "b_sakin.png")
    b_sok(b).save(HERE / "b_sok.png")
