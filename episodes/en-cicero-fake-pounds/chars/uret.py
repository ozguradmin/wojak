"""en-cicero-fake-pounds karakterleri:  python episodes/en-cicero-fake-pounds/chars/uret.py

A (sol, uşak rolü, kurgu): wojakland bow_tie_suit_wojak (papyon, yelek; 694x635) -> a_sakin.png (değişmedi, yanlara pad).
A ters köşe (a_sok.png, aynı kutu): iri yuvarlak göz + küçük göz bebeği (sola bakar, PNG'nin kendi yönü), kalkık kaşlar,
"O" ağız, alında mavi çizgiler (yalnız ten bölgesine), başın dışında ter damlaları. Siluet ve kıyafet aynı.
B (sağ, Alman ajan rolü, kurgu): wojakland grey_suit_wojak (gri takım; 900x870) -> b_sakin.png (değişmedi, pad).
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
SHADE = (233, 242, 239, 255)  # kaynak PNG'deki sag yanak/alin golge rengi


def draw_layer(base, fn):
    W, H = base.size
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    kit_varyant.SS = SS
    fn(d, lambda x, y: (x * SS, y * SS))
    return Image.alpha_composite(base, L.resize((W, H), Image.LANCZOS))


def erase(base, polys, shade=False):
    """Poligon icindeki cizgileri (koyu pikseller) komsu ten rengiyle doldurur (cv2.inpaint): golge sinirini bozmaz."""
    import cv2
    a = np.array(base)
    pm = np.zeros(a.shape[:2], np.uint8)
    for p in polys:
        m = Image.new("L", base.size, 0)
        ImageDraw.Draw(m).polygon(p, fill=255)
        pm |= (np.array(m) > 0).astype(np.uint8)
    dark = (a[..., :3].min(-1) < 226) & (a[..., 3] > 0) & (pm > 0)
    dark = cv2.dilate(dark.astype(np.uint8) * 255, np.ones((7, 7), np.uint8))
    dark[pm == 0] = 0
    rgb = cv2.inpaint(np.ascontiguousarray(a[..., :3]), dark, 5, cv2.INPAINT_TELEA)
    out = a.copy()
    out[..., :3] = np.where((dark > 0)[..., None], rgb, a[..., :3])
    return Image.fromarray(out)


UPPER = [(135, 92), (360, 92), (372, 150), (372, 246), (150, 246), (125, 200), (125, 140)]
MOUTH = [(160, 328), (290, 328), (290, 376), (160, 376)]


def a_sok(base):
    im = erase(base, [UPPER, MOUTH], shade=True)

    def f(d, k):
        for cx, cy, r in [(165, 200, 34), (290, 196, 31)]:
            d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=6 * SS)
            d.ellipse([k(cx - 26, cy - 2), k(cx - 6, cy + 20)], fill=BLK)
        d.line([k(118, 150), k(160, 126), k(212, 112)], fill=BLK, width=9 * SS, joint="curve")
        d.line([k(250, 112), k(300, 124), k(352, 152)], fill=BLK, width=9 * SS, joint="curve")
        d.ellipse([k(200, 330), k(252, 392)], fill=(70, 25, 25, 255), outline=BLK, width=7 * SS)
    out = draw_layer(im, f)
    W, H = base.size
    a = np.array(base)
    skin = (a[..., :3].min(-1) > 225) & (a[..., 3] > 0)
    fore = np.zeros(skin.shape, bool)
    fore[30:100, 150:360] = True
    fore &= skin
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    for x, dx, y0, y1 in [(175, 3, 46, 94), (220, -3, 40, 92), (265, 3, 40, 92), (310, -3, 46, 96)]:
        d.line([(x * SS, y0 * SS), ((x + dx) * SS, y1 * SS)], fill=BLUE, width=8 * SS)
    L = L.resize((W, H), Image.LANCZOS)
    la = np.array(L)
    la[..., 3] = np.where(fore, la[..., 3], 0)
    out = Image.alpha_composite(out, Image.fromarray(la))

    def g(d, k):
        for xn, yn, r in [(55, 150, 12), (38, 235, 11), (62, 320, 10)]:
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
    pad(a_sok(a)).save(HERE / "a_sok.png")
    b = Image.open(HERE / "src/b_src.png").convert("RGBA")
    pad(b).save(HERE / "b_sakin.png")
