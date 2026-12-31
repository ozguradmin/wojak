"""van-akdamar-feneri: kız (A, sol) ve babası (B, sağ); ikisi de kurgu.

    python episodes/van-akdamar-feneri/chars/uret.py

Kaynaklar (wojakland, hazır çizim): kaynak/kiz_kaynak.png "Tradwife", kaynak/baba_kaynak.png "Sad Monk Wojak".
Yapılanlar: büyütüldü (2 ve 3 kat); kızın saçı koyu kahve, papatyalı elbisesi düz yeşil oldu; babanın saçı kır, yüzüne sakal
çizildi; göz, kaş ve ağız varyantları ile elde tutulan fener (düz çizim) eklendi. Dosyaların hepsi sağa bakar.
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


def alan(d, w, *p, dolgu):
    d.polygon([(x * S, y * S) for x, y in p], fill=dolgu)
    cizgi(d, w, *p, p[0])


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


def agiz(d, x, y, rx, ry, w, dis=True):
    elips(d, x, y, rx, ry, AGIZ)
    elips(d, x, y + ry * .62, rx * .55, ry * .32, DIL)
    if dis:
        d.chord([(x - rx * .72) * S, (y - ry * .9) * S, (x + rx * .72) * S, (y - ry * .15) * S], 180, 360, fill=BEYAZ)
    d.ellipse([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], outline=SIYAH, width=w * S)


def beyazla(im, *kutular):
    d = ImageDraw.Draw(im)
    for k in kutular:
        d.rectangle(k, fill=BEYAZ)


# ---------------------------------------------------------------- kız
def boya(im):
    a = np.array(im)
    rgb = a[..., :3].astype(int)
    mx, mn = rgb.max(2), rgb.min(2)
    alfa = a[..., 3] > 0
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    koyu = (mx < 95) & (a[..., 3] > 60)
    lab, _ = ndimage.label(koyu)
    cizgi_ = koyu & (np.bincount(lab.ravel())[lab] > 260)
    # saç: ten rengi olmayan sarı-bej; elbisenin sarı göbekleri küçük kaldığı için açma işlemiyle düşer
    sari = (rgb[..., 0] > rgb[..., 2] + 28) & (rgb[..., 0] > rgb[..., 1] - 4) & (rgb[..., 1] > rgb[..., 2] + 18) & (mx > 95)
    sac = ndimage.binary_opening(sari & (yy < 1370), iterations=3)
    lab, _ = ndimage.label(sac)
    sac = sac & (np.bincount(lab.ravel())[lab] > 2500)              # papatya göbekleri küçük kalır, düşer
    sac = ndimage.binary_dilation(sac, iterations=7) & ~koyu & (rgb[..., 0] > rgb[..., 2] + 12)
    sac |= alfa & ~koyu & (yy < 420) & (rgb[..., 0] > rgb[..., 2] + 12) & (xx > 300)       # alın kenarındaki ince bukleler
    ten = mn > 238                                                 # boyun ve kollar: çizgiyle çevrili beyaz bölge
    lab, _ = ndimage.label(ndimage.binary_opening(ten, iterations=6))
    ten = np.isin(lab, [lab[y, x] for y, x in ((900, 660), (1560, 220), (1560, 1080)) if lab[y, x]])
    ten = ndimage.binary_dilation(ten, iterations=9) & (mn > 190)
    elbise = alfa & (yy > 868) & ~koyu & ~sac & ~ten & ~((yy < 990) & (mn > 225) & (xx > 500) & (xx < 790))
    elbise |= alfa & (yy > 900) & koyu & ~cizgi_
    a[elbise, :3] = (74, 122, 98)
    k = np.clip(rgb[..., 1] / 204, .35, 1.08)[..., None]
    a[sac, :3] = np.clip(np.array([112, 70, 46]) * k, 0, 255)[sac]
    return Image.fromarray(a, "RGBA")


def kat(d, *p):
    """Kol kumaşının kıvrımları."""
    for q in p:
        cizgi(d, 7, *egri(*q))


def fener(d, x, y, k, kumas, kol):
    """Kaldırılmış kolda, sapından tutulan fener. (x, y) elin ortası, k ölçek, kol = omuzdan dirseğe ve bileğe giysi çokgeni."""
    p = lambda *n: [(x + a * k, y + b * k) for a, b in n]
    w = max(6, round(9 * k))
    alan(d, w, *kol, dolgu=kumas)
    alan(d, w, *p((-52, 10), (58, 10), (78, 150), (0, 165)), dolgu=BEYAZ)                                 # bilek
    cizgi(d, w, *egri(*p((-78, 160), (0, -150), (78, 160))))                                             # sap
    alan(d, w, *p((-88, 170), (-42, 104), (42, 104), (88, 170)), dolgu=(96, 74, 58, 255))                # külah
    alan(d, w, *p((-76, 170), (76, 170), (64, 355), (-64, 355)), dolgu=(255, 214, 92, 255))              # cam
    d.polygon([(a * S, b * S) for a, b in p((0, 205), (-34, 285), (34, 285))], fill=(255, 244, 196, 255))
    elips(d, *p((0, 295))[0], 35 * k, 46 * k, (255, 244, 196, 255))
    elips(d, *p((0, 306))[0], 18 * k, 28 * k, (240, 128, 40, 255))
    cizgi(d, w - 1, *p((-38, 170), (-32, 355)))
    cizgi(d, w - 1, *p((38, 170), (32, 355)))
    alan(d, w, *p((-86, 355), (86, 355), (98, 404), (-98, 404)), dolgu=(96, 74, 58, 255))                # taban
    for n, (a, b) in enumerate(((-44, -4), (-15, -12), (15, -12), (43, -4))):                            # sapı saran dört parmak
        q = p((a, b))[0]
        d.rounded_rectangle([(q[0] - 18 * k) * S, (q[1] - 40 * k) * S, (q[0] + 18 * k) * S, (q[1] + 42 * k) * S], round(17 * k * S),
                            fill=BEYAZ, outline=SIYAH, width=(w - 1) * S)
    q = p((64, 10))[0]                                                                                    # başparmak
    d.rounded_rectangle([(q[0] - 17 * k) * S, (q[1] - 34 * k) * S, (q[0] + 17 * k) * S, (q[1] + 40 * k) * S], round(16 * k * S),
                        fill=BEYAZ, outline=SIYAH, width=(w - 1) * S)


def kiz():
    t = Image.open(D / "kaynak/kiz_kaynak.png").convert("RGBA")
    t = boya(t.resize((t.width * 2, t.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)))
    a = np.array(t)                                                # allık ve alındaki nokta: düz beyaz yüz
    rgb = a[..., :3].astype(int)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    yuz = (yy > 200) & (yy < 800) & (xx > 530) & (xx < 1000)
    a[yuz & (rgb.min(2) > 195)] = 255
    a[..., 3] = np.where(ndimage.binary_erosion(a[..., 3] > 128, iterations=2, border_value=1), a[..., 3], 0)      # beyaz saçak
    a[..., 3] = np.asarray(Image.fromarray(a[..., 3]).filter(ImageFilter.GaussianBlur(1)))
    t = Image.fromarray(a, "RGBA")
    beyazla(t, (586, 334, 738, 498), (838, 326, 952, 376), (850, 376, 984, 496), (712, 682, 892, 748), (660, 245, 692, 272))
    genis = Image.new("RGBA", (t.width + 200, t.height), (0, 0, 0, 0))
    genis.alpha_composite(t)
    kolsuz = np.array(genis)
    kolsuz[1452:, 992:] = 0                                        # fener tutan kol yukarıda: eski ön kol silinir
    kolsuz = Image.fromarray(kolsuz, "RGBA")
    yesil = (74, 122, 98, 255)
    kol = ((1112, 1040), (1190, 1040), (1236, 1030), (1196, 790), (1276, 776), (1400, 1230), (1396, 1330), (1330, 1390), (1150, 1370), (1096, 1210))

    a = kolsuz.copy()                                              # "Feneri söndürme baba, boğulur!"
    def yalvar(d):
        goz(d, 666, 452, 60, 58, 17, 2, 18, 9)
        goz(d, 912, 452, 50, 56, 15, 2, 17, 9)
        cizgi(d, 13, *egri((584, 382), (646, 354), (722, 328)))
        cizgi(d, 13, *egri((852, 326), (906, 342), (950, 372)))
        agiz(d, 806, 716, 60, 54, 10)
        fener(d, 1200, 650, 1.0, yesil, kol)
        kat(d, ((1352, 1150), (1300, 1200), (1296, 1262)), ((1384, 1250), (1330, 1270), (1312, 1330)), ((1290, 900), (1276, 960), (1290, 1010)))
    ciz(a, yalvar)
    a.save(D / "kiz_fener.png")

    b = kolsuz.copy()                                              # "Evleneceğim adam!"
    def diren(d):
        goz(d, 666, 454, 58, 48, 17, 4, 21, 9)
        goz(d, 912, 454, 48, 47, 15, 4, 20, 9)
        cizgi(d, 13, *egri((590, 368), (656, 352), (732, 374)))
        cizgi(d, 13, *egri((846, 374), (898, 350), (950, 366)))
        agiz(d, 806, 714, 54, 42, 10)
        fener(d, 1200, 650, 1.0, yesil, kol)
        kat(d, ((1352, 1150), (1300, 1200), (1296, 1262)), ((1384, 1250), (1330, 1270), (1312, 1330)), ((1290, 900), (1276, 960), (1290, 1010)))
    ciz(b, diren)
    b.save(D / "kiz_diren.png")

    s = genis.copy()                                               # "Adımı bağırıyordu... Sustu"
    def sok(d):
        goz(d, 666, 456, 70, 70, 16, 4, 12, 10)
        goz(d, 912, 456, 58, 66, 15, 4, 11, 10)
        cizgi(d, 15, *egri((580, 384), (642, 362), (728, 324)))
        cizgi(d, 15, *egri((850, 322), (908, 344), (956, 376)))
        agiz(d, 806, 724, 56, 74, 11, dis=False)
        for x, y, r in ((622, 520, 11), (934, 516, 10)):              # gözün altından süzülen yaş
            alan(d, 6, (x - r * .6, y), (x + r * .6, y), *egri((x + r * .8, y + 20), (x + r * 1.7, y + 96), (x + r * 1.5, y + 118)),
                 *egri((x + r * 1.5, y + 118), (x, y + 150), (x - r * 1.5, y + 118)), (x - r * .9, y + 40), dolgu=SU)
        damla(d, 1068, 470, 22)
    ciz(s, sok)
    s.save(D / "kiz_sok.png")


# ---------------------------------------------------------------- baba (koordinatlar kaynağın 3 katı)
def baba():
    t = Image.open(D / "kaynak/baba_kaynak.png").convert("RGBA")
    t = t.resize((t.width * 3, t.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 90, 2)).crop((0, 0, 1203, 1290))
    a = np.array(t)
    rgb = a[..., :3].astype(int)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    mx = rgb.max(2)
    sac = (yy < 425) & (a[..., 3] > 200) & (mx > 20) & (mx < 110) & (rgb[..., 0] > rgb[..., 2] + 3)      # koyu saç: kır
    sac = ndimage.binary_opening(sac, iterations=2)
    a[sac, :3] = np.where((mx[sac] > 38)[:, None], (176, 176, 180), (150, 150, 155))
    parlak = (rgb.min(2) > 185) & (a[..., 3] > 0) & (((yy < 400) & (yy > 175) & (xx < 415)) | ((xx > 905) & (yy > 142) & (yy < 340 - .22 * (xx - 905))) | ((xx > 1040) & (yy > 142) & (yy < 300)) | ((xx < 300) & (yy > 960)))
    lab, _ = ndimage.label(parlak)                                 # saçtaki ve omuzdaki beyaz parlamalar kenar hatası gibi duruyordu
    parlak &= np.bincount(lab.ravel())[lab] < 9000
    a[parlak & (yy < 500), :3] = (206, 206, 210)
    a[parlak & (yy > 500), :3] = (78, 60, 42)
    omuz = (xx < 300) & (yy > 960) & (a[..., 3] > 0) & (a[..., :3].min(2) > 34)                    # omuz parlaması düz cüppe rengine
    a[ndimage.binary_dilation(omuz, iterations=3) & (a[..., :3].max(2) > 25), :3] = (57, 42, 28)
    a[..., 3] = np.where(ndimage.binary_erosion(a[..., 3] > 128, iterations=4), a[..., 3], 0)      # kesimden kalan beyaz saçak
    a[..., 3] = np.asarray(Image.fromarray(a[..., 3]).filter(ImageFilter.GaussianBlur(1.2)))
    t = Image.fromarray(a, "RGBA")
    beyazla(t, (645, 413, 795, 492), (922, 428, 1036, 506), (788, 384, 808, 408), (908, 372, 926, 426), (740, 730, 950, 782), (540, 705, 566, 820))
    genis = Image.new("RGBA", (1400, 1290), (0, 0, 0, 0))
    genis.alpha_composite(t)

    def sakal(d):
        gri, cizgi_r = (188, 188, 192, 255), (96, 96, 100, 255)
        dis_ = ((478, 404), (486, 500), (506, 610), (530, 700), (548, 790), (606, 860), (640, 945), (712, 1000), (770, 1070), (842, 1050),
                (905, 1078), (950, 990), (1000, 930), (1018, 850), (1052, 780), (1062, 700), (1092, 620), (1086, 560))
        ic = ((1058, 640), (1010, 706), (960, 716), (905, 700), (862, 712), (815, 702), (752, 730), (692, 722), (628, 660), (574, 590), (528, 500), (516, 398))
        alan(d, 9, *dis_, *ic, dolgu=gri)
        for x, boy in ((515, 70), (585, 110), (655, 60), (735, 100), (800, 60), (935, 90), (985, 60)):       # saç bandı: tutamlar
            yb = 412 - .135 * (x - 440)
            alan(d, 4, (x - 9, yb), (x - 3, yb - boy), (x + 9, yb - 2), dolgu=SIYAH)
        for x, y, boy in ((480, 210, 90), (550, 190, 110), (620, 170, 90), (695, 160, 120), (770, 155, 90), (840, 150, 80), (900, 150, 110)):
            cizgi(d, 5, *egri((x, y), (x - 8, y + boy / 2), (x + 2, y + boy)), renk=cizgi_r)
        for p in (((560, 650), (580, 740), (630, 800)), ((620, 720), (640, 810), (700, 880)), ((680, 780), (700, 870), (750, 950)),
                  ((760, 850), (770, 930), (800, 1000)), ((850, 860), (846, 940), (850, 1010)), ((930, 840), (926, 910), (904, 990)),
                  ((980, 780), (976, 850), (950, 910)), ((1030, 720), (1024, 780), (1000, 830)), ((700, 910), (715, 940), (735, 970))):
            cizgi(d, 6, *egri(*p), renk=cizgi_r)
        cizgi(d, 6, *egri((840, 722), (790, 722), (742, 762)), renk=cizgi_r)
        cizgi(d, 6, *egri((884, 722), (930, 724), (966, 758)), renk=cizgi_r)

    a = genis.copy()                                               # "Bu saatte kim yüzüyor?": kuşkulu
    def kusku(d):
        sakal(d)
        goz(d, 716, 488, 62, 44, 18, 3, 22, 9)
        goz(d, 980, 492, 50, 42, 14, 3, 21, 9)
        cizgi(d, 16, *egri((634, 440), (706, 420), (790, 436)))
        cizgi(d, 16, *egri((922, 414), (978, 388), (1036, 414)))
        agiz(d, 852, 786, 66, 36, 9)
    ciz(a, kusku)
    a.save(D / "baba_kuskulu.png")

    b = genis.copy()                                               # "Söndürmem... Kayalara tutacağım": soğuk öfke
    def ofke(d):
        sakal(d)
        goz(d, 716, 494, 62, 37, 18, 0, 21, 9)
        goz(d, 980, 498, 50, 36, 14, 0, 20, 9)
        cizgi(d, 19, *egri((632, 418), (712, 428), (800, 474)))
        cizgi(d, 19, *egri((912, 474), (978, 428), (1038, 416)))
        agiz(d, 852, 788, 74, 44, 9)
        fener(d, 1210, 640, .78, (57, 42, 28, 255), ((1030, 1010), (1130, 1000), (1230, 940), (1206, 750), (1268, 738), (1372, 1090), (1366, 1180),
                                                     (1300, 1240), (1000, 1240)))
        kat(d, ((1330, 1030), (1280, 1075), (1276, 1130)), ((1354, 1120), (1300, 1140), (1286, 1190)))
    ciz(b, ofke)
    b.save(D / "baba_ofkeli.png")


if __name__ == "__main__":
    kiz()
    baba()
