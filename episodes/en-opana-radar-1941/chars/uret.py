"""en-opana-radar-1941 karakterleri:  python episodes/en-opana-radar-1941/chars/uret.py

A (sol, radar operatoru er rolu, kurgu): hf:5_Doomer/13611 'American GI' (640x779; kask, sakal) -> a_sakin.png (yanlara pay). Dosya saga bakar.
B (sag, nobetci teğmen rolu, kurgu): hf:5_Bloomer/3664 'US Soldier' (419x418). 1941'e uymayan ogeler silinir: 101st Airborne kol yamasi,
  madalya/CIB, paraşutçu kep rozeti; binbasi yaprağı -> gumus 1. tegmen cubugu; gogusten kesilir; 2x LANCZOS + UnsharpMask.
  -> b_sakin.png. b_sok.png (ters kose, ayni kutu): eski goz/kas/agiz silinir; iri yuvarlak goz + kucuk goz bebegi (dosya sola bakar),
  kalkik kalin kaslar, "O" agiz, alinda mavi cizgiler, basin disinda ter damlalari. Siluet ve kiyafet ayni. Dosya sola bakar.
"""
from __future__ import annotations
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import kit_varyant  # noqa: E402

SS = 3
PAD = 60
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)
SKIN = (255, 255, 255, 255)
UN = (49, 36, 22, 255)


def pad(im: Image.Image) -> Image.Image:
    out = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    out.alpha_composite(im, (PAD, 0))
    return out


def a_taban() -> Image.Image:
    """Dosya zaten saga bakar; gogusten kesilir, sag omuz kesigi yuvarlatilip konturlanir (duz dikey kenar kalmaz)."""
    im = Image.open(HERE / "src/opana_a_gi.png").convert("RGBA").crop((0, 0, 640, 620))
    S = 4
    W, H = im.size
    m = Image.new("L", (W * S, H * S), 0)
    md = ImageDraw.Draw(m)
    pts = [(0, 0), (W, 0), (W, 468), (606, 468), (614, 500), (617, 540), (618, 620), (0, 620)]
    md.polygon([(x * S, y * S) for x, y in pts], fill=255)
    m = m.resize((W, H), Image.LANCZOS)
    a = np.array(im)
    a[..., 3] = (a[..., 3].astype(float) * np.array(m).astype(float) / 255).astype("uint8")
    out = Image.fromarray(a)
    lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.line([(x * S, y * S) for x, y in [(604, 466), (614, 500), (617, 540), (618, 620)]], fill=BLK, width=5 * S, joint="curve")
    lay = lay.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(out, lay)


def b_taban() -> Image.Image:
    im = Image.open(HERE / "src/opana_b_lt.png").convert("RGBA")
    d = ImageDraw.Draw(im)
    d.ellipse((71, 42, 98, 76), fill=UN)  # parasutcu rozeti
    d.rectangle((94, 57, 119, 63), fill=UN)
    d.rectangle((132, 58, 157, 86), fill=UN)  # binbasi yapragi
    d.rectangle((139, 67, 152, 73), fill=(205, 205, 212, 255), outline=(120, 120, 130, 255))  # 1. tegmen cubugu
    d.line([(112, 65), (122, 62)], fill=(147, 155, 199, 255), width=2)  # kep biyesi
    im = im.crop((0, 0, 419, 300))
    im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.3))  # piksel basamaklarini yumusat
    im = im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.LANCZOS)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    return Image.merge("RGBA", (*rgb.split(), im.split()[3]))


def sil_kutu(im: Image.Image, box: tuple[int, int, int, int]) -> Image.Image:
    """box icindeki koyu cizgileri ten rengiyle siler; yuz konturuna (buyuk bilesen) dokunmaz."""
    from scipy import ndimage as ndi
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


def b_sok(base: Image.Image) -> Image.Image:
    im = base.copy()
    for box in [(155, 200, 232, 300), (268, 190, 360, 292), (205, 378, 335, 430)]:
        im = sil_kutu(im, box)
    W, H = im.size
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    k = lambda x, y: (x * SS, y * SS)
    # iri goz + kucuk goz bebegi (dosya sola bakar)
    for cx, cy, r in [(188, 270, 31), (318, 262, 30)]:
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=6 * SS)
        d.ellipse([k(cx - 20, cy - 8), k(cx - 3, cy + 9)], fill=BLK)
    # kalkik kalin kaslar (ic uclari burna dogru yukari)
    d.line([k(150, 242), k(178, 222), k(222, 208)], fill=BLK, width=8 * SS, joint="curve")
    d.line([k(292, 204), k(332, 216), k(360, 238)], fill=BLK, width=8 * SS, joint="curve")
    # O agiz
    d.ellipse([k(240, 384), k(296, 452)], fill=(70, 25, 25, 255), outline=BLK, width=7 * SS)
    # alinda mavi cizgiler (kasların arasinda, kep kenari altinda)
    for x, y in [(236, 196), (252, 192), (268, 194), (284, 192)]:
        d.line([k(x, y), k(x + 2, y + 32)], fill=BLUE, width=7 * SS)
    kit_varyant.SS = SS
    for xn, yn, r in [(122, 252, 11), (126, 326, 10), (148, 398, 9)]:
        kit_varyant._drop(d, xn + PAD * 0, yn, r)
    L = L.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, L)


if __name__ == "__main__":
    a = a_taban()
    pad(a).save(HERE / "a_sakin.png")
    b = b_taban()
    pad(b).save(HERE / "b_sakin.png")
    pad(b_sok(b)).save(HERE / "b_sok.png")
