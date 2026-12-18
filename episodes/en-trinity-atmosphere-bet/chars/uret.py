"""en-trinity-atmosphere-bet karakterleri:  python episodes/en-trinity-atmosphere-bet/chars/uret.py

A (sol, bilim insani rolu, kurgu): HF clayshoaf/Wojaks 5_Oomer/14699 ("Doctor", lab onlugu, koruyucu gozluk; 1028x946) -> a_sakin.png (yanlara pay).
B (sag, subay/gozlemci rolu, kurgu): wojakland 1950s_businessman_wojak (1243x1400; fedora, takim) -> b_sakin.png (sirtik agiz silinip
kaygili duz agiz; yanlara pay) ve b_sok.png (ters kose, ayni kutu): iri yuvarlak goz + kucuk goz bebegi, kalkik kalin kaslar,
"O" agiz, alinda mavi cizgiler (yalniz sapkanin altindaki ten bolgesine), basin disinda ter damlalari. Siluet ve kiyafet ayni.
"""
from __future__ import annotations
import sys
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import kit_varyant  # noqa: E402

SS = 3
PAD = 60
SKIN = (255, 255, 255, 255)
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)


def pad(im: Image.Image) -> Image.Image:
    out = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    out.alpha_composite(im, (PAD, 0))
    return out


def sil_kutu(im: Image.Image, box: tuple[int, int, int, int]) -> Image.Image:
    """box icindeki koyu cizgileri ten rengiyle siler; buyuk baglantili bilesenlere (yuz konturu) dokunmaz."""
    a = np.array(im)
    dark = (a[..., :3].sum(-1) < 330) & (a[..., 3] > 0)
    lab, n = ndi.label(dark)
    areas = ndi.sum(dark, lab, range(1, n + 1))
    big = np.isin(lab, [i + 1 for i, v in enumerate(areas) if v > 6000])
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


MOUTH = (590, 690, 950, 850)
EYES = [(615, 500, 775, 585), (865, 505, 990, 600)]


def sakin(base: Image.Image) -> Image.Image:
    im = sil_kutu(base, MOUTH)

    def f(d, k):  # kaygili, hafif dalgali duz agiz
        d.line([k(700, 770), k(760, 758), k(830, 776), k(900, 762)], fill=BLK, width=7 * SS, joint="curve")
    return draw_layer(im, f)


def sok(base: Image.Image) -> Image.Image:
    im = sil_kutu(base, MOUTH)
    for box in EYES + [(560, 425, 1010, 500)]:
        im = sil_kutu(im, box)
    a = np.array(base)
    skin = (a[..., :3].min(-1) > 235) & (a[..., 3] > 0)
    fore = np.zeros(skin.shape, bool)
    fore[425:520, 560:1010] = True
    fore &= skin

    def f(d, k):
        for cx, cy, r in [(695, 552, 50), (926, 560, 46)]:
            d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=7 * SS)
            d.ellipse([k(cx + 10, cy - 6), k(cx + 30, cy + 14)], fill=BLK)
        d.line([k(620, 520), k(680, 492), k(760, 470)], fill=BLK, width=10 * SS, joint="curve")
        d.line([k(860, 472), k(930, 492), k(995, 530)], fill=BLK, width=10 * SS, joint="curve")
        d.ellipse([k(775, 725), k(850, 815)], fill=(70, 25, 25, 255), outline=BLK, width=8 * SS)
    out = draw_layer(im, f)
    # alin cizgileri: yalniz sapkanin altinda gorunen ten bolgesine
    W, H = base.size
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    for x, dx, y1 in [(600, 4, 495), (668, -2, 505), (745, 3, 490), (820, -3, 500), (895, 2, 492), (962, -4, 498)]:
        d.line([(x * SS, 425 * SS), ((x + dx) * SS, y1 * SS)], fill=BLUE, width=11 * SS)
    L = L.resize((W, H), Image.LANCZOS)
    la = np.array(L)
    la[..., 3] = np.where(fore, la[..., 3], 0)
    out = Image.alpha_composite(out, Image.fromarray(la))

    def g(d, k):
        for xn, yn, r in [(1075, 560, 14), (1090, 650, 13), (1070, 740, 12)]:
            kit_varyant._drop(d, xn, yn, r)
    return draw_layer(out, g)


if __name__ == "__main__":
    a = Image.open(HERE / "src/trn_sci.png").convert("RGBA")
    arr = np.array(a)
    lab, n = ndi.label(arr[..., 3] > 0)
    keep = np.argmax(ndi.sum(arr[..., 3] > 0, lab, range(1, n + 1))) + 1
    arr[lab != keep] = 0  # kaynakta kafanin sagindaki serseri benekler
    pad(Image.fromarray(arr)).save(HERE / "a_sakin.png")
    b = Image.open(HERE / "src/trn_biz.png").convert("RGBA")
    pad(sakin(b)).save(HERE / "b_sakin.png")
    pad(sok(b)).save(HERE / "b_sok.png")
