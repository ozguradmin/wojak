"""van-meher-kapi: hazır kıyafetli iki karakter ve yüz varyantları.

    python episodes/van-meher-kapi/chars/uret.py

Kaynaklar (kaynak/ altında, wojakland):
  kiz_kaynak.png   wl:eastern_europe_headscarf_tradwife_wojak.png (627x865): başörtülü, basma elbiseli kız. A (sol).
  baba_kaynak.png  wl:muslim_4_wojak.png (1032x1144): kürk kenarlı sarık, sakal. B (sağ), kurgu baba.
Düzenlemeler: gri başörtüsü yeşile; kız_saskin (iri göz, açık ağız), kiz_hevesli (açık gülüş, kalkık kaş);
baba_bagiran (bağıran ağız), baba_sok (iri göz, iç ucu kalkık kaş, "O" ağız, mavi alın çizgisi, ter damlası).
Çizim yardımcıları kazdagi-sarikiz/chars/uret.py'den kopyalandı.
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
KAYNAK = HERE / "kaynak"
sys.path.insert(0, str(ROOT / "tools"))
import kit_varyant  # noqa: E402

SS = 4
BLACK = (0, 0, 0, 255)
WHITE = (255, 255, 255, 255)
MAVI = (60, 120, 230, 255)
PAY = 80   # sağa saydam pay (damlalar kontur dışında kalsın)


def catmull(pts, n=14):
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(P[-2])
    return out


class Cizim:
    def __init__(self, im, seed=1):
        self.im = im
        self.rng = random.Random(seed)

    def _maske(self):
        W, H = self.im.size
        m = Image.new("L", (W * SS, H * SS), 0)
        return m, ImageDraw.Draw(m)

    def _bas(self, m, renk):
        W, H = self.im.size
        m = m.resize((W, H), Image.LANCZOS).point(lambda v: max(0, min(255, (v - 64) * 2)))
        self.im.paste(Image.new("RGBA", (W, H), renk), (0, 0), m)

    def cizgi(self, pts, w, renk=BLACK, titrek=0.3):
        p = catmull(pts) if len(pts) > 2 else list(pts)
        ph = self.rng.random() * 6
        p = [(x + titrek * math.sin(i * 0.41 + ph), y + titrek * math.cos(i * 0.33 + ph)) for i, (x, y) in enumerate(p)]
        m, d = self._maske()
        q = [(x * SS, y * SS) for x, y in p]
        d.line(q, fill=255, width=round(w * SS), joint="curve")
        r = w * SS / 2
        for x, y in (q[0], q[-1]):
            d.ellipse([x - r, y - r, x + r, y + r], fill=255)
        self._bas(m, renk)

    def elips(self, cx, cy, rx, ry, dolgu=None, w=0, renk=BLACK):
        b = [(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS]
        if dolgu is not None:
            m, d = self._maske()
            d.ellipse(b, fill=255)
            self._bas(m, dolgu)
        if w:
            m, d = self._maske()
            d.ellipse(b, outline=255, width=round(w * SS))
            self._bas(m, renk)


def ter(im, damlalar):
    tmp = HERE / "__kit_tmp.png"
    im.save(tmp)
    try:
        kit_varyant.make(tmp, {"drops": [list(d) for d in damlalar]}, tmp)
        return Image.open(tmp).convert("RGBA").copy()
    finally:
        tmp.unlink(missing_ok=True)


def kontur_sabitle(im):
    a = np.array(im).astype(np.int32)
    m = (a[..., :3].sum(-1) < 240) & (a[..., 3] > 30)
    a[m, 3] = 255
    return Image.fromarray(a.astype(np.uint8))


def kaydet(im, ad):
    out = HERE / f"{ad}.png"
    im.save(out, optimize=True)
    print(f"-> {out.relative_to(ROOT)}  {im.width}x{im.height}")


def govde_uzat(im, ek=230):
    """Babanın göğsünü düz palto ve kapanan yaka ile aşağı uzatır (motorun son satırı germesi çizgi bırakıyordu)."""
    H = im.height
    t = Image.new("RGBA", (im.width, H + ek), (0, 0, 0, 0))
    t.paste(im, (0, 0))
    palto = tuple(np.array(im)[H - 20, 200])
    c = Cizim(t)

    def cokgen(pts, renk):
        m, d = c._maske()
        d.polygon([(x * SS, y * SS) for x, y in pts], fill=255)
        c._bas(m, renk)

    a = H - 2
    cokgen([(8, a), (-30, H + ek), (1080, H + ek), (1022, a)], palto)
    c.cizgi([(10, a - 4), (-22, H + ek)], 15, titrek=0)
    c.cizgi([(1021, a - 4), (1070, H + ek)], 15, titrek=0)
    cokgen([(478, a), (712, a), (668, H + 120), (655, H + ek), (615, H + ek), (590, H + 130)], BLACK)
    cokgen([(503, a), (553, a), (622, H + 120), (608, H + 128)], (80, 80, 80, 255))
    cokgen([(646, a), (672, a), (660, H + 22)], (*SAKAL, 255))
    return c.im


def sil(im, kutular, renk=(255, 255, 255), esik=235):
    """Kutulardaki koyu çizgileri (komşu kontura değmeden) zemin rengiyle doldurur."""
    a = np.array(im).copy()
    for x0, y0, x1, y1 in kutular:
        k = a[y0:y1, x0:x1]
        m = nd.binary_dilation(k[..., :3].astype(int).mean(-1) < esik, iterations=3) & (k[..., 3] > 0)
        k[m, :3] = renk
        k[m, 3] = 255
    return Image.fromarray(a)


def agiz(c, dis, ic, w, dis_bandi=None, dil=None):
    """Kapalı eğriyle açık ağız: koyu iç, isteğe bağlı üst diş bandı ve dil."""
    p = [(x * SS, y * SS) for x, y in catmull(dis + [dis[0]])]
    m, d = c._maske()
    d.polygon(p, fill=255)
    c._bas(m, ic)
    for pts, renk in ((dil, (205, 95, 105, 255)), (dis_bandi, WHITE)):
        if pts:
            m2, d2 = c._maske()
            d2.polygon([(x * SS, y * SS) for x, y in pts], fill=255)
            c._bas(Image.fromarray(np.minimum(np.array(m), np.array(m2))), renk)
    c.cizgi(dis + [dis[0]], w)


IC = (48, 12, 16, 255)


def kiz_taban():
    im = kontur_sabitle(Image.open(KAYNAK / "kiz_kaynak.png").convert("RGBA"))
    a = np.array(im).astype(np.float64)
    r, g, b, al = (a[..., i] for i in range(4))
    lum = (r + g + b) / 3
    aday = (al > 0) & (np.abs(r - g) < 14) & (np.abs(g - b) < 14) & (lum > 38) & (lum < 215)
    lab, _ = nd.label(aday)
    tohum = [(300, 150), (120, 330), (400, 720), (301, 8), (352, 12), (328, 18), (368, 470), (420, 493)]
    gri = np.isin(lab, list({lab[y, x] for x, y in tohum} - {0}))
    gri[490:548, 428:470] = False    # elbisedeki gri çiçekler boyanmasın
    a[gri, :3] = np.clip(np.array([38, 128, 104]) * np.clip(lum[gri] / 117, 0.6, 1.3)[:, None], 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def kiz_saskin(im):
    im = sil(im, [(272, 188, 362, 280), (408, 188, 476, 212), (408, 212, 489, 278), (338, 372, 442, 420)])
    c = Cizim(im, seed=3)
    c.elips(318, 245, 33, 32, dolgu=WHITE, w=7)
    c.elips(446, 247, 27, 30, dolgu=WHITE, w=7)
    c.elips(330, 247, 10, 11, dolgu=BLACK)
    c.elips(456, 249, 9, 10, dolgu=BLACK)
    c.cizgi([(278, 190), (300, 174), (326, 170), (352, 178)], 8)
    c.cizgi([(414, 178), (434, 169), (454, 172), (472, 188)], 8)
    agiz(c, [(362, 388), (392, 380), (422, 388), (428, 406), (412, 430), (390, 436), (368, 428), (356, 406)], IC, 6,
         dis_bandi=[(355, 375), (430, 375), (430, 396), (355, 396)], dil=[(370, 436), (376, 420), (392, 415), (408, 420), (414, 436)])
    return c.im


def kiz_hevesli(im):
    im = sil(im, [(272, 188, 362, 280), (408, 188, 476, 212), (408, 212, 489, 278), (338, 372, 442, 420)])
    c = Cizim(im, seed=4)
    c.elips(318, 247, 31, 27, dolgu=WHITE, w=7)
    c.elips(446, 249, 26, 25, dolgu=WHITE, w=7)
    c.elips(330, 249, 15, 16, dolgu=BLACK)
    c.elips(456, 251, 13, 14, dolgu=BLACK)
    c.elips(335, 243, 4.5, 4.5, dolgu=WHITE)
    c.elips(460, 246, 4, 4, dolgu=WHITE)
    c.cizgi([(278, 200), (300, 182), (326, 177), (354, 186)], 8)
    c.cizgi([(412, 186), (434, 176), (454, 180), (472, 196)], 8)
    agiz(c, [(342, 380), (366, 386), (392, 388), (418, 385), (440, 377), (434, 402), (414, 424), (390, 430), (364, 422), (348, 402)],
         IC, 6, dis_bandi=[(335, 370), (445, 370), (445, 393), (420, 400), (392, 403), (364, 401), (335, 393)],
         dil=[(366, 430), (374, 416), (391, 411), (408, 416), (414, 430)])
    return c.im


def baba_taban():
    im = kontur_sabitle(Image.open(KAYNAK / "baba_kaynak.png").convert("RGBA"))
    t = Image.new("RGBA", (im.width + PAY, im.height), (0, 0, 0, 0))
    t.paste(im, (0, 0))
    a = np.array(t)
    global SAKAL
    SAKAL = tuple(int(v) for v in a[870, 640, :3])
    # ağız ve bıyık altı boşluğu sakal rengiyle doldur
    k = a[732:838, 570:732]
    k[..., :3] = SAKAL
    k[..., 3] = 255
    return govde_uzat(Image.fromarray(a))


def baba_bagiran(im):
    c = Cizim(im, seed=5)
    agiz(c, [(596, 756), (640, 744), (688, 754), (704, 786), (690, 832), (650, 850), (610, 834), (590, 790)], IC, 11,
         dis_bandi=[(580, 730), (715, 730), (715, 774), (580, 774)], dil=[(612, 850), (624, 822), (650, 814), (676, 822), (688, 850)])
    return c.im


def baba_telas(im):
    """Bağıran baba, gözleri irileşmiş (4. sahne: gerilim artar)."""
    im = sil(im, [(500, 536, 600, 584), (697, 545, 772, 600)])
    c = Cizim(im, seed=6)
    c.elips(548, 560, 44, 36, dolgu=WHITE, w=11)
    c.elips(742, 566, 36, 36, dolgu=WHITE, w=11)
    c.elips(564, 562, 14, 14, dolgu=BLACK)
    c.elips(755, 568, 13, 13, dolgu=BLACK)
    return baba_bagiran(c.im)


def baba_sok(im):
    im = sil(im, [(455, 400, 745, 462), (466, 470, 646, 532), (680, 470, 788, 540), (500, 536, 600, 584), (697, 545, 772, 600)])
    a = np.array(im)
    # sağ kaşın kontura değen ucu
    k = a[466:500, 770:792]
    k[k[..., 3] > 0, :3] = 255
    c = Cizim(Image.fromarray(a), seed=7)
    c.elips(548, 556, 54, 52, dolgu=WHITE, w=11)
    c.elips(744, 562, 42, 48, dolgu=WHITE, w=11)
    c.elips(566, 560, 11, 11, dolgu=BLACK)
    c.elips(758, 566, 10, 10, dolgu=BLACK)
    c.cizgi([(478, 508), (520, 494), (566, 474), (606, 446)], 18)
    c.cizgi([(690, 448), (722, 474), (752, 488), (782, 496)], 18)
    agiz(c, [(648, 744), (676, 756), (690, 790), (680, 834), (650, 852), (620, 836), (608, 792), (620, 756)], IC, 11,
         dil=[(616, 852), (628, 828), (650, 820), (672, 828), (682, 852)])
    for pts in ([(480, 440), (505, 430), (530, 436)], [(545, 424), (570, 416), (596, 422)], [(614, 426), (640, 417), (664, 424)],
                [(684, 420), (706, 414), (728, 422)], [(560, 402), (600, 396), (640, 402)]):
        c.cizgi(pts, 7, renk=MAVI)
    return ter(c.im, [(868, 470, 20), (884, 580, 18), (868, 690, 17)])


if __name__ == "__main__":
    k = kiz_taban()
    kaydet(kiz_saskin(k.copy()), "kiz_saskin")
    kaydet(kiz_hevesli(k.copy()), "kiz_hevesli")
    b = baba_taban()
    kaydet(baba_bagiran(b.copy()), "baba_bagiran")
    kaydet(baba_telas(b.copy()), "baba_telas")
    kaydet(baba_sok(b.copy()), "baba_sok")
