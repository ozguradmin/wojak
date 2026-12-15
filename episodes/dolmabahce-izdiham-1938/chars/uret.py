"""dolmabahce-izdiham-1938: hazır kıyafetli iki karakter ve ters köşe yüz varyantı.

    python episodes/dolmabahce-izdiham-1938/chars/uret.py

Kaynaklar:
  kaynak/isci_ankara.png   episodes/ankara-ulus-ucak-1963/chars/a_isci.png'nin kopyası (kasket, krem gömlek, askı):
                           A, sıradan İstanbullu vatandaş. Dokunulmadı -> vatandas.png.
  kaynak/polis_kaynak.png  wojakland "New York Cop Wojak" (wl:new_york_cop_wojak.png, 862x846, şeffaf): lacivert
                           siperli kep + lacivert üniforma, klasik beyaz yüz; burun ve göz bebekleri sağa. B, kapıdaki
                           polis. Kepteki rozetin üstündeki "000 777" yazısı rozetin altın rengiyle örtüldü (yazı/ülke
                           işareti kalmasın), ortadaki mavi halka koyu altına çevrildi; kıyafete başka dokunulmadı.
polis_sok (B, aynı kutu): gözler silinip iri yuvarlak göz + küçük göz bebeği (sağa), alındaki iki kısa çizgi silinip iç
ucu kalkık kalın kaş, alında 4 düzensiz mavi çizgi, ağız çizgisi silinip "O" ağız, başın önünde (kontur dışında) üç ter
damlası. Çizim yardımcıları haydarpasa-patlamasi-1917/chars/uret.py'den kopyalandı.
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








def genislet(im, sag=125):
    out = Image.new("RGBA", (im.width + sag, im.height), (0, 0, 0, 0))
    out.alpha_composite(im, (0, 0))
    return out


def agiz_sil(im, b):
    """Kutudaki siyah ağız çizgisini beyaza çevirir; bıyığın kahvesine 5 px'ten yakın koyu kontura dokunmaz."""
    from scipy import ndimage
    a = np.array(im).astype(np.int32)
    x0, y0, x1, y1 = b
    rgb = a[..., :3]
    kahve = ((rgb.max(-1) - rgb.min(-1)) >= 30) & (rgb.sum(-1) < 300) & (a[..., 3] > 0)
    yakin = ndimage.binary_dilation(kahve, iterations=5)
    siyah = ((rgb.max(-1) - rgb.min(-1)) < 30) & (rgb.sum(-1) < 750) & (a[..., 3] > 0)
    m = np.zeros(siyah.shape, bool)
    m[y0:y1, x0:x1] = True
    m &= siyah & ~yakin
    a[m, :3] = 255
    return Image.fromarray(a.astype(np.uint8))



ALTIN = (214, 160, 62)
MAVI = (70, 130, 220, 255)


def rozet_yazisiz(im):
    """Rozetteki "000 777" yazısını siler: yazı kutusunda (452-548 x 152-190) rozetin altın tonundan uzak pikseller
    (yazı ve kenar yumuşatması) 2 px genişletilip cv2.inpaint (TELEA, r=4) ile çevredeki altınla doldurulur.
    Mavi halka (y < 150) ve rozetin dış konturu kutunun dışında kalır."""
    import cv2
    from scipy import ndimage
    a = np.array(im)
    rgb = a[..., :3].astype(np.int32)
    uzak = np.abs(rgb - np.array(ALTIN)).sum(-1) > 70
    m = np.zeros(uzak.shape, bool)
    m[152:190, 452:548] = True
    m &= uzak
    m = ndimage.binary_dilation(m, iterations=2)
    m[:152] = False
    m[190:] = False
    bgr = cv2.cvtColor(np.ascontiguousarray(a[..., :3]), cv2.COLOR_RGB2BGR)
    out = cv2.inpaint(bgr, m.astype(np.uint8) * 255, 4, cv2.INPAINT_TELEA)
    a[..., :3] = cv2.cvtColor(out, cv2.COLOR_BGR2RGB)
    # rozetin ortasındaki mavi halka (x 450-560, y 60-160; yalnız rozetin altın alanının içinde) koyu altına: tek renk amblem kalsın
    rgb = a[..., :3].astype(np.int32)
    altin = (rgb[..., 0] > 150) & (rgb[..., 1] > 95) & (rgb[..., 2] < 130)
    rozet = ndimage.binary_fill_holes(ndimage.binary_closing(altin, iterations=4))
    rozet = ndimage.binary_erosion(rozet, iterations=3)
    mavi = np.zeros(rgb.shape[:2], bool)
    mavi[55:165, 445:565] = True
    mavi &= rozet & (rgb[..., 2] > rgb[..., 0] + 20) & (a[..., 3] > 0)
    a[mavi, :3] = (150, 108, 40)
    return Image.fromarray(a)


def polis_sok(im):
    """Hatlar (polis 1x, 843x831): sol göz 362-452 x 398-442, sağ göz 540-606 x 402-447; siper alt konturu y ~345-352;
    alındaki kısa çizgiler (448-462, 362-392) ve (528-545, 366-404); ağız çizgisi 425-565 x 590-615;
    yüzün sağ konturu x ~645-650 (y 420-560)."""
    im = sil(im, kutu(356, 394, 458, 446), TEN, tol=-1)
    im = sil(im, kutu(536, 398, 612, 452), TEN, tol=-1)
    im = siyah_sil(im, (440, 358, 470, 396), esik=760)
    im = siyah_sil(im, (522, 362, 550, 408), esik=760)
    im = siyah_sil(im, (420, 585, 572, 622), esik=760)
    c = Cizim(im, seed=23)
    c.elips(408, 424, 40, 31, dolgu=WHITE, w=9)
    c.elips(573, 428, 33, 28, dolgu=WHITE, w=9)
    c.elips(424, 428, 8.5, 8.5, dolgu=BLACK)
    c.elips(588, 432, 8, 8, dolgu=BLACK)
    c.cizgi([(372, 386), (405, 381), (446, 368)], 9)
    c.cizgi([(540, 372), (572, 384), (604, 391)], 9)
    for i, (x0, y0) in enumerate([(388, 362), (434, 357), (481, 359), (529, 361)]):
        c.cizgi([(x0, y0), (x0 + 10, y0 - 4), (x0 + 21, y0 + 1), (x0 + 33, y0 - 3)], 4.6, renk=MAVI, titrek=0.6)
    c.elips(496, 612, 21, 25, dolgu=(95, 30, 30, 255), w=8)
    return ter(c.im, [(684, 432, 19), (694, 506, 15), (686, 568, 12)])


if __name__ == "__main__":
    import shutil
    shutil.copy(KAYNAK / "isci_ankara.png", HERE / "vatandas.png")
    print("-> vatandas.png kopyalandı")
    polis = rozet_yazisiz(kontur_sabitle(Image.open(KAYNAK / "polis_kaynak.png").convert("RGBA")))
    kaydet(polis, "polis_sakin")
    kaydet(polis_sok(polis.copy()), "polis_sok")
