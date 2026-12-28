"""kutahya-aizanoi-fiyat-duvari: köle (A, sol) ve efendisi (B, sağ); ikisi de kurgu.

    python episodes/kutahya-aizanoi-fiyat-duvari/chars/uret.py

Kaynaklar (wojakland, hazır çizim): kaynak/kole_kaynak.png "Peasant Wojak", kaynak/efendi_kaynak.png "Roman Emperor 2 Chad".
Yapılanlar: 2 kat büyütme; kölenin yüzündeki lekeler ve gölge silindi, saçı koyu kahve oldu, yüz varyantları çizildi;
saçının tepesi yuvarlatıldı; efendinin gövdesi aşağı uzatıldı.
Dosyaların hepsi sağa bakar.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

D = Path(__file__).parent
S = 3
SIYAH, BEYAZ = (0, 0, 0, 255), (255, 255, 255, 255)
TEN, TEN_B, SAC = (250, 222, 200, 255), (255, 212, 189, 255), (74, 48, 32, 255)
AGIZ, DIL = (60, 22, 24, 255), (200, 88, 98, 255)
SU, ALIN = (150, 205, 245, 255), (60, 120, 230, 255)


def ciz(im, is_):
    k = Image.new("RGBA", (im.width * S, im.height * S), (255, 255, 255, 0))
    is_(ImageDraw.Draw(k))
    im.alpha_composite(k.resize(im.size, Image.LANCZOS))


def cizgi(d, w, *p, renk=SIYAH):
    d.line([(x * S, y * S) for x, y in p], fill=renk, width=round(w * S), joint="curve")
    for x, y in p:
        d.ellipse([(x - w / 2) * S, (y - w / 2) * S, (x + w / 2) * S, (y + w / 2) * S], fill=renk)


def poli(d, *p, renk):
    d.polygon([(x * S, y * S) for x, y in p], fill=renk)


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


def iki_kat(ad):
    t = Image.open(D / "kaynak" / ad).convert("RGBA")
    t = t.resize((t.width * 2, t.height * 2), Image.LANCZOS)
    return t


def puruzsuz(t):
    """Piksel basamaklı kenarları yumuşatır (renkler düz kalır)."""
    a = np.array(t).astype(float)
    a[a[..., 3] < 8, :3] = 0
    a = np.stack([ndimage.median_filter(a[..., i], size=9) for i in range(4)], 2)
    a = np.stack([ndimage.gaussian_filter(a[..., i], 2.2) for i in range(4)], 2)
    a[..., 3] = np.clip((a[..., 3] - 100) * 3.2, 0, 255)
    return Image.fromarray(a.clip(0, 255).astype("uint8"), "RGBA").filter(ImageFilter.UnsharpMask(2, 60, 2))


# ---------------------------------------------------------------- köle
def kole_taban():
    t = iki_kat("kole_kaynak.png")
    a = np.array(t).astype(float)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    l = a[..., :3].mean(2)
    renkli = (a[..., 0] - a[..., 2]) > 14                      # kahverengi gömlek (ve yüz lekeleri)
    bas = (yy < 905) & (xx > 270) & (xx < 960) & ~(renkli & (yy > 790))
    gomlek = ndimage.binary_dilation(renkli & (yy > 790), iterations=9)
    bas &= ~gomlek
    k = np.clip((l - 135) / 45, 0, 1)[..., None]               # gölge beyaz, gri çizgi siyah
    a[bas, :3] = (k * np.array(TEN[:3]))[bas]
    a = a.astype("uint8")
    # kenardaki beyaz tırtık: gömlek sınırındaki açık gri pikseller
    sac = (l < 40) & (yy < 345) & (a[..., 3] > 200)
    lab, _ = ndimage.label(sac)
    sac = lab == np.bincount(lab.ravel())[1:].argmax() + 1
    ic = ndimage.binary_erosion(sac, iterations=9)
    a[ic, :3] = SAC[:3]
    t = puruzsuz(Image.fromarray(a, "RGBA"))

    def yuz(d):
        poli(d, (395, 262), (560, 222), (700, 218), (850, 256), (876, 300), (894, 400), (904, 500), (896, 596), (846, 690),
             (800, 762), (740, 784), (660, 778), (580, 722), (512, 655), (470, 590), (460, 500), (400, 480), (330, 450), (326, 330),
             renk=TEN)
        # perçem: düz saç sınırı bere gibi duruyordu
        for x0, y0, x1, y1, x2, y2 in ((322, 262, 334, 352, 384, 246), (378, 248, 408, 296, 470, 224), (462, 226, 520, 262, 560, 208),
                                       (548, 206, 612, 270, 650, 202), (642, 202, 690, 240, 738, 210), (730, 208, 800, 276, 832, 232),
                                       (824, 232, 862, 268, 884, 244)):
            poli(d, (x0, y0 - 26), (x0, y0), *egri((x0, y0), ((x0 + x1) / 2 - 8, (y0 + y1) / 2 + 14), (x1, y1)),
                 *egri((x1, y1), ((x1 + x2) / 2 + 2, (y1 + y2) / 2 + 12), (x2, y2)), (x2, y2 - 26), renk=SAC)
            cizgi(d, 9, *egri((x0, y0), ((x0 + x1) / 2 - 8, (y0 + y1) / 2 + 14), (x1, y1)),
                  *egri((x1, y1), ((x1 + x2) / 2 + 2, (y1 + y2) / 2 + 12), (x2, y2)))
        for p in (((420, 60), (350, 130), (345, 215)), ((500, 50), (430, 120), (425, 200)), ((590, 45), (560, 110), (565, 170)),
                  ((680, 48), (690, 110), (670, 165)), ((760, 80), (800, 140), (795, 205))):
            cizgi(d, 7, *egri(*p))
        cizgi(d, 9, *egri((764, 492), (766, 540), (800, 566)), *egri((800, 566), (802, 590), (788, 622)), (764, 616))   # burun
        cizgi(d, 9, *egri((684, 574), (640, 572), (656, 606)), (684, 616))
        cizgi(d, 8, (712, 610), (730, 610))
        cizgi(d, 8, *egri((437, 512), (434, 580), (470, 632)))
    ciz(t, yuz)
    return t


def tepe(im):
    """Saçın tepesi kaynakta düz kesikti: üste pay eklenip yuvarlatılır."""
    k = Image.new("RGBA", (im.width, im.height + 40), (0, 0, 0, 0))
    k.paste(im, (0, 40))

    def yay(d):
        ust = egri((424, 70), (560, -14), (742, 74))
        poli(d, *ust, (742, 90), (424, 90), renk=SAC)
        cizgi(d, 9, *ust)
    ciz(k, yay)
    return k


def kole():
    t = kole_taban()

    a = t.copy()                                       # "Duvarda insanın fiyatı yazıyor!"
    def saskin(d):
        goz(d, 592, 432, 60, 54, 18, 0, 20, 8)
        goz(d, 834, 436, 48, 52, 14, 0, 19, 8)
        cizgi(d, 13, *egri((510, 352), (580, 306), (654, 334)))
        cizgi(d, 13, *egri((776, 332), (830, 304), (874, 346)))
        cizgi(d, 8, *egri((566, 640), (556, 670), (570, 706)))
        agiz(d, 724, 702, 62, 46, 9)
    ciz(a, saskin)
    tepe(a).save(D / "kole_saskin.png")

    k = t.copy()                                       # "Köle kaç para?"
    def tedirgin(d):
        goz(d, 592, 436, 54, 40, 20, 4, 19, 8)
        goz(d, 834, 440, 44, 39, 16, 4, 18, 8)
        cizgi(d, 13, *egri((514, 372), (580, 352), (656, 318)))
        cizgi(d, 13, *egri((774, 314), (830, 342), (878, 366)))
        cizgi(d, 8, *egri((520, 484), (570, 504), (626, 492)))
        cizgi(d, 8, *egri((568, 636), (556, 664), (566, 700)))
        agiz(d, 724, 700, 40, 24, 8, dil=False)
        damla(d, 952, 380, 18)
    ciz(k, tedirgin)
    tepe(k).save(D / "kole_tedirgin.png")

    s = t.copy()                                       # "Efendim... beni neden pazara getirdin?"
    def sok(d):
        for p in (((548, 304), (600, 292), (648, 302)), ((690, 290), (730, 278), (770, 292)), ((612, 330), (690, 316), (740, 330)),
                  ((800, 300), (830, 294), (858, 306))):
            cizgi(d, 8, *egri(*p), renk=ALIN)
        goz(d, 588, 446, 72, 74, 16, 4, 11, 9)
        goz(d, 838, 450, 54, 70, 13, 4, 10, 9)
        cizgi(d, 15, *egri((498, 392), (570, 366), (660, 336)))
        cizgi(d, 15, *egri((772, 334), (834, 360), (884, 386)))
        cizgi(d, 8, *egri((540, 540), (584, 556), (630, 542)))
        agiz(d, 726, 706, 56, 66, 11, dis=False)
        damla(d, 958, 372, 20)
        damla(d, 972, 480, 23)
        damla(d, 950, 596, 18)
    ciz(s, sok)
    tepe(s).save(D / "kole_sok.png")


# ---------------------------------------------------------------- efendi (koordinatlar 2 kat büyütülmüş dosyada)
def efendi():
    t = iki_kat("efendi_kaynak.png").filter(ImageFilter.UnsharpMask(2, 60, 2))
    # gövde aşağı uzar: kıvrımlar aynı sütunda sürer (olcek 1.12 ile ek yeri ekranın en altında, düğmelerin arkasında kalır)
    a = np.array(t)[:-6]
    t = Image.fromarray(np.concatenate([a, np.repeat(a[-1:], 200, axis=0)]), "RGBA")
    t.save(D / "efendi_sakin.png")                     # "Eşeğin fiyatı da yazıyor"

    g = t.copy()                                       # "İki eşek ediyor": yan bakış, tek kaş havada, sırıtış
    def sinsi(d):
        poli(d, (900, 410), (1000, 392), (1110, 404), (1122, 500), (1100, 572), (1000, 588), (935, 572), (905, 500), renk=TEN_B)
        poli(d, (1194, 412), (1290, 404), (1376, 440), (1384, 560), (1350, 596), (1236, 588), (1222, 556), (1194, 552), renk=TEN_B)
        goz(d, 1016, 540, 62, 32, 34, 2, 22, 8)
        goz(d, 1300, 550, 50, 30, 26, 2, 20, 8)
        poli(d, (946, 500), (1084, 500), (1084, 528), (1016, 520), (946, 536), renk=TEN_B)
        poli(d, (1242, 512), (1356, 512), (1354, 540), (1300, 530), (1244, 542), renk=TEN_B)
        cizgi(d, 9, (950, 534), (1016, 520), (1080, 528))
        cizgi(d, 9, (1248, 540), (1300, 530), (1352, 540))
        cizgi(d, 13, *egri((912, 470), (1000, 452), (1096, 486)))
        cizgi(d, 13, *egri((1228, 452), (1296, 408), (1362, 446)))
    ciz(g, sinsi)
    g.save(D / "efendi_sinsi.png")


if __name__ == "__main__":
    kole()
    efendi()
