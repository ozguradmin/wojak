"""urfa-balikligol-baliklari: kadın (A, sol) ve balığı tutan adam (B, sağ).

    python episodes/urfa-balikligol-baliklari/chars/uret.py

Kaynaklar (wojakland, hazır çizim): kaynak/hijab_trad_wife_wojak.png, kaynak/blue_beanie_wojak.png. İkisi de kurgu kişidir.
Yapılanlar: kadın 2 kat büyütüldü, düz siyah örtü mor oldu, kıvrım çizgileri eklendi, gözler yuvarlak; adamın teni açıldı, yüz
varyantları çizildi. Dosyaların hepsi sağa bakar.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

D = Path(__file__).parent
S = 3
SIYAH, BEYAZ = (0, 0, 0, 255), (255, 255, 255, 255)
AGIZ, DIL = (60, 22, 24, 255), (200, 88, 98, 255)
MAVI = (150, 205, 245, 255)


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
    """Kuadratik Bezier noktaları."""
    (a, b), (c, e), (f, g) = p
    return [((1 - t) ** 2 * a + 2 * (1 - t) * t * c + t * t * f, (1 - t) ** 2 * b + 2 * (1 - t) * t * e + t * t * g)
            for t in np.linspace(0, 1, n)]


def damla(d, x, y, r):
    d.polygon([(x * S, (y - 2.1 * r) * S), ((x - r) * S, y * S), ((x + r) * S, y * S)], fill=SIYAH)
    elips(d, x, y, r, r, SIYAH)
    d.polygon([(x * S, (y - 1.5 * r) * S), ((x - .72 * r) * S, y * S), ((x + .72 * r) * S, y * S)], fill=MAVI)
    elips(d, x, y, .74 * r, .74 * r, MAVI)


# ---------------------------------------------------------------- adam
def adam_taban():
    a = np.array(Image.open(D / "kaynak/blue_beanie_wojak.png").convert("RGBA")).astype(float)
    lab, n = ndimage.label(a[..., 3] > 40)                       # başın üstünde kalan küçük leke
    boy = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    a[..., 3][lab != 1 + int(np.argmax(boy))] = 0
    ten, yeni = np.array([191, 165, 149.]), np.array([243, 222, 208.])
    w = np.clip(1 - np.linalg.norm(a[..., :3] - ten, axis=2) / 130, 0, 1)
    w = np.where(w > .75, 1, w)[..., None]
    a[..., :3] = np.clip(a[..., :3] + w * (yeni - ten), 0, 255)
    im = Image.fromarray(a.astype("uint8"), "RGBA")
    d = ImageDraw.Draw(im)                                        # tırtıklı kaşlar silinir, temizi çizilir
    d.polygon([(690, 392), (712, 352), (752, 338), (792, 342), (788, 398), (764, 404), (738, 414), (680, 424)], fill=TEN)
    d.polygon([(896, 356), (971, 356), (971, 396), (930, 418), (896, 424)], fill=TEN)

    def kas(d):
        cizgi(d, 9, (972, 322), (974, 396))                       # saç tutamlarının açık kalan kenarı
        cizgi(d, 9, (686, 398), (714, 352), (752, 336))
    ciz(im, kas)
    return im


TEN = (243, 222, 208, 255)


def duz_kas(d):
    cizgi(d, 19, *egri((694, 404), (728, 376), (778, 370)))
    cizgi(d, 19, *egri((900, 384), (936, 384), (968, 398)))


def adam():
    t = adam_taban()

    def yama(im, *cok):                                           # ten rengi yama; kenarı iz bırakmasın diye yumuşatmasız
        for p in cok:
            ImageDraw.Draw(im).polygon(p, fill=TEN)

    tam = np.array(t)
    koyu = tam[..., :3].max(axis=2) < 185                         # kapalı ağız çizgisi: bıyık ile sakal arasındaki ince çizgi
    kalin = ndimage.binary_dilation(ndimage.binary_opening(koyu, iterations=8), iterations=11)
    c = np.zeros_like(koyu)
    c[770:848, 694:930] = (koyu & ~kalin)[770:848, 694:930]
    tam[ndimage.binary_dilation(c, iterations=2) & ~kalin] = TEN
    lab, n = ndimage.label(tam[..., :3].max(axis=2) < 215)        # geriye kalan küçük kırıntılar
    boy = ndimage.sum(np.ones_like(lab), lab, range(n + 1))
    k = np.zeros_like(koyu)
    k[770:848, 694:930] = ((boy < 700)[lab] & (lab > 0))[770:848, 694:930]
    tam[ndimage.binary_dilation(k, iterations=3) & ~((boy >= 700)[lab] & (lab > 0))] = TEN
    t = Image.fromarray(tam, "RGBA")

    k = t.copy()                                                  # "Binlerce var, kim anlar?": konuşan, aldırmaz
    def konus(d):
        duz_kas(d)
        elips(d, 812, 826, 56, 30, AGIZ, 9)
        d.chord([768 * S, 804 * S, 856 * S, 840 * S], 180, 360, fill=BEYAZ)
    ciz(k, konus)
    k.save(D / "adam_konusan.png")

    g = t.copy()                                                  # "Masal bunlar, yağı kızdır": sırıtan
    def sirit(d):
        duz_kas(d)
        d.polygon([(x * S, y * S) for x, y in egri((728, 800), (815, 905), (918, 806))], fill=AGIZ)
        d.polygon([(x * S, y * S) for x, y in egri((738, 806), (815, 856), (908, 812))], fill=BEYAZ)
        cizgi(d, 9, *egri((728, 800), (815, 905), (918, 806)))
        cizgi(d, 8, (728, 800), (918, 806))
    ciz(g, sirit)
    g.save(D / "adam_siritan.png")

    b = t.copy()                                                  # son replik: gözbebeği solmuş, iri göz, açık ağız
    hd = np.array(t)
    yama(b, [(858, 356), (970, 356), (976, 545), (858, 545)], [(990, 500), (1009, 500), (1009, 562), (984, 566)])
    ImageDraw.Draw(b).ellipse((596, 352, 804, 552), fill=TEN)
    ImageDraw.Draw(b).ellipse((876, 386, 1020, 578), fill=TEN)

    def kor(d):
        for x, y, rx, ry in ((702, 484, 74, 72), (944, 512, 64, 68)):
            elips(d, x, y, rx, ry, BEYAZ, 10)
            elips(d, x + 8, y + 2, rx * .46, ry * .46, (205, 214, 220, 255))
        cizgi(d, 20, *egri((628, 402), (690, 372), (768, 352)))
        cizgi(d, 20, *egri((876, 372), (940, 384), (992, 420)))
        elips(d, 806, 872, 62, 74, AGIZ, 11)
        elips(d, 808, 912, 36, 24, DIL)
        for x, y, r in ((1186, 340, 22), (1222, 450, 26), (1190, 570, 20)):
            damla(d, x, y, r)
    ciz(b, kor)
    sac = (np.abs(hd[..., :3].astype(int) - np.array([58, 46, 46])).max(axis=2) < 14)   # saç tutamı yeni gözün önünde kalsın
    sac[:, :520] = sac[600:, :] = sac[340:520, 850:985] = False
    sac = ndimage.binary_opening(sac, iterations=2)
    m = Image.fromarray((ndimage.binary_dilation(sac, iterations=9) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1))
    kat = t.copy()
    koyu = hd[..., :3].max(axis=2) < 95
    m = Image.fromarray((np.array(m) * (koyu | sac)).astype("uint8"))
    b.paste(kat, (0, 0), m)
    b.save(D / "adam_kor.png")


# ---------------------------------------------------------------- kadın
def kadin_taban():
    im = Image.open(D / "kaynak/hijab_trad_wife_wojak.png").convert("RGBA")
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    a = np.array(im)
    koyu = (a[..., :3].max(axis=2) < 110) & (a[..., 3] > 128)
    lab, n = ndimage.label(koyu)
    boy = ndimage.sum(koyu, lab, range(1, n + 1))
    ortu = lab == 1 + int(np.argmax(boy))
    pad = np.pad(ortu, ((2, 40), (2, 2)), mode="constant")
    pad[-40:, :] = pad[-41, :]                                    # alt kenar kontursuz
    ic = ndimage.distance_transform_edt(pad)[2:-40, 2:-2]
    w = np.clip(ic - 9, 0, 1)[..., None]
    a[..., :3] = (a[..., :3] * (1 - w) + np.array([112, 74, 128]) * w).astype("uint8")
    im = Image.fromarray(a, "RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle((590, 370, 772, 425), fill=BEYAZ)                 # kaşlar ve kirpikli gözler
    d.rectangle((874, 362, 1006, 415), fill=BEYAZ)
    d.rectangle((584, 425, 765, 545), fill=BEYAZ)
    d.rectangle((890, 415, 1034, 548), fill=BEYAZ)
    d.rectangle((728, 764, 936, 836), fill=BEYAZ)                 # dudak
    a = np.array(im).astype(float)
    a[..., :3] *= np.array([252, 235, 225]) / 255                 # yüz tonu adamınkine yaklaşır
    im = Image.fromarray(a.astype("uint8"), "RGBA")

    def kivrim(d):                                                # örtü kıvrımları
        for p in (((365, 330), (330, 640), (455, 860)), ((420, 1010), (640, 1130), (980, 960)), ((300, 1180), (640, 1330), (1010, 1130)),
                  ((180, 1330), (260, 1500), (240, 1790)), ((1100, 1290), (1060, 1500), (1090, 1790)), ((500, 110), (720, 60), (930, 150))):
            cizgi(d, 8, *egri(*p))
    ciz(im, kivrim)
    return im


def goz(d, bx, by):
    for x, y, rx, ry in ((682, 500, 62, 56), (948, 500, 54, 56)):
        elips(d, x, y, rx, ry, BEYAZ, 9)
        elips(d, x + bx, y + by, 23, 25, SIYAH)
        elips(d, x + bx + 8, y + by - 9, 7, 7, BEYAZ)


def kadin():
    t = kadin_taban()
    u = t.copy()                                                  # "Sakın o balığı tutma!": bağıran
    def bagir(d):
        goz(d, 20, 4)
        cizgi(d, 11, *egri((610, 404), (680, 392), (752, 424)))
        cizgi(d, 11, *egri((888, 424), (940, 392), (1002, 402)))
        elips(d, 824, 812, 58, 64, AGIZ, 10)
        d.chord([784 * S, 758 * S, 864 * S, 806 * S], 180, 360, fill=BEYAZ)
        elips(d, 824, 846, 32, 20, DIL)
    ciz(u, bagir)
    u.save(D / "kadin_bagiran.png")

    k = t.copy()                                                  # "Yiyen kör oluyor": korkmuş
    def kork(d):
        goz(d, 14, 8)
        cizgi(d, 11, *egri((602, 416), (660, 376), (744, 372)))
        cizgi(d, 11, *egri((890, 368), (950, 374), (1008, 412)))
        elips(d, 824, 806, 44, 30, AGIZ, 9)
        for x, y, r in ((1168, 430, 20), (1200, 540, 24), (1166, 650, 18)):
            damla(d, x, y, r)
    ciz(k, kork)
    k.save(D / "kadin_korkan.png")


if __name__ == "__main__":
    adam()
    kadin()
    print("tamam")
