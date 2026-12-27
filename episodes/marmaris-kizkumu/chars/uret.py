"""marmaris-kizkumu: kız (A, sol) ve babası (B, sağ); ikisi de kurgu.

    python episodes/marmaris-kizkumu/chars/uret.py

Kaynaklar (wojakland, hazır çizim): kaynak/kiz_kaynak.png "Braid Hair Trad Wife", kaynak/baba_kaynak.png "Medieval Man".
Yapılanlar: baba 2 kat büyütüldü; göz, kaş ve ağız varyantları çizildi. Dosyaların hepsi sağa bakar.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

D = Path(__file__).parent
S = 3
SIYAH, BEYAZ = (0, 0, 0, 255), (255, 255, 255, 255)
AGIZ, DIL = (60, 22, 24, 255), (200, 88, 98, 255)
SU, ALIN = (150, 205, 245, 255), (60, 120, 230, 255)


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


def goz(d, x, y, rx, ry, bx, by, br, w):
    elips(d, x, y, rx, ry, BEYAZ, w)
    elips(d, x + bx, y + by, br, br * 1.06, SIYAH)
    if br > 14:
        elips(d, x + bx + br * .32, y + by - br * .36, br * .3, br * .3, BEYAZ)


def agiz(d, x, y, rx, ry, w, dis=True, dil=True):
    """Açık ağız: koyu iç, üstte diş, altta dil."""
    elips(d, x, y, rx, ry, AGIZ)
    if dil:
        elips(d, x, y + ry * .62, rx * .55, ry * .32, DIL)
    if dis:
        d.chord([(x - rx * .72) * S, (y - ry * .9) * S, (x + rx * .72) * S, (y - ry * .15) * S], 180, 360, fill=BEYAZ)
    d.ellipse([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], outline=SIYAH, width=w * S)


def beyazla(im, *kutular):
    d = ImageDraw.Draw(im)
    for k in kutular:
        d.rectangle(k, fill=BEYAZ)


# ---------------------------------------------------------------- kız
def duz_elbise(im):
    """Papatyalı basma dönem dışı duruyordu: çizgiler kalır, desen düz kiremit rengine döner."""
    a = np.array(im)
    rgb = a[..., :3].astype(int)
    mx, mn = rgb.max(2), rgb.min(2)
    koyu = (mx < 95) & (a[..., 3] > 60)
    lab, _ = ndimage.label(koyu)
    boy = np.bincount(lab.ravel())
    cizgi_ = koyu & (boy[lab] > 260)
    sac = (rgb[..., 0] > rgb[..., 2] + 25) & (rgb[..., 0] > rgb[..., 1] + 12) & (mx < 175)      # örgü
    sac = ndimage.binary_opening(sac, iterations=4)
    sac = ndimage.binary_dilation(sac, iterations=6)
    ten = ndimage.binary_opening(mn > 238, iterations=9)                                       # boyun, kol
    ten = ndimage.binary_dilation(ten, iterations=8) & (mn > 200)
    m = (a[..., 3] > 0) & ~cizgi_ & ~sac & ~ten
    m[:765] = False
    m = ndimage.binary_closing(m, iterations=2) & ~cizgi_ & ~sac & ~ten
    a[m, :3] = (168, 78, 58)
    return Image.fromarray(a, "RGBA")


def kiz():
    t = Image.open(D / "kaynak/kiz_kaynak.png").convert("RGBA")
    t = duz_elbise(t)
    beyazla(t, (556, 322, 706, 474), (780, 318, 884, 362), (790, 362, 915, 466), (672, 618, 834, 684))

    a = t.copy()                                       # "Baba, korsanlar geliyor!"
    def bagir(d):
        goz(d, 634, 422, 58, 56, 17, 2, 17, 8)
        goz(d, 850, 422, 48, 54, 15, 2, 16, 8)
        cizgi(d, 13, *egri((554, 352), (616, 326), (692, 304)))
        cizgi(d, 13, *egri((792, 302), (842, 318), (882, 348)))
        agiz(d, 762, 660, 58, 56, 9)
        damla(d, 962, 390, 17)
    ciz(a, bagir)
    a.save(D / "kiz_bagiran.png")

    k = t.copy()                                       # "Kum beni taşır mı?"
    def kork(d):
        goz(d, 634, 422, 52, 44, 14, 14, 19, 8)
        goz(d, 850, 422, 44, 43, 13, 14, 18, 8)
        cizgi(d, 11, *egri((562, 360), (616, 334), (690, 312)))
        cizgi(d, 11, *egri((792, 308), (840, 322), (882, 356)))
        agiz(d, 764, 650, 38, 22, 8, dil=False)
        damla(d, 962, 380, 17)
        damla(d, 972, 470, 14)
    ciz(k, kork)
    k.save(D / "kiz_korkan.png")

    s = t.copy()                                       # "Baba... Kum bitti"
    def sok(d):
        for p in (((560, 262), (606, 250), (650, 262)), ((676, 240), (716, 228), (756, 240)), ((640, 292), (690, 282), (738, 290)),
                  ((790, 226), (816, 218), (842, 232)), ((774, 272), (806, 262), (842, 272))):
            cizgi(d, 7, *egri(*p), renk=ALIN)
        goz(d, 632, 424, 66, 66, 16, 4, 11, 9)
        goz(d, 852, 424, 54, 62, 15, 4, 10, 9)
        cizgi(d, 14, *egri((548, 352), (610, 336), (694, 300)))
        cizgi(d, 14, *egri((788, 298), (842, 318), (884, 346)))
        agiz(d, 764, 664, 60, 78, 11, dis=False)
        for x, y in ((604, 488), (858, 482)):                          # gözyaşı: aşağı süzülen iki çizgi
            cizgi(d, 15, *egri((x, y + 8), (x - 8, y + 60), (x - 2, y + 118)), renk=SIYAH)
            cizgi(d, 8, *egri((x, y + 8), (x - 8, y + 60), (x - 2, y + 118)), renk=SU)
        damla(d, 966, 372, 20)
        damla(d, 984, 480, 23)
        damla(d, 966, 590, 18)
    ciz(s, sok)
    s.save(D / "kiz_sok.png")


# ---------------------------------------------------------------- baba
def baba():
    t = Image.open(D / "kaynak/baba_kaynak.png").convert("RGBA")
    t = t.resize((t.width * 2, t.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    beyazla(t, (538, 322, 712, 396), (794, 328, 908, 410), (556, 398, 700, 466), (802, 410, 912, 482), (650, 676, 838, 722), (730, 728, 752, 782))

    a = np.array(t).astype(int)                        # altın toka griye: motor son satırı uzatınca sarı çubuk oluyordu
    a[(a[..., 0] > 60) & (a[..., 0] > a[..., 2] + 45) & (np.arange(a.shape[0])[:, None] > 1060), :3] = (108, 108, 108)
    a[1120:, 508:648][a[1120:, 508:648, 3] > 0] = (108, 108, 108, 255)
    t = Image.fromarray(a.astype("uint8"), "RGBA")

    a = t.copy()                                       # "Eteğine kum doldur, denize dök!": buyuran
    def buyur(d):
        goz(d, 628, 434, 58, 40, 16, 2, 20, 9)
        goz(d, 862, 440, 46, 39, 13, 2, 19, 9)
        cizgi(d, 17, *egri((548, 346), (620, 342), (700, 392)))
        cizgi(d, 17, *egri((806, 392), (858, 350), (908, 356)))
        agiz(d, 744, 718, 62, 48, 10)
    ciz(a, buyur)
    a.save(D / "baba_buyuran.png")

    b = t.copy()                                       # "Döktüğün yere bas, yürü!": telaşlı
    beyazla(b, (540, 455, 700, 496), (798, 462, 938, 524))
    def telas(d):
        goz(d, 626, 440, 62, 58, 18, 3, 17, 9)
        goz(d, 862, 444, 50, 56, 15, 3, 16, 9)
        cizgi(d, 17, *egri((540, 366), (616, 338), (694, 332)))
        cizgi(d, 17, *egri((812, 332), (866, 334), (908, 366)))
        agiz(d, 744, 724, 58, 62, 10)
    ciz(b, telas)
    b.save(D / "baba_telasli.png")


if __name__ == "__main__":
    kiz()
    baba()
