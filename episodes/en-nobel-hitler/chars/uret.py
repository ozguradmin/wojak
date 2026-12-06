"""en-nobel-hitler karakterleri:  python episodes/en-nobel-hitler/chars/uret.py

A (sol, 'Brandt' rolu, kurgu): hf clayshoaf/Wojaks 5_Smugjak/962 'Wojak With Suit HD' (1602x1400, papyon + siyah takim).
  Kutuphane dosyasinda goz bebekleri sola bakiyor, kafa saga donuk; a_sakin.png'de gozler yeniden cizildi (bebekler sagda, sakin/yari kapak),
  a_sok.png (ters kose, ayni kutu): alin cizgileri, kaslar, goz ve agiz silinip iri yuvarlak goz + kucuk goz bebegi (sagda),
  kalkik kalin kaslar, "O" agiz, alinda mavi cizgiler, basin onunda kontur disinda 3 damla. Iki dosya SAGA bakar.
B (sag, meslektas rolu, kurgu): hf clayshoaf/Wojaks 5_Doomer/13708 'Depressed Office Worker' (1078x1108); yesil gomlek krem rengine boyandi
  (bagli bolge). Dosya SOLA bakar (goz bebekleri solda).
"""
from __future__ import annotations
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SRC = HERE / "src"
SS = 3
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)
BLUE = (70, 130, 205, 255)


def _dark_labels(a):
    dark = (a[..., :3].sum(-1) < 250) & (a[..., 3] > 128)
    lab, n = ndi.label(dark)
    return dark, lab, n


def a_temiz(erase_comps, extra_boxes=()):
    """Kontur+takim bileseni (en buyuk) korunur; verilen ic ceviri bilesenleri ve kutular beyaza boyanir."""
    im = Image.open(SRC / "nb_a_src.png").convert("RGBA")
    a = np.array(im)
    dark, lab, n = _dark_labels(a)
    sizes = ndi.sum(dark, lab, range(1, n + 1))
    big = int(np.argmax(sizes)) + 1
    kill = np.zeros(dark.shape, bool)
    for c in erase_comps:
        kill |= ndi.binary_dilation(lab == c, iterations=3)
    for (x0, y0, x1, y1) in extra_boxes:
        z = np.zeros(dark.shape, bool); z[y0:y1, x0:x1] = True
        kill |= ndi.binary_dilation(dark & (lab != big) & z, iterations=3) & z
    kill &= ~ndi.binary_dilation(lab == big, iterations=2) & (a[..., 3] > 0)
    a[kill] = (255, 255, 255, 255)
    return Image.fromarray(a)


def comp_ids():
    a = np.array(Image.open(SRC / "nb_a_src.png").convert("RGBA"))
    dark, lab, n = _dark_labels(a)
    sl = ndi.find_objects(lab)
    out = {}
    for i in range(1, n + 1):
        s = sl[i - 1]
        out[i] = (s[1].start, s[0].start, s[1].stop, s[0].stop)
    return out, lab


def canvas(im):
    W, H = im.size
    big = im.resize((W * SS, H * SS), Image.LANCZOS)
    L = Image.new("RGBA", big.size, (0, 0, 0, 0))
    return big, L, ImageDraw.Draw(L)


