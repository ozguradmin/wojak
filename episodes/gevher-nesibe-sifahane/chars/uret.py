"""gevher-nesibe-sifahane: hazır kıyafetli iki karakter ve yüz varyantları.

    python episodes/gevher-nesibe-sifahane/chars/uret.py

Kaynaklar (kaynak/ altında, indirildiği gibi):
  gevher_kaynak.png  wojakland "Veil Trad Wife" (https://wojakland.com/gmedia/veil_trad_wife-png/), 671x921; koyu başörtülü,
                     koyu elbiseli kadın. Videoda B: Gevher Nesibe (canlandırma). Kıyafete dokunulmaz.
  sultan_kaynak.png  HF clayshoaf/Wojaks 4_Yes_Chad/12665 "Zianid Sultan" (orta çağ, 476-1492), 409x457; beyaz sarık,
                     kır sakal, mavi kaftan, profil. Videoda A: Sultan Keyhüsrev (canlandırma). İlk seçilen
                     wojakland "Genghis Khan Wojak" posterize/bloklu olduğu için (görsel hakem, tur 1) bırakıldı.
Yapılanlar (2x LANCZOS + UnsharpMask):
  - gevher: göğüsten kesildi (1x y 0-640). gevher_kaygi: pembe dudak silindi, aşağı kıvrık ağız, iç ucu kalkık kaş
    (cevri-kalfa-1808 tarifi). gevher_hasta (ters köşe): solgun ten, allık silindi, yarı kapalı göz + koyu göz altı,
    iki yanaktan gözyaşı, aşağı kıvrık ağız.
  - sultan: 3x büyütme + kontur sabitleme; kır sakal ve saç koyu kahveye boyandı (genç ağabey).
Yardımcılar cevri-kalfa-1808/chars/uret.py'den kopyalandı.
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
KAYNAK = HERE / "kaynak"
sys.path.insert(0, str(ROOT / "tools"))
import kit_varyant  # noqa: E402

SS = 4
BLACK = (0, 0, 0, 255)
WHITE = (255, 255, 255, 255)


def poly_mask(size, pts) -> np.ndarray:
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).polygon([tuple(p) for p in pts], fill=255)
    return np.array(m) > 0


def sil(im, pts, renk, tol=10):
    a = np.array(im).astype(np.int32)
    m = poly_mask(im.size, pts)
    d = np.abs(a[..., :3] - np.array(renk)).sum(-1)
    m &= (d > tol) & (a[..., 3] > 0)
    a[m, :3] = renk
    a[m, 3] = 255
    return Image.fromarray(a.astype(np.uint8))


def kutu(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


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

    def poligon(self, pts, dolgu):
        m, d = self._maske()
        d.polygon([(x * SS, y * SS) for x, y in pts], fill=255)
        self._bas(m, dolgu)


def ter(im, damlalar):
    tmp = HERE / "__kit_tmp.png"
    im.save(tmp)
    try:
        kit_varyant.make(tmp, {"drops": [list(d) for d in damlalar]}, tmp)
        return Image.open(tmp).convert("RGBA").copy()
    finally:
        tmp.unlink(missing_ok=True)


def kontur_sabitle(im):
    """Kesimde yarı saydam kalmış siyah kontur piksellerini (koyu RGB, alfa > 30) tam opak yapar."""
    a = np.array(im).astype(np.int32)
    m = (a[..., :3].sum(-1) < 240) & (a[..., 3] > 30)
    a[m, 3] = 255
    return Image.fromarray(a.astype(np.uint8))


def kaydet(im, ad):
    out = HERE / f"{ad}.png"
    im.save(out, optimize=True)
    print(f"-> {out.relative_to(ROOT)}  {im.width}x{im.height}")



TEN = (255, 255, 255)
from PIL import ImageFilter  # noqa: E402


def buyut(im, k):
    im = im.resize((im.width * k, im.height * k), Image.LANCZOS)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    out = rgb.convert("RGBA")
    out.putalpha(im.getchannel("A"))
    return out


def siyah_sil(im, b, esik=640):
    """Kutudaki koyu (siyah çizgi) pikselleri beyaza çevirir; sakal/bıyık kahvesi kalır."""
    a = np.array(im).astype(np.int32)
    x0, y0, x1, y1 = b
    blok = a[y0:y1, x0:x1]
    rgb = blok[..., :3]
    m = ((rgb.max(-1) - rgb.min(-1)) < 30) & (rgb.sum(-1) < esik) & (blok[..., 3] > 0)  # yalnız gri/siyah
    blok[m, :3] = 255
    blok[m, 3] = 255
    return Image.fromarray(a.astype(np.uint8))




K = 2
S = lambda *v: [x * K for x in v]  # noqa: E731
MAVI = (60, 120, 230, 255)
GOZYASI = (120, 185, 245, 255)
HALKA = (120, 95, 125, 255)
TEN = (240, 225, 218)
SOLGUN = (226, 226, 214)


def gevher_temel():
    im = kontur_sabitle(Image.open(KAYNAK / "gevher_kaynak.png").convert("RGBA"))
    im = im.crop((0, 0, im.width, 640))
    return buyut(im, K)


def kaygi(im, ten=TEN):
    for b in [(326, 203, 414, 226), (466, 198, 538, 224), (398, 400, 506, 438)]:
        im = sil(im, kutu(*S(*b)), ten, tol=-1)
    c = Cizim(im, seed=7)
    c.cizgi([tuple(S(334, 221)), tuple(S(358, 216)), tuple(S(384, 210)), tuple(S(406, 201))], 4.6 * K)
    c.cizgi([tuple(S(474, 200)), tuple(S(496, 206)), tuple(S(516, 212)), tuple(S(532, 219))], 4.6 * K)
    c.cizgi([tuple(S(420, 424)), tuple(S(436, 419)), tuple(S(452, 417)), tuple(S(468, 419)), tuple(S(484, 425))], 4.4 * K)
    return c.im


def solgun(im):
    """Yüz ve kulak teni (açık ten pikselleri, bağlı bölge; scipy.ndimage.label) ve allık solgun griye."""
    from scipy import ndimage
    a = np.array(im).astype(np.int32)
    rgb = a[..., :3]
    acik = (rgb.min(-1) > 175) & (rgb[..., 0] >= rgb[..., 2]) & (a[..., 3] > 0)
    lab, _ = ndimage.label(acik)
    for sx, sy in [(440, 330), (440, 230), (268, 285), (400, 500)]:
        k = lab[sy * K, sx * K]
        if k:
            rgb[lab == k] = SOLGUN
    a[..., :3] = rgb
    return Image.fromarray(a.astype(np.uint8))


def gevher_hasta(im):
    im = solgun(im)
    im = kaygi(im, ten=SOLGUN)
    # gözleri sil (kirpikler dahil), yarı kapalı yorgun göz çiz
    for b in [(296, 226, 420, 298), (462, 232, 560, 292)]:
        im = sil(im, kutu(*S(*b)), SOLGUN, tol=-1)
    c = Cizim(im, seed=13)
    for cx, cy, rx in [(372, 266, 34), (508, 264, 30)]:
        c.elips(*S(cx, cy + 6, rx, 14), dolgu=WHITE)
        c.elips(*S(cx + 8, cy + 12, 9, 8), dolgu=BLACK)
        # göz kapağı: gözün üst yarısını ten rengiyle kapat, kalın düz kapak çizgisi
        c.poligon([tuple(S(cx - rx - 4, cy - 20)), tuple(S(cx + rx + 4, cy - 20)), tuple(S(cx + rx + 4, cy + 4)),
                   tuple(S(cx - rx - 4, cy + 4))], dolgu=SOLGUN + (255,))
        c.cizgi([tuple(S(cx - rx, cy + 6)), tuple(S(cx, cy + 3)), tuple(S(cx + rx, cy + 6))], 5.2 * K)
        c.cizgi([tuple(S(cx - rx + 2, cy + 18)), tuple(S(cx, cy + 22)), tuple(S(cx + rx - 2, cy + 18))], 2.6 * K)
        # koyu göz altı
        c.cizgi([tuple(S(cx - rx + 4, cy + 30)), tuple(S(cx, cy + 36)), tuple(S(cx + rx - 4, cy + 30))], 3.4 * K, renk=HALKA)
        c.cizgi([tuple(S(cx - rx + 10, cy + 40)), tuple(S(cx, cy + 45)), tuple(S(cx + rx - 10, cy + 40))], 2.6 * K, renk=HALKA)
    # gözyaşı: iki gözün dış altından yanağa
    for pts in [[(344, 286), (340, 312), (338, 340), (340, 366)], [(532, 284), (536, 310), (537, 336), (535, 360)]]:
        c.cizgi([tuple(S(*p)) for p in pts], 7.0 * K, renk=GOZYASI, titrek=0.2)
    c.elips(*S(340, 370, 6, 7), dolgu=GOZYASI)
    c.elips(*S(535, 364, 6, 7), dolgu=GOZYASI)
    return c.im


def kirinti_sil(im, en_az=400):
    """Ana gövdeden kopuk küçük alfa kırıntılarını (kesimden kalan noktalar) siler."""
    from scipy import ndimage
    a = np.array(im)
    lab, n = ndimage.label(a[..., 3] > 0)
    if n > 1:
        boy = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        for i, b in enumerate(boy, 1):
            if b < en_az:
                a[lab == i, 3] = 0
    return Image.fromarray(a)


def sakal_koyu(im):
    """Kır sakal ve saç (düz gri dolgu) koyu kahveye: prensesin ağabeyi genç dursun (görsel hakem, tur 2)."""
    a = np.array(im).astype(np.int32)
    rgb = a[..., :3]
    gri = (rgb.max(-1) - rgb.min(-1) < 14) & (rgb.min(-1) > 95) & (rgb.max(-1) < 175) & (a[..., 3] > 0)
    rgb[gri] = (88, 58, 40)
    return Image.fromarray(a.astype(np.uint8))


def sultan_sakin():
    return sakal_koyu(kirinti_sil(buyut(kontur_sabitle(Image.open(KAYNAK / "sultan_kaynak.png").convert("RGBA")), 3)))


if __name__ == "__main__":
    g = gevher_temel()
    kaydet(kaygi(g.copy()), "gevher_kaygi")
    kaydet(gevher_hasta(g.copy()), "gevher_hasta")
    kaydet(sultan_sakin(), "sultan_sakin")
