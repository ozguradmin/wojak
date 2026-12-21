"""en-berlin-wall-schabowski-1989 karakterleri:  python episodes/en-berlin-wall-schabowski-1989/chars/uret.py

A (sol, parti sözcüsü rolü, kurgu): wojakland spanish_businessman_wojak (gri takım, desenli kravat; 953x890) -> a_sakin.png (değişmedi).
B ters köşe (b_sok.png, aynı kutu): iri yuvarlak göz + küçük göz bebeği, kalkık kaşlar, "O" ağız, alında mavi çizgiler
(yalnız ten bölgesine), başın dışında ter damlaları. Siluet ve kıyafet aynı.
B (sağ, muhabir rolü, kurgu): wojakland news_reporter_wojak (lacivert takım, mikrofon; 1134x1400) -> b_sakin.png (göğüsten kesilir).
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


def draw_layer(base, fn):
    W, H = base.size
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    kit_varyant.SS = SS
    fn(d, lambda x, y: (x * SS, y * SS))
    return Image.alpha_composite(base, L.resize((W, H), Image.LANCZOS))


def erase(base, polys):
    im = base.copy()
    d = ImageDraw.Draw(im)
    for p in polys:
        d.polygon(p, fill=WHT)
    a = np.array(base)
    outside = ndi.label(a[..., 3] < 10)[0]
    border = set(np.unique(np.concatenate([outside[0], outside[-1], outside[:, 0], outside[:, -1]]))) - {0}
    out_mask = np.isin(outside, list(border))
    ring = ndi.binary_dilation(out_mask, iterations=14) & ~out_mask
    b = np.array(im)
    b[ring] = a[ring]
    return Image.fromarray(b)


# yüz içi silinecek bölgeler (kaş + göz + alın çizgileri; burun altı + ağız)
UPPER = [(445, 175), (765, 175), (790, 260), (790, 395), (700, 395), (600, 395), (455, 395), (430, 300)]
MOUTH = [(450, 470), (700, 470), (705, 560), (660, 610), (590, 625), (520, 605), (470, 540)]


def sok(base):
    im = erase(base, [UPPER, MOUTH])

    def f(d, k):
        for cx, cy, r in [(545, 335, 52), (722, 340, 48)]:
            d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=8 * SS)
            d.ellipse([k(cx + 6, cy - 2), k(cx + 30, cy + 24)], fill=BLK)
        d.line([k(470, 262), k(540, 232), k(610, 216)], fill=BLK, width=12 * SS, joint="curve")
        d.line([k(665, 218), k(725, 236), k(775, 268)], fill=BLK, width=12 * SS, joint="curve")
        d.ellipse([k(560, 505), k(650, 600)], fill=(70, 25, 25, 255), outline=BLK, width=9 * SS)
    out = draw_layer(im, f)
    W, H = base.size
    a = np.array(base)
    skin = (a[..., :3].min(-1) > 235) & (a[..., 3] > 0)
    fore = np.zeros(skin.shape, bool)
    fore[110:205, 470:760] = True
    fore &= skin
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    for x, dx, y0, y1 in [(520, 4, 120, 190), (580, -3, 112, 185), (640, 3, 112, 188), (700, -3, 120, 192)]:
        d.line([(x * SS, y0 * SS), ((x + dx) * SS, y1 * SS)], fill=BLUE, width=10 * SS)
    L = L.resize((W, H), Image.LANCZOS)
    la = np.array(L)
    la[..., 3] = np.where(fore, la[..., 3], 0)
    out = Image.alpha_composite(out, Image.fromarray(la))

    def g(d, k):
        for xn, yn, r in [(850, 250, 16), (872, 345, 15), (845, 440, 14)]:
            kit_varyant._drop(d, xn, yn, r)
    return draw_layer(out, g)


# --- B ters köşe yüzü (muhabir, aynı kutu) ---
B_UPPER = [(530, 100), (790, 100), (822, 190), (832, 300), (560, 302), (492, 300), (478, 200)]
B_MOUTH = [(620, 372), (780, 372), (785, 432), (720, 440), (650, 428)]


def b_sok(base):
    im = erase(base, [B_UPPER, B_MOUTH])

    def f(d, k):
        for cx, cy, r in [(628, 238, 50), (770, 243, 46)]:
            d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=8 * SS)
            d.ellipse([k(cx + 5, cy - 2), k(cx + 28, cy + 22)], fill=BLK)
        d.line([k(560, 170), k(625, 140), k(690, 126)], fill=BLK, width=12 * SS, joint="curve")
        d.line([k(720, 128), k(775, 142), k(820, 172)], fill=BLK, width=12 * SS, joint="curve")
        d.ellipse([k(676, 382), k(738, 440)], fill=(70, 25, 25, 255), outline=BLK, width=9 * SS)
    out = draw_layer(im, f)
    W, H = base.size
    a = np.array(base)
    skin = (a[..., :3].min(-1) > 235) & (a[..., 3] > 0)
    fore = np.zeros(skin.shape, bool)
    fore[40:125, 560:790] = True
    fore &= skin
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    for x, dx, y0, y1 in [(590, 4, 52, 118), (640, -3, 46, 114), (690, 3, 44, 114), (740, -3, 50, 118)]:
        d.line([(x * SS, y0 * SS), ((x + dx) * SS, y1 * SS)], fill=BLUE, width=10 * SS)
    L = L.resize((W, H), Image.LANCZOS)
    la = np.array(L)
    la[..., 3] = np.where(fore, la[..., 3], 0)
    out = Image.alpha_composite(out, Image.fromarray(la))

    def g(d, k):
        for xn, yn, r in [(905, 190, 16), (925, 285, 15), (895, 380, 14)]:
            kit_varyant._drop(d, xn, yn, r)
    return draw_layer(out, g)


PAD = 60


def pad(im):
    out = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    out.alpha_composite(im, (PAD, 0))
    return out


if __name__ == "__main__":
    a = Image.open(HERE / "src/a_src.png").convert("RGBA")
    pad(a).save(HERE / "a_sakin.png")
    b = Image.open(HERE / "src/b_src.png").convert("RGBA")
    pad(b.crop((0, 0, b.width, 660))).save(HERE / "b_sakin.png")
    pad(b_sok(b).crop((0, 0, b.width, 660))).save(HERE / "b_sok.png")