def fin(big, L):
    big.alpha_composite(L)
    return big.resize((big.width // SS, big.height // SS), Image.LANCZOS)


def k(x, y):
    return (x * SS, y * SS)


def almond(d, cx, cy, w, h, pupil_dx, lid=0.0):
    """Yari kapakli badem goz: ust kapak duz, pupil sagda."""
    pts_top = [(cx - w / 2 + w * i / 40, cy - h / 2 * (1 - ((i - 20) / 20) ** 2) * 0.9 + (h * 0.12)) for i in range(41)]
    pts_bot = [(cx + w / 2 - w * i / 40, cy + h / 2 * (1 - ((i - 20) / 20) ** 2) * 0.9 + (h * 0.12)) for i in range(41)]
    poly = [k(x, y) for x, y in pts_top + pts_bot]
    d.polygon(poly, fill=WHT)
    # pupil
    pr = h * 0.46
    px = cx + pupil_dx
    d.ellipse([k(px - pr, cy + h * 0.12 - pr * 1.05), k(px + pr, cy + h * 0.12 + pr * 1.05)], fill=BLK)
    # kapak cizgileri
    d.line([k(x, y) for x, y in pts_top], fill=BLK, width=7 * SS, joint="curve")
    d.line([k(x, y) for x, y in pts_bot[8:34]], fill=BLK, width=4 * SS, joint="curve")
    # ust kapak pupil ustunu yari kapatir
    d.rectangle([k(cx - w / 2, cy - h), k(cx + w / 2, cy - h * 0.18)], fill=(0, 0, 0, 0))


def a_sakin():
    ids, lab = comp_ids()
    im = a_temiz([11, 12])
    big, L, d = canvas(im)
    # sol goz (izleyiciye gore) ve sag goz (3/4 gorunum: daha dar)
    almond(d, 912, 524, 170, 78, 52)
    almond(d, 1228, 542, 138, 70, 40)
    return fin(big, L)


def a_sok():
    ids, lab = comp_ids()
    # ic cizgiler: kas/alin/goz/agiz; burun (13,17), yanak (14), boyun (20,21) ve burun deligi korunur
    erase = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 18, 19, 16]
    im = a_temiz(erase, extra_boxes=[(840, 800, 1250, 960)])
    # 15: burun deligi + gulus kosesi: yalniz gulus kosesi (y>792 ya da x<940) silinir
    a = np.array(im)
    m = (lab == 15)
    z = np.zeros(m.shape, bool); z[792:, :] = True; z[:, :940] |= m.any() & True
    kill = ndi.binary_dilation(m & z, iterations=3) & (a[..., 3] > 0)
    a[kill] = (255, 255, 255, 255)
    im = Image.fromarray(a)
    big, L, d = canvas(im)
    FR = 11 * SS
    # iri goz + kucuk goz bebegi (sagda: iceri bakar)
    for cx, cy, r in [(915, 520, 76), (1228, 535, 66)]:
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=7 * SS)
        d.ellipse([k(cx + 14, cy - 14), k(cx + 46, cy + 18)], fill=BLK)
    # kalkik kalin kaslar (ic uclar burna dogru yukari)
    d.line([k(790, 438), k(870, 396), k(990, 352)], fill=BLK, width=8 * SS, joint="curve")
    d.line([k(1150, 352), k(1240, 392), k(1310, 436)], fill=BLK, width=8 * SS, joint="curve")
    # alin: duzensiz mavi cizgiler
    for pts in [[(860, 200), (930, 190), (1010, 200)], [(1070, 196), (1140, 188), (1215, 200)],
                [(880, 252), (960, 244), (1040, 254)], [(1090, 250), (1170, 242), (1240, 254)]]:
        d.line([k(x, y) for x, y in pts], fill=BLUE, width=6 * SS, joint="curve")
    # O agiz
    d.ellipse([k(985, 805), k(1105, 935)], fill=(95, 35, 35, 255), outline=BLK, width=7 * SS)
    # damlalar: baslangicin onunda, konturun ~20px disinda
    for x, y, h in [(1398, 380, 84), (1436, 500, 92), (1404, 624, 80)]:
        w = h * 0.62
        d.polygon([k(x, y - h * 0.55), k(x - w / 2, y + h * 0.1), k(x + w / 2, y + h * 0.1)], fill=BLUE)
        d.ellipse([k(x - w / 2, y - w / 2 + h * 0.1), k(x + w / 2, y + w / 2 + h * 0.1)], fill=BLUE)
    return fin(big, L)


def b_sakin():
    im = Image.open(SRC / "nb_b2_src.png").convert("RGBA")
    a = np.array(im).astype(float)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    green = (g - r > 25) & (g - b > 15) & (al > 0)
    lab, n = ndi.label(green)
    areas = ndi.sum(green, lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i, v in enumerate(areas) if v > 300])
    k_ = np.clip(g / 150.0, 0.55, 1.1)
    for c, base in zip(range(3), (236, 228, 205)):
        a[..., c] = np.where(keep, np.clip(base * k_, 0, 255), a[..., c])
    im = Image.fromarray(a.astype("uint8"))
    # 1,35x buyut, hafif keskinlestir, konturu kalinlastir (A'nin cizgi kalinligina yaklas)
    im = im.resize((round(im.width * 1.35), round(im.height * 1.35)), Image.LANCZOS)
    arr = np.array(im)
    dark = (arr[..., :3].max(-1) < 22) & (arr[..., 3] > 128)
    thick = ndi.binary_dilation(dark, iterations=2)
    arr[thick & (arr[..., 3] > 0)] = (10, 10, 10, 255)
    rgb = Image.fromarray(arr).convert("RGB").filter(ImageFilter.UnsharpMask(2, 50, 2))
    return Image.merge("RGBA", (*rgb.split(), Image.fromarray(arr).split()[3]))


if __name__ == "__main__":
    a_sakin().save(HERE / "a_sakin.png")
    a_sok().save(HERE / "a_sok.png")
    b_sakin().save(HERE / "b_sakin.png")
    print("tamam")
