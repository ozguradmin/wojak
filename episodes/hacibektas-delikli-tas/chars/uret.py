"""hacibektas-delikli-tas: anne (A, sol) ve oğlu (B, sağ); ikisi de kurgu.

    python episodes/hacibektas-delikli-tas/chars/uret.py

Kaynaklar (wojakland, hazır çizim): kaynak/hijab_trad_wife_wojak.png, kaynak/isci_kaynak.png (worker_2_wojak).
Yapılanlar: anne 2 kat büyütüldü, siyah örtü düz kahverengi oldu, yaş çizgileri ve gözler çizildi; oğulun kıyafetindeki gölgeler
düzleştirildi, göz, kaş ve ağız varyantları çizildi. Dosyaların hepsi sağa bakar.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

D = Path(__file__).parent
S = 3
SIYAH, BEYAZ = (0, 0, 0, 255), (255, 255, 255, 255)
AGIZ, DIL = (60, 22, 24, 255), (200, 88, 98, 255)
SU, ALIN = (150, 205, 245, 255), (60, 120, 230, 255)
YASLI = (120, 96, 92, 255)


def ciz(im, is_):
    k = Image.new("RGBA", (im.width * S, im.height * S), (255, 255, 255, 0))
    is_(ImageDraw.Draw(k))
    im.alpha_composite(k.resize(im.size, Image.LANCZOS))


def cizgi(d, w, *p, renk=SIYAH):
    d.line([(x * S, y * S) for x, y in p], fill=renk, width=w * S, joint="curve")
    for x, y in p:
        d.ellipse([(x - w / 2) * S, (y - w / 2) * S, (x + w / 2) * S, (y + w / 2) * S], fill=renk)


def elips(d, x, y, rx, ry, dolgu, w=0):
    d.ellipse([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], fill=dolgu, outline=SIYAH if w else None, width=w * S)


def egri(*p, n=24):
    (a, b), (c, e), (f, g) = p
    return [((1 - t) ** 2 * a + 2 * (1 - t) * t * c + t * t * f, (1 - t) ** 2 * b + 2 * (1 - t) * t * e + t * t * g)
            for t in np.linspace(0, 1, n)]


def damla(d, x, y, r):
    d.polygon([(x * S, (y - 2.1 * r) * S), ((x - r) * S, y * S), ((x + r) * S, y * S)], fill=SIYAH)
    elips(d, x, y, r, r, SIYAH)
    d.polygon([(x * S, (y - 1.5 * r) * S), ((x - .72 * r) * S, y * S), ((x + .72 * r) * S, y * S)], fill=SU)
    elips(d, x, y, .74 * r, .74 * r, SU)


# ---------------------------------------------------------------- anne
def anne_taban():
    im = Image.open(D / "kaynak/hijab_trad_wife_wojak.png").convert("RGBA")
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    a = np.array(im)
    koyu = (a[..., :3].max(axis=2) < 110) & (a[..., 3] > 128)
    lab, n = ndimage.label(koyu)
    boy = ndimage.sum(koyu, lab, range(1, n + 1))
    ortu = lab == 1 + int(np.argmax(boy))
    pad = np.pad(ortu, ((2, 40), (2, 2)), mode="constant")
    pad[-40:, :] = pad[-41, :]
    ic = ndimage.distance_transform_edt(pad)[2:-40, 2:-2]
    w = np.clip(ic - 9, 0, 1)[..., None]
    a[..., :3] = (a[..., :3] * (1 - w) + np.array([139, 94, 66]) * w).astype("uint8")
    # yanak allığı silinir: yaşlı ten
    yuz = (a[..., :3].min(axis=2) > 150) & (a[..., 3] > 200)
    a[yuz, :3] = 255
    im = Image.fromarray(a, "RGBA")
    d = ImageDraw.Draw(im)
    for r in ((590, 370, 772, 425), (874, 362, 1006, 415), (584, 425, 765, 545), (890, 415, 1034, 548), (728, 764, 936, 836)):
        d.rectangle(r, fill=BEYAZ)
    a = np.array(im)
    lab, n = ndimage.label((a[..., :3].min(axis=2) < 235) & (a[..., 3] > 128))                # yüzde kalan kirpik kırıntıları
    boy = ndimage.sum(np.ones_like(lab), lab, range(n + 1))
    a[ndimage.binary_dilation((boy < 400)[lab] & (lab > 0), iterations=2), :3] = 255
    a = a.astype(float)
    a[..., :3] *= np.array([252, 236, 224]) / 255
    im = Image.fromarray(a.clip(0, 255).astype("uint8"), "RGBA")

    def kivrim(d):
        for p in (((365, 330), (330, 640), (455, 860)), ((420, 1010), (640, 1130), (980, 960)), ((300, 1180), (640, 1330), (1010, 1130)),
                  ((180, 1330), (260, 1500), (240, 1790)), ((1100, 1290), (1060, 1500), (1090, 1790)), ((500, 110), (720, 60), (930, 150))):
            cizgi(d, 8, *egri(*p))
        # yaş çizgileri: alın, göz altı, ağız kenarı
        for p in (((640, 318), (790, 292), (950, 322)), ((668, 348), (790, 326), (930, 350)),
                  ((640, 578), (690, 606), (742, 584)), ((914, 580), (954, 602), (994, 578)),
                  ((736, 690), (700, 750), (712, 812)), ((930, 700), (958, 750), (948, 800))):
            cizgi(d, 6, *egri(*p), renk=YASLI)
    ciz(im, kivrim)
    return im


def anne_goz(d, bx, by, ry=50):
    for x, y, rx in ((682, 500, 60), (948, 500, 52)):
        elips(d, x, y, rx, ry, BEYAZ, 9)
        elips(d, x + bx, y + by, 23, 24, SIYAH)
        elips(d, x + bx + 8, y + by - 9, 7, 7, BEYAZ)


def anne():
    t = anne_taban()
    u = t.copy()                                                  # 1. replik: uyaran, sesi yüksek
    def uyar(d):
        anne_goz(d, 20, 4, 54)
        cizgi(d, 13, *egri((606, 412), (680, 396), (756, 428)))
        cizgi(d, 13, *egri((884, 428), (940, 396), (1006, 408)))
        elips(d, 830, 812, 56, 56, AGIZ, 10)
        d.chord([792 * S, 764 * S, 868 * S, 806 * S], 180, 360, fill=BEYAZ)
        elips(d, 830, 842, 30, 17, DIL)
    ciz(u, uyar)
    u.save(D / "anne_uyaran.png")

    s = t.copy()                                                  # 3. replik: kuşkuyla süzen, kısık göz
    def kusku(d):
        anne_goz(d, 24, 6, 34)
        for x, rx in ((682, 60), (948, 52)):                      # üst göz kapağı
            cizgi(d, 13, (x - rx, 482), (x + rx, 486))
        cizgi(d, 15, *egri((600, 412), (680, 420), (764, 458)))
        cizgi(d, 15, *egri((876, 458), (940, 418), (1010, 412)))
        elips(d, 832, 804, 46, 22, AGIZ, 9)
    ciz(s, kusku)
    s.save(D / "anne_kuskulu.png")


# ---------------------------------------------------------------- oğul
def ogul_taban():
    a = np.array(Image.open(D / "kaynak/isci_kaynak.png").convert("RGBA"))
    rgb = a[..., :3].astype(int)
    lum, ptp = rgb.mean(axis=2), np.ptp(rgb, axis=2)
    yy, _ = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    gor = a[..., 3] > 0
    a[gor & (yy < 275) & (lum > 90) & (lum < 225) & (ptp < 18), :3] = (112, 122, 92)          # kasket: haki
    a[gor & (yy > 480) & (lum > 120) & (lum < 235) & (rgb[..., 0] > rgb[..., 2] + 12), :3] = (176, 84, 66)   # ceket: kiremit
    a[gor & (rgb[..., 2] > rgb[..., 0] + 25) & (lum < 120), :3] = (58, 52, 48)                # askı: koyu
    ten = gor & (yy > 200) & (lum > 200) & (ptp < 14)                                         # ten: annesiyle aynı ton
    a[ten, :3] = (a[ten, :3] * np.array([252, 236, 224]) / 255).astype("uint8")
    return Image.fromarray(a, "RGBA").crop((0, 0, a.shape[1], 880))


def ogul():
    t = ogul_taban()
    t.save(D / "ogul_sakin.png")                                  # 2. replik: kendinden emin

    def sil(im, agiz=False):
        d = ImageDraw.Draw(im)
        for r in ((655, 262, 950, 312), (662, 318, 780, 390), (858, 330, 948, 392)):
            d.rectangle(r, fill=(252, 236, 224, 255))

    y = t.copy()                                                  # 4. replik: yemin eden, ter döken
    sil(y)
    def yemin(d):
        for x, yk, rx, ry in ((724, 362, 52, 38), (898, 366, 44, 36)):
            elips(d, x, yk, rx, ry, BEYAZ, 9)
            elips(d, x + 16, yk + 4, 15, 16, SIYAH)
        cizgi(d, 11, *egri((664, 312), (720, 296), (778, 284)))
        cizgi(d, 11, *egri((848, 284), (900, 296), (944, 314)))
        elips(d, 820, 560, 36, 18, AGIZ, 8)
        damla(d, 1034, 352, 17)
    ciz(y, yemin)
    y.save(D / "ogul_yemin.png")

    k = t.copy()                                                  # son replik: sıkışmış, itiraf eden
    sil(k)
    def sok(d):
        for x, yk, rx, ry in ((720, 370, 66, 62), (900, 374, 56, 58)):
            elips(d, x, yk, rx, ry, BEYAZ, 10)
            elips(d, x + 14, yk + 4, 12, 13, SIYAH)
        cizgi(d, 14, *egri((652, 306), (712, 286), (780, 266)))
        cizgi(d, 14, *egri((846, 266), (900, 286), (950, 306)))
        elips(d, 818, 590, 50, 62, AGIZ, 10)
        d.chord([784 * S, 538 * S, 852 * S, 576 * S], 180, 360, fill=BEYAZ)
        elips(d, 818, 626, 28, 18, DIL)
        for x, yy, r in ((1034, 320, 17), (1056, 404, 20), (1032, 490, 15)):
            damla(d, x, yy, r)
    ciz(k, sok)
    k.save(D / "ogul_sok.png")


if __name__ == "__main__":
    anne()
    ogul()
    print("tamam")
