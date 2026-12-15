"""en-antietam-lost-order-1862 karakterleri:  python episodes/en-antietam-lost-order-1862/chars/uret.py

A (sol, Birlik askeri rolu, kurgu): wojakland 'Civil War Wojak' (640x860), 2x LANCZOS + UnsharpMask. Sirıtan agiz silindi, duz/ciddi
  agiz cizildi (asker sevecen karakter: kotu yuz yok) -> a_sakin.png. Dosya saga bakar.
B (sag, Birlik generali rolu, kurgu): wojakland 'Union Civil War General Wojak' (640x818), 2x -> b_sakin.png. A ve B gogusten kesilir (yuz buyur): A y<1300, B y<1340 (kaynak PNG sol kenarda kesik govde: bu kesimle gorunmez).
  b_sok.png (ters kose, ayni kutu): goz/kas/agiz silinir, iri yuvarlak goz + kucuk goz bebegi, kalkik kalin kaslar, "O" agiz,
  alinda mavi cizgiler, basin disinda ter damlalari. Dosya saga bakar.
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
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)


def up(im: Image.Image, f: int = 2) -> Image.Image:
    im = im.resize((im.width * f, im.height * f), Image.LANCZOS)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    return Image.merge("RGBA", (*rgb.split(), im.split()[3]))


def sil_kutu(im: Image.Image, box, fill=WHT, protect_big: int = 9000) -> Image.Image:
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
    a[kill] = fill
    return Image.fromarray(a)


def boyun_kontur(im: Image.Image) -> Image.Image:
    """B'nin kaynak PNG'sinde ense/boyun kenari kontursuz kesik: beyaz bolgenin icine kalin kontur cizilir."""
    W, H = im.size
    Ly = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(Ly)
    pts = [(336, 826), (350, 850), (362, 884), (366, 960), (364, 1040), (358, 1050)]
    d.line([(x * SS, y * SS) for x, y in pts], fill=BLK, width=22 * SS, joint="curve")
    Ly = Ly.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, Ly)


def lacivert(im: Image.Image) -> Image.Image:
    """A'nin saf mavi kostumunu koyu lacivert yap (donem hissi); yalniz mavi baskin pikseller."""
    a = np.array(im).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (b > r + 40) & (b > g + 40) & (a[..., 3] > 0)
    a[..., 0] = np.where(m, r * 0.72 + 9, r)
    a[..., 1] = np.where(m, g * 0.72 + 22, g)
    a[..., 2] = np.where(m, b * 0.72, b)
    return Image.fromarray(a.clip(0, 255).astype("uint8"))


def a_sakin(base: Image.Image) -> Image.Image:
    im = sil_kutu(base, (715, 835, 990, 965), protect_big=40000)
    W, H = im.size
    Ly = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(Ly)
    k = lambda x, y: (x * SS, y * SS)
    d.line([k(775, 884), k(820, 896), k(860, 899), k(905, 893), k(940, 880)], fill=BLK, width=8 * SS, joint="curve")
    Ly = Ly.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, Ly)


def b_sok(base: Image.Image) -> Image.Image:
    im = base.copy()
    for box in [(600, 530, 850, 690), (1000, 550, 1200, 700), (570, 425, 840, 500), (970, 425, 1180, 530),
                (800, 480, 870, 545), (990, 490, 1030, 560), (770, 975, 1040, 1035)]:
        im = sil_kutu(im, box, fill=(255, 255, 255, 255) if box[1] < 900 else (217, 183, 122, 255), protect_big=40000)
    W, H = im.size
    Ly = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(Ly)
    k = lambda x, y: (x * SS, y * SS)
    # iri yuvarlak goz + kucuk goz bebegi (dosya saga bakar: bebekler sagda)
    for cx, cy, r in [(725, 612, 62), (1085, 628, 58)]:
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=8 * SS)
        d.ellipse([k(cx + 4, cy - 14), k(cx + 38, cy + 20)], fill=BLK)
    # kalkik kalin kaslar (ic uclar burna dogru yukari)
    d.line([k(595, 520), k(690, 478), k(815, 440)], fill=BLK, width=9 * SS, joint="curve")
    d.line([k(1010, 450), k(1090, 480), k(1170, 525)], fill=BLK, width=9 * SS, joint="curve")
    # O agiz
    d.ellipse([k(858, 968), k(948, 1072)], fill=(70, 25, 25, 255), outline=BLK, width=8 * SS)
    # alinda mavi ter cizgileri
    for pts, w in [
        ([(690, 218), (696, 238), (689, 256), (694, 276), (705, 284)], 9),
        ([(770, 208), (777, 232), (769, 252), (776, 280)], 8),
        ([(850, 202), (844, 222), (853, 244), (846, 266), (836, 274)], 10),
        ([(930, 206), (937, 228), (929, 248), (936, 272)], 8),
        ([(1000, 222), (994, 242), (1003, 258), (996, 276), (1006, 286)], 9),
    ]:
        d.line([k(x, y) for x, y in pts], fill=BLUE, width=w * SS, joint="curve")
    kit_varyant.SS = SS
    for xn, yn, r in [(156, 430, 15), (176, 540, 14), (212, 650, 13)]:
        kit_varyant._drop(d, xn, yn, r)
    Ly = Ly.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, Ly)


if __name__ == "__main__":
    a = up(Image.open(HERE / "src/a_civil_war_wojak.png").convert("RGBA"))
    lacivert(a_sakin(a)).crop((0, 0, a.width, 1300)).save(HERE / "a_sakin.png")
    b = boyun_kontur(up(Image.open(HERE / "src/b_union_general_wojak.png").convert("RGBA")))
    b.crop((0, 0, b.width, 1340)).save(HERE / "b_sakin.png")
    b_sok(b).crop((0, 0, b.width, 1340)).save(HERE / "b_sok.png")
