"""en-roanoke-croatoan karakterleri:  python episodes/en-roanoke-croatoan/chars/uret.py

A (sol, John White rolu, kurgu): wl:captain_morgan_wojak (984x1016; uzun sac, biyik, kolsuz dublet) -> a_sakin.png (yanlara pay).
B (sag, mürettebat/denizci rolu, kurgu): wl:surprised_conquistador_wojak (780x899; morion kask) -> b_sakin.png (yanlara pay);
b_sok.png (ters kose, ayni kutu): kas/alin kirisikligi/agiz silinir; gozlugun icinde iri yuvarlak goz + kucuk goz bebegi,
kalkik kalin kaslar, "O" agiz, alinda mavi cizgiler, basin disinda ter damlalari. Siluet ve kiyafet ayni.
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
SKIN = (252, 227, 201, 255)
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)


def pad(im: Image.Image) -> Image.Image:
    out = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    out.alpha_composite(im, (PAD, 0))
    return out


def sil_cizgi(im: Image.Image, box: tuple[int, int, int, int]) -> Image.Image:
    """box icindeki kucuk siyah cizgi bilesenlerini ten rengiyle siler (kask/gozluk gibi buyuk bilesenlere dokunmaz)."""
    a = np.array(im)
    dark = (a[..., :3].sum(-1) < 200) & (a[..., 3] > 0)
    lab, n = ndi.label(dark)
    areas = ndi.sum(dark, lab, range(1, n + 1))
    big = np.isin(lab, [i + 1 for i, v in enumerate(areas) if v > 3000])
    protect = ndi.binary_dilation(big, iterations=5)
    x0, y0, x1, y1 = box
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        ys, xs = sl
        if xs.start >= x0 and xs.stop <= x1 and ys.start >= y0 and ys.stop <= y1 and areas[i - 1] <= 3000:
            m = ndi.binary_dilation(lab == i, iterations=2) & ~protect
            a[m & (a[..., 3] > 0)] = SKIN
    return Image.fromarray(a)


def sok(base: Image.Image) -> Image.Image:
    im = base.copy()
    # eski kas/alin kirisikligi (kask ve gozluk cercevesine bagli degiller), agiz cizgisi
    im = sil_cizgi(im, (395, 215, 600, 300))
    im = sil_cizgi(im, (440, 450, 560, 485))
    a = np.array(im)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    zone = (xx > 515 - (yy - 180) * 1.04 + 16) & (xx < 572) & (yy > 226) & (yy < 280) & (a[..., 3] > 0)
    a[zone & (a[..., :3].sum(-1) < 665)] = SKIN
    im = Image.fromarray(a)
    # gozluk camlarinin ici: eski gozleri ten rengiyle sil
    d0 = ImageDraw.Draw(im)
    d0.rectangle([400, 312, 474, 358], fill=SKIN)
    d0.rectangle([546, 316, 609, 366], fill=SKIN)
    W, H = im.size
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    k = lambda x, y: (x * SS, y * SS)
    # iri goz + kucuk goz bebegi (dosya saga bakar)
    for cx, cy, r in [(437, 335, 21), (576, 344, 20)]:
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=4 * SS)
        d.ellipse([k(cx + 4, cy - 4), k(cx + 14, cy + 6)], fill=BLK)
    # kalkik kalin kaslar (ic uclari burna dogru yukari)
    d.line([k(402, 292), k(436, 276), k(472, 254)], fill=BLK, width=7 * SS, joint="curve")
    d.line([k(530, 254), k(566, 276), k(604, 294)], fill=BLK, width=7 * SS, joint="curve")
    # O agiz
    d.ellipse([k(484, 452), k(520, 494)], fill=(70, 25, 25, 255), outline=BLK, width=5 * SS)
    # alinda mavi cizgiler
    for x, y in [(462, 236), (484, 228), (508, 224), (532, 226), (554, 232), (574, 242)]:
        d.line([k(x, y), k(x + 2, y + 30)], fill=BLUE, width=8 * SS)
    kit_varyant.SS = SS
    for xn, yn, r in [(650, 326, 11), (660, 392, 10), (642, 456, 9)]:
        kit_varyant._drop(d, xn, yn, r)
    L = L.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, L)


if __name__ == "__main__":
    a = Image.open(HERE / "src/a_src.png").convert("RGBA")
    pad(a).save(HERE / "a_sakin.png")
    b = Image.open(HERE / "src/b_surp.png").convert("RGBA")
    pad(b).save(HERE / "b_sakin.png")
    pad(sok(b)).save(HERE / "b_sok.png")
