"""en-cromwell-posthumous karakterleri:  python episodes/en-cromwell-posthumous/chars/uret.py

A (sol, kraliyet gorevlisi rolu, kurgu): wojakland 'Spanish Nobleman Wojak' (634x855; 1600'ler yakali/biyikli). a_sakin.png = kaynak (pad).
  a_sok.png (ters kose, ayni kutu): goz/kas/alin cizgileri silinir; iri yuvarlak goz + kucuk goz bebegi (dosya sola bakar),
  kalkik kalin kaslar, 'O' agiz, alinda mavi cizgiler, basin onunda (solunda) 3 damla.
B (sag, mezarci/isci rolu, kurgu): wojakland 'Peasant Wojak' (552x667). b_sakin.png = kaynak (pad).
A'nin konturu ince() ile 2 px incelttirilir (hakem: B'ye gore kalin).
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

SS = 4
PAD = 90
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)


def ince(im: Image.Image, it: int = 1) -> Image.Image:
    """Kontur cizgisini inceltir: koyu bolgeyi it px asindirir, acilan pikseller en yakin acik pikselin rengini/alfasini alir."""
    a = np.array(im.convert("RGBA"))
    dark = (a[..., :3].astype(int).sum(-1) < 200) & (a[..., 3] > 0)
    er = ndi.binary_erosion(dark, iterations=it)
    gone = dark & ~er
    _, (iy, ix) = ndi.distance_transform_edt(dark, return_indices=True)
    a[gone] = a[iy[gone], ix[gone]]
    return Image.fromarray(a)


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
    return Image.fromarray(a)


def a_sok(base: Image.Image) -> Image.Image:
    im = base.copy()
    for box in [(290, 265, 430, 350), (480, 270, 610, 355), (250, 130, 610, 265)]:
        im = sil_kutu(im, box)
    W, H = im.size
    Ly = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(Ly)
    k = lambda x, y: (x * SS, y * SS)
    # iri goz + kucuk goz bebegi (dosya sola bakar)
    for cx, cy in [(360, 312), (548, 314)]:
        r = 46
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=7 * SS)
        d.ellipse([k(cx - 32, cy - 11), k(cx - 8, cy + 13)], fill=BLK)
    # kalkik kalin kaslar (ic uclar burna dogru yukari)
    d.line([k(268, 262), k(330, 226), k(420, 200)], fill=BLK, width=9 * SS, joint="curve")
    d.line([k(490, 200), k(580, 226), k(628, 262)], fill=BLK, width=9 * SS, joint="curve")
    # O agiz (biyigin altinda)
    d.ellipse([k(424, 522), k(488, 580)], fill=(70, 25, 25, 255), outline=BLK, width=9 * SS)
    # alinda mavi cizgiler
    for x, y in [(300, 118), (362, 108), (425, 104), (488, 108), (550, 118)]:
        d.line([k(x, y), k(x + 3, y + 56)], fill=BLUE, width=9 * SS)
    kit_varyant.SS = SS
    for xn, yn, r in [(46, 250, 15), (40, 355, 14), (62, 460, 13)]:
        kit_varyant._drop(d, xn + PAD * 0, yn, r)
    Ly = Ly.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, Ly)


if __name__ == "__main__":
    a = ince(Image.open(HERE / "src/spanish_noble.png").convert("RGBA"))
    # sok: drop'lar icin sol pay gerekli; once pad, sonra ciz (koordinatlar pad'li duzlemde degil, pad icinde kaydirilir)
    ap = pad(a)
    ap.save(HERE / "a_sakin.png")
    # sok icin ayni pad'li duzlemde ciz: koordinatlara PAD ekle
    import types
    pad_off = PAD
    base = ap
    im = base.copy()
    for box in [(290, 265, 430, 350), (480, 270, 610, 355), (250, 130, 610, 265), (385, 238, 432, 282)]:
        box2 = (box[0] + pad_off, box[1], box[2] + pad_off, box[3])
        im = sil_kutu(im, box2)
    W, H = im.size
    Ly = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(Ly)
    k = lambda x, y: ((x + pad_off) * SS, y * SS)
    for cx, cy in [(360, 312), (548, 314)]:
        r = 46
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=9 * SS)
        d.ellipse([k(cx - 32, cy - 11), k(cx - 8, cy + 13)], fill=BLK)
    d.line([k(268, 262), k(330, 226), k(420, 200)], fill=BLK, width=12 * SS, joint="curve")
    d.line([k(490, 200), k(580, 226), k(628, 262)], fill=BLK, width=12 * SS, joint="curve")
    d.ellipse([k(418, 516), k(494, 584)], fill=(70, 25, 25, 255), outline=BLK, width=7 * SS)
    for x, y in [(300, 118), (362, 108), (425, 104), (488, 108), (550, 118)]:
        d.line([k(x, y), k(x + 3, y + 56)], fill=BLUE, width=9 * SS)
    kit_varyant.SS = SS
    for xn, yn, r in [(46, 250, 15), (40, 355, 14), (62, 460, 13)]:
        kit_varyant._drop(d, xn + pad_off, yn, r)
    Ly = Ly.resize((W, H), Image.LANCZOS)
    Image.alpha_composite(im, Ly).save(HERE / "a_sok.png")
    b = Image.open(HERE / "src/peasant_wojak.png").convert("RGBA")
    ba = np.array(b)
    mx, mn = ba[..., :3].max(-1).astype(int), ba[..., :3].min(-1).astype(int)
    lum = ba[..., :3].astype(int).sum(-1) / 3
    kutu = np.zeros(lum.shape, bool)
    for x0, y0, x1, y1 in [(185, 118, 275, 238), (248, 236, 322, 308), (392, 238, 448, 272)]:
        kutu[y0:y1, x0:x1] = True
    leke = kutu & (ba[..., 3] > 0) & ((mx - mn > 35) | (lum < 130))
    leke = ndi.binary_dilation(leke, iterations=2) & kutu
    _, (iy, ix) = ndi.distance_transform_edt(leke, return_indices=True)
    ba[leke] = ba[iy[leke], ix[leke]]
    b = Image.fromarray(ba)
    pad(b).save(HERE / "b_sakin.png")
