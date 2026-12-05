"""en-nazi-saboteur-fbi karakterleri:  python episodes/en-nazi-saboteur-fbi/chars/uret.py

A (sol, 'Dasch' rolu, kurgu): hf clayshoaf/Wojaks 5_Front_Wojak/13380 'Businessman Wojak' (500x500). Kafa tepesi kutuphanede kesik:
  ustte yay cizilip kapatilir; zeytin/kahverengi gomlek (SA gomlegi sanilir) beyaza boyanir (bagli bolge); 2x LANCZOS + UnsharpMask.
  -> a_sakin.png. a_sok.png (ters kose, ayni kutu): goz/kas/agiz silinir; gozluk korunarak iri yuvarlak goz + kucuk goz bebegi,
  kalkik kalin kaslar, "O" agiz, alinda mavi cizgiler, basin disinda ter damlalari. Dosya sola bakar (goz bebekleri solda).
B (sag, FBI gorevlisi rolu, kurgu): hf 5_Tired_Wojak/10397 'Tired businessman with smoking cigarette' (531x490), 2x. Dosya saga bakar.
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

SS = 4
PAD = 70
TOP = 44
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)


def a_taban500() -> Image.Image:
    src = Image.open(HERE / "src/a_front_wojak_13380.png").convert("RGBA")
    W, H = src.size
    im = Image.new("RGBA", (W, H + TOP), (0, 0, 0, 0))
    im.alpha_composite(src, (0, TOP))
    # gomlegi boya: zeytin pikseller (R-B>35) -> beyaz, parlaklik korunur
    a = np.array(im).astype(float)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    shirt = (r - b > 30) & (r > 55) & (g > 50) & (al > 0)
    lab, n = ndi.label(shirt)
    areas = ndi.sum(shirt, lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i, v in enumerate(areas) if v > 120])
    k = np.clip(r / 143.0, 0, 1.15)
    for c in range(3):
        a[..., c] = np.where(keep, np.clip(236 * k + 8, 0, 255), a[..., c])
    im = Image.fromarray(a.astype("uint8"))
    # kafa tepesi: ust kenarda (y=TOP) kesik kontur, yay ile kapat
    S = 4
    L = Image.new("RGBA", (W * S, (H + TOP) * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    cx, hw, pk = 243.5, 76.0, 17.0
    pts = []
    for i in range(0, 101):
        x = cx - hw + 2 * hw * i / 100
        y = TOP + 6 - pk * (1 - ((x - cx) / hw) ** 2)
        pts.append((x * S, y * S))
    d.polygon(pts + [((cx + hw) * S, (TOP + 6) * S), ((cx - hw) * S, (TOP + 6) * S)], fill=WHT)
    d.line(pts, fill=BLK, width=7 * S, joint="curve")
    L = L.resize((W, H + TOP), Image.LANCZOS)
    return Image.alpha_composite(im, L)


def up(im: Image.Image, f: int = 2) -> Image.Image:
    im = im.resize((im.width * f, im.height * f), Image.LANCZOS)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    return Image.merge("RGBA", (*rgb.split(), im.split()[3]))


def pad(im: Image.Image) -> Image.Image:
    out = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    out.alpha_composite(im, (PAD, 0))
    return out


def sil_kutu(im: Image.Image, box, protect_big: int = 9000) -> Image.Image:
    a = np.array(im)
    dark = (a[..., :3].sum(-1) < 420) & (a[..., 3] > 0)
    lab, n = ndi.label(dark)
    areas = ndi.sum(dark, lab, range(1, n + 1))
    big = np.isin(lab, [i + 1 for i, v in enumerate(areas) if v > protect_big])
    protect = ndi.binary_dilation(big, iterations=4)
    x0, y0, x1, y1 = box
    zone = np.zeros(dark.shape, bool)
    zone[y0:y1, x0:x1] = True
    kill = ndi.binary_dilation(dark & zone, iterations=3) & zone & ~protect & (a[..., 3] > 0)
    a[kill] = WHT
    # gozluk cam golgesi (acik gri) de silinsin
    light = (a[..., :3].min(-1) > 225) & (a[..., :3].max(-1) < 252) & zone & (a[..., 3] > 0)
    a[light] = WHT
    return Image.fromarray(a)


def a_sok(base: Image.Image) -> Image.Image:
    """base: 2x ve ustten TOP*2 pay (pad'siz). Koordinatlar 2x duzleminde."""
    im = base.copy()
    sc = 2
    T = TOP * sc
    for box in [(200, T + 200, 460, T + 290), (500, T + 190, 800, T + 300), (160, T + 90, 840, T + 200), (360, T + 590, 650, T + 680)]:
        im = sil_kutu(im, box)
    W, H = im.size
    Ly = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(Ly)
    k = lambda x, y: (x * SS, (y + T) * SS)
    # gozluk (ince cizgi), iri goz + kucuk goz bebegi (dosya sola bakar)
    eyes = [(345, 345), (630, 345)]
    FR = (45, 45, 45, 255)
    for cx, cy in eyes:
        r = 62
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=9 * SS)
        d.ellipse([k(cx - 40, cy - 14), k(cx - 8, cy + 18)], fill=BLK)
        R = 78
        d.ellipse([k(cx - R, cy - R + 8), k(cx + R, cy + R + 8)], outline=FR, width=4 * SS)
    d.line([k(429, 345), k(546, 345)], fill=FR, width=4 * SS)
    d.line([k(261, 335), k(210, 320), k(190, 296)], fill=FR, width=4 * SS)
    d.line([k(714, 335), k(780, 318), k(808, 290)], fill=FR, width=4 * SS)
    # kalkik kalin kaslar (ic uclar burna dogru yukari)
    d.line([k(235, 240), k(300, 214), k(400, 190)], fill=BLK, width=11 * SS, joint="curve")
    d.line([k(590, 190), k(690, 214), k(752, 240)], fill=BLK, width=11 * SS, joint="curve")
    # O agiz
    d.ellipse([k(432, 616), k(540, 720)], fill=(70, 25, 25, 255), outline=BLK, width=10 * SS)
    # alinda mavi cizgiler
    for x, y in [(420, 70), (470, 62), (520, 62), (570, 70)]:
        pass
    for x, y in [(380, 120), (440, 112), (500, 110), (560, 112), (620, 120)]:
        d.line([k(x, y), k(x + 3, y + 46)], fill=BLUE, width=9 * SS)
    kit_varyant.SS = SS
    for xn, yn, r in [(92, 300, 15), (96, 430, 14), (130, 560, 13)]:
        kit_varyant._drop(d, xn, yn + T, r)
    Ly = Ly.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, Ly)


if __name__ == "__main__":
    a = up(a_taban500())
    pad(a).save(HERE / "a_sakin.png")
    pad(a_sok(a)).save(HERE / "a_sok.png")
    b = up(Image.open(HERE / "src/b_tired_wojak_10397.png").convert("RGBA"))
    pad(b).save(HERE / "b_sakin.png")
