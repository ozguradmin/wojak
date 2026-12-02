"""en-elser-1939 karakterleri:  python episodes/en-elser-1939/chars/uret.py

A (sol, gazeteci rolu, kurgu): wl:reporter_wojak (447x464; fedora, kahverengi ceket) -> a_sakin.png (2x LANCZOS + UnsharpMask, yanlara pay).
B (sag, salon gorevlisi rolu, kurgu): wl:grey_suit_wojak (900x870; duz cizgi, gri takim) -> b_sakin.png (yanlara pay);
b_sok.png (ters kose, ayni kutu): alin kirisikligi, eski gozler ve agiz silinir; iri yuvarlak goz + kucuk goz bebegi,
kalkik kalin kaslar, "O" agiz, alinda mavi cizgiler, basin disinda ter damlalari. Siluet ve kiyafet ayni.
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
    """box icindeki koyu cizgileri ten rengiyle siler; buyuk baglantili bilesenlere (yuz konturu, sac) dokunmaz."""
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


def sok(base: Image.Image) -> Image.Image:
    im = base.copy()
    for box in [(400, 140, 740, 262), (450, 262, 590, 360), (630, 262, 760, 365), (530, 490, 690, 540)]:
        im = sil_kutu(im, box)
    W, H = im.size
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    k = lambda x, y: (x * SS, y * SS)
    # iri goz + kucuk goz bebegi (dosya saga bakar)
    for cx, cy, r in [(512, 316, 42), (697, 322, 40)]:
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=6 * SS)
        d.ellipse([k(cx + 8, cy - 7), k(cx + 26, cy + 11)], fill=BLK)
    # kalkik kalin kaslar (ic uclari burna dogru yukari)
    d.line([k(448, 262), k(500, 236), k(570, 214)], fill=BLK, width=9 * SS, joint="curve")
    d.line([k(640, 214), k(700, 238), k(752, 266)], fill=BLK, width=9 * SS, joint="curve")
    # O agiz
    d.ellipse([k(566, 506), k(626, 580)], fill=(70, 25, 25, 255), outline=BLK, width=7 * SS)
    # alinda mavi cizgiler
    for x, y in [(450, 150), (495, 142), (545, 138), (595, 140), (645, 146), (690, 156)]:
        d.line([k(x, y), k(x + 2, y + 40)], fill=BLUE, width=10 * SS)
    kit_varyant.SS = SS
    for xn, yn, r in [(835, 330, 13), (845, 410, 12), (825, 490, 11)]:
        kit_varyant._drop(d, xn, yn, r)
    L = L.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, L)


if __name__ == "__main__":
    a = Image.open(HERE / "src/reporter_wojak.png").convert("RGBA")
    a = a.resize((a.width * 2, a.height * 2), Image.LANCZOS)
    rgb = a.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    a = Image.merge("RGBA", (*rgb.split(), a.split()[3]))
    pad(a).save(HERE / "a_sakin.png")
    b = Image.open(HERE / "src/grey_suit_wojak.png").convert("RGBA")
    pad(b).save(HERE / "b_sakin.png")
    pad(sok(b)).save(HERE / "b_sok.png")
