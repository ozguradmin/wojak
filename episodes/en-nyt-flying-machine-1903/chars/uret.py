"""en-nyt-flying-machine-1903 karakterleri:  python episodes/en-nyt-flying-machine-1903/chars/uret.py

A (sol, 1903 gazete yazi isleri muduru rolu, kurgu): wojakland 'Gentleman Wojak' (492x426), 2x LANCZOS + UnsharpMask -> a_sakin.png.
  a_sok.png (ters kose, ayni kutu): goz/kas/agiz silinir, iri yuvarlak goz + kucuk goz bebegi, kalkik kalin kaslar, "O" agiz,
  alinda mavi cizgiler, basin disinda ter damlalari. Dosya sola bakar (burun ve goz bebekleri solda).
B (sag, muhabir rolu, kurgu): wojakland 'Victorian Man Wojak' (1207x1400). Silindir sapkadaki 'ChrisClipArt' filigrani silindi
  (sapka ici medyan suzgec, kenar cizgisi korunur) -> b_sakin.png (1x). Dosya sola bakar.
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
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)


def up(im: Image.Image, f: int = 2) -> Image.Image:
    im = im.resize((im.width * f, im.height * f), Image.LANCZOS)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    return Image.merge("RGBA", (*rgb.split(), im.split()[3]))


def pad(im: Image.Image, top: int = 0, left: int = PAD, right: int = PAD) -> Image.Image:
    out = Image.new("RGBA", (im.width + left + right, im.height + top), (0, 0, 0, 0))
    out.alpha_composite(im, (left, top))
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
    for box in [(495, 270, 670, 400), (725, 255, 850, 390), (430, 165, 800, 275), (560, 575, 775, 705)]:
        im = sil_kutu(im, box)
    W, H = im.size
    Ly = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(Ly)
    k = lambda x, y: (x * SS, y * SS)
    # iri yuvarlak goz + kucuk goz bebegi (dosya sola bakar: bebekler solda); cizgi kalinligi normal yuzle ayni (~7 px)
    for cx, cy, r in [(585, 340, 56), (790, 330, 52)]:
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=7 * SS)
        d.ellipse([k(cx - 36, cy - 14), k(cx - 6, cy + 16)], fill=BLK)
    # kalkik kalin kaslar (ic uclar burna dogru yukari)
    d.line([k(465, 245), k(540, 215), k(630, 192)], fill=BLK, width=8 * SS, joint="curve")
    d.line([k(715, 188), k(780, 205), k(840, 235)], fill=BLK, width=8 * SS, joint="curve")
    # O agiz
    d.ellipse([k(622, 600), k(712, 705)], fill=(70, 25, 25, 255), outline=BLK, width=7 * SS)
    # alinda mavi ter cizgileri: duzensiz, hafif S kivrimli, uclari kancali, boylari farkli
    for pts, w in [
        ([(488, 112), (494, 128), (487, 144), (492, 160), (503, 166)], 8),
        ([(556, 100), (563, 120), (555, 140), (562, 164)], 7),
        ([(626, 96), (620, 112), (629, 132), (622, 152), (612, 158)], 9),
        ([(690, 104), (697, 122), (689, 140), (696, 158)], 7),
        ([(752, 116), (746, 132), (755, 146), (748, 160), (758, 168)], 8),
    ]:
        d.line([k(x, y) for x, y in pts], fill=BLUE, width=w * SS, joint="curve")
    kit_varyant.SS = SS
    # damlalar kafa konturuna yapisik
    for xn, yn, r in [(246, 345, 14), (268, 440, 13), (296, 535, 12)]:
        kit_varyant._drop(d, xn, yn, r)
    Ly = Ly.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, Ly)


def b_temiz() -> Image.Image:
    im = Image.open(HERE / "src/b_victorian_man_wojak.png").convert("RGBA")
    a = np.array(im).astype(float)
    rgb, al = a[..., :3], a[..., 3]
    lum = rgb.mean(-1)
    dark = (lum < 75) & (al > 200)
    dark[640:, :] = False
    lab, n = ndi.label(dark)
    areas = ndi.sum(dark, lab, range(1, n + 1))
    hat = lab == (1 + int(np.argmax(areas)))
    inner = ndi.binary_erosion(hat, iterations=14)
    out = a.copy()
    for c in range(3):
        ch = rgb[..., c].copy()
        out[..., c] = np.where(inner, ndi.median_filter(ch, size=41), ch)
    return Image.fromarray(out.astype("uint8"))


if __name__ == "__main__":
    a = up(Image.open(HERE / "src/a_gentleman_wojak.png").convert("RGBA"))
    pad(a, top=200).save(HERE / "a_sakin.png")
    pad(a_sok(a), top=200).save(HERE / "a_sok.png")
    pad(b_temiz().resize((1207 * 2 // 3, 1400 * 2 // 3), Image.LANCZOS), left=40, right=200).save(HERE / "b_sakin.png")
