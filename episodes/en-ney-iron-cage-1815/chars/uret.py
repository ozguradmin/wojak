"""en-ney-iron-cage-1815 karakterleri:  python episodes/en-ney-iron-cage-1815/chars/uret.py

A (sol, mareşal rolü, kurgu): wojakland 1800s_soldier_wojak (shako, kırmızı-lacivert ceket; 1116x1400) -> a_sakin.png (değişmedi).
B (sağ, saray mensubu rolü, kurgu): kütüphane 5_Brainlet/1785 (peruk, kırmızı kaftan, kordon; 1498x1400) -> b_sakin.png ve b_sok.png
(ters köşe, aynı kutu): iri yuvarlak göz + küçük göz bebeği, kalkık kalın kaşlar, "O" ağız, alında mavi çizgiler (yalnız ten bölgesine),
başın dışında ter damlaları. Siluet ve kıyafet aynı.
"""
from __future__ import annotations
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import kit_varyant  # noqa: E402

SS = 3
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)


def draw_layer(base: Image.Image, fn) -> Image.Image:
    W, H = base.size
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    kit_varyant.SS = SS
    fn(d, lambda x, y: (x * SS, y * SS))
    return Image.alpha_composite(base, L.resize((W, H), Image.LANCZOS))


def erase(base: Image.Image, polys) -> Image.Image:
    im = base.copy()
    d = ImageDraw.Draw(im)
    for p in polys:
        d.polygon(p, fill=WHT)
    a = np.array(base)
    outside = ndi.label(a[..., 3] < 10)[0]
    border = set(np.unique(np.concatenate([outside[0], outside[-1], outside[:, 0], outside[:, -1]]))) - {0}
    out_mask = np.isin(outside, list(border))
    ring = ndi.binary_dilation(out_mask, iterations=16) & ~out_mask
    b = np.array(im)
    b[ring] = a[ring]
    for x0, y0, x1, y1 in [(1035, 140, 1080, 215), (990, 600, 1014, 645)]:
        b[y0:y1, x0:x1] = a[y0:y1, x0:x1]
    return Image.fromarray(b)


# yüz içi (dış çizgi hariç) silinecek bölgeler
UPPER = [(700, 150), (1040, 150), (1040, 296), (1058, 296), (1062, 405), (700, 405)]
MOUTH = [(700, 398), (1062, 398), (1066, 470), (1040, 545), (985, 600), (940, 620), (880, 615), (800, 565), (720, 480)]


def sok(base: Image.Image) -> Image.Image:
    im = erase(base, [UPPER, MOUTH])

    def f(d, k):
        for cx, cy, r in [(815, 335, 60), (1022, 345, 52)]:
            d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=8 * SS)
            d.ellipse([k(cx + 4, cy - 2), k(cx + 30, cy + 24)], fill=BLK)
        d.line([k(745, 262), k(810, 232), k(895, 214)], fill=BLK, width=11 * SS, joint="curve")
        d.line([k(935, 215), k(990, 238), k(1045, 268)], fill=BLK, width=11 * SS, joint="curve")
        d.line([k(925, 395), k(948, 450), k(915, 472)], fill=BLK, width=7 * SS, joint="curve")
        d.ellipse([k(858, 495), k(952, 600)], fill=(70, 25, 25, 255), outline=BLK, width=9 * SS)
    out = draw_layer(im, f)
    W, H = base.size
    a = np.array(base)
    skin = (a[..., :3].min(-1) > 235) & (a[..., 3] > 0)
    fore = np.zeros(skin.shape, bool)
    fore[140:215, 745:1040] = True
    fore &= skin
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    for x, dx, y0, y1 in [(790, 4, 152, 205), (855, -3, 150, 202), (920, 3, 150, 205), (985, -3, 153, 207)]:
        d.line([(x * SS, y0 * SS), ((x + dx) * SS, y1 * SS)], fill=BLUE, width=10 * SS)
    L = L.resize((W, H), Image.LANCZOS)
    la = np.array(L)
    la[..., 3] = np.where(fore, la[..., 3], 0)
    out = Image.alpha_composite(out, Image.fromarray(la))

    def g(d, k):
        for xn, yn, r in [(1150, 330, 17), (1170, 430, 16), (1145, 530, 15)]:
            kit_varyant._drop(d, xn, yn, r)
    return draw_layer(out, g)


PAD = 60


def pad(im: Image.Image) -> Image.Image:
    out = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    out.alpha_composite(im, (PAD, 0))
    return out


if __name__ == "__main__":
    # A: tüy sorguçu silinir (yüz büyür), göğüsten kesilir
    a = Image.open(HERE / "src/ney_a_src.png").convert("RGBA")
    arr = np.array(a)
    arr[:246, 760:, 3] = 0
    a = Image.fromarray(arr).crop((0, 228, a.width, 1270))
    pad(a).save(HERE / "a_sakin.png")
    # B: göğüsten kesilir (yüz büyür)
    b = Image.open(HERE / "src/courtier_b_src.png").convert("RGBA")
    box = (230, 0, b.width, 980)
    pad(b.crop(box)).save(HERE / "b_sakin.png")
    pad(sok(b).crop(box)).save(HERE / "b_sok.png")
