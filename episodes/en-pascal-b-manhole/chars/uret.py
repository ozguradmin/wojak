"""en-pascal-b-manhole karakterleri:  python episodes/en-pascal-b-manhole/chars/uret.py

A (sol, bilim insani/muhendis rolu, kurgu): wl:suit_wojak_1 (fedora, gri 3 parca takim; 557x595) -> 2x LANCZOS + UnsharpMask -> a_sakin.png
B (sag, test yoneticisi rolu, kurgu): wl:red_tie_wojak (siyah takim, kirmizi kravat; 1080x1364) -> gogusten kesilir, yanlara pay -> b_sakin.png
b_sok.png (ters kose, ayni kutu): goz/kas/agiz silinir; iri yuvarlak goz + kucuk goz bebegi (dosya saga bakar), ic ucu kalkik kalin kas,
  'O' agiz, alinda mavi cizgiler, basin disinda ter damlalari. Siluet ve kiyafet ayni.
Kaynak PNG'ler src/ altinda (wojak_site.py get ile indirildi).
"""
from __future__ import annotations
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import kit_varyant  # noqa: E402

SS = 3
FACE = (255, 255, 255, 255)
EYEW = (255, 255, 255, 255)
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
PAD = 80
CUT = 1130


def a_sakin() -> Image.Image:
    im = Image.open(HERE / "src/pb_b.png").convert("RGBA")
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    im = Image.merge("RGBA", (*rgb.split(), im.split()[3]))
    out = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    out.alpha_composite(im, (PAD, 0))
    return out


def beyazlat(im: Image.Image) -> Image.Image:
    """Kaynagin gri (229) yuz dolgusu A ve orijinallerdeki beyaza (255) cekilir: notr acik pikseller 255/229 ile carpilir."""
    import numpy as np
    a = np.array(im).astype(np.float32)
    rgb = a[..., :3]
    notr = (rgb.max(axis=2) - rgb.min(axis=2) <= 6) & (rgb[..., 0] >= 120) & (a[..., 3] > 0)
    rgb[notr] = np.clip(rgb[notr] * (255.0 / 229.0), 0, 255)
    a[..., :3] = rgb
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def b_sakin() -> Image.Image:
    im = beyazlat(Image.open(HERE / "src/pb_c.png").convert("RGBA")).crop((0, 0, 1080, CUT))
    out = Image.new("RGBA", (im.width + 2 * PAD, im.height), (0, 0, 0, 0))
    out.alpha_composite(im, (PAD, 0))
    return out


def b_sok(a: Image.Image) -> Image.Image:
    im = a.copy()
    W, H = im.size
    # eski goz, kas, isaret ve agiz cizgilerini yuz rengiyle ortu (taban cozunurlukte, kenar izi kalmasin)
    e = ImageDraw.Draw(im)
    for box in [(455, 395, 625, 495), (745, 405, 885, 505), (440, 312, 615, 362), (735, 318, 868, 372),
                (600, 352, 642, 398), (735, 362, 768, 422), (565, 722, 795, 778)]:
        e.rectangle([box[0] + PAD, box[1], box[2] + PAD, box[3]], fill=FACE)
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    k = lambda p: (p[0] * SS + PAD * SS, p[1] * SS)
    # iri goz + kucuk goz bebegi (dosya saga bakar)
    for cx, cy, r in [(538, 440, 56), (806, 456, 56)]:
        d.ellipse([k((cx - r, cy - r)), k((cx + r, cy + r))], fill=EYEW, outline=BLK, width=10 * SS)
        d.ellipse([k((cx + 14, cy - 8)), k((cx + 40, cy + 18))], fill=BLK)
    # kalkik kalin kaslar (ic uclari burna dogru yukari)
    d.line([k((450, 352)), k((520, 332)), k((600, 306))], fill=BLK, width=13 * SS, joint="curve")
    d.line([k((742, 306)), k((805, 330)), k((872, 356))], fill=BLK, width=13 * SS, joint="curve")
    # O agiz
    d.ellipse([k((650, 705)), k((730, 805))], fill=(70, 25, 25, 255), outline=BLK, width=10 * SS)
    # alin cizgileri (kirisikliklarin ustunde, yanaga degil)
    for x0, y0, x1, y1 in [(470, 150, 474, 196), (540, 138, 544, 184), (620, 136, 624, 182), (700, 142, 704, 188),
                           (770, 154, 774, 200)]:
        d.line([k((x0, y0)), k((x1, y1))], fill=BLUE, width=8 * SS)
    L = L.resize((W, H), Image.LANCZOS)
    out = Image.alpha_composite(im, L)
    # ter damlalari basin disinda (SS ile ayri katman)
    L2 = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(L2)
    kit_varyant.SS = SS
    for x, y, s in [(985, 380, 26), (1005, 520, 24), (975, 640, 22), (105, 470, 24), (95, 590, 22)]:
        kit_varyant._drop(d2, x + PAD, y, s)
    L2 = L2.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(out, L2)


if __name__ == "__main__":
    a_sakin().save(HERE / "a_sakin.png")
    b = b_sakin()
    b.save(HERE / "b_sakin.png")
    b_sok(b).save(HERE / "b_sok.png")
