"""hosap-kalesi-usta: hazır kıyafetli iki karakter ve ustanın ters köşe yüzü.

    python episodes/hosap-kalesi-usta/chars/uret.py

Kaynaklar (kaynak/ altında; tools/wojak_site.py get ile indirildi, şeffaf kenarı kırpıldı):
  usta_kaynak.png  wojakland "Medieval Peasant 2 Wojak" (medieval_peasant_2_wojak.png, 651x703): deri başlık, kır kirli
                   sakal, kırmızı zikzak işlemeli ceket. A (sol), adsız kale ustası; gözler sağa bakar.
  bey_kaynak.png   wojakland "Turban 2 Chad" (turban_2_chad.png, 409x457): ak sarık, kır sakal, lacivert kaftan.
                   B (sağ), bey (yüz sakin; gerçek kişiye kötü yüz konmaz). Dosya sola bakar.
Yapılanlar: ikisi de 2x LANCZOS + UnsharpMask(2,60,2) (el kitabı §10; kaynaklar küçük), kontur opak.
  usta_sakin: kaynağın kendisi (tam boy; göğüsten kesince yüz beyin yüzünden çok büyük kalıyordu).
  usta_sok:   aynı kutu; kaşlar/gözler silinip iri yuvarlak göz + küçük bebek (sağa), iç ucu kalkık kalın kaş,
              "O" ağız (eski ağız çizgisi sakal grisiyle örtülür), alında 4 düzensiz mavi çizgi, başın önünde 3 damla.
Bakış yönü dosyanın kendisine göre kaydedilir (python -m wojak yon ...); episode.yaml'da faces: yok.
Çizim yardımcıları midas-mezari-altin/chars/uret.py'den kopyalandı.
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
GRI_ACIK = (195, 195, 195)
GRI_KOYU = (127, 127, 127)
MAVI = (70, 120, 220, 255)


def buyut(ad):
    im = kontur_sabitle(Image.open(KAYNAK / ad).convert("RGBA"))
    from PIL import ImageFilter
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    return kontur_sabitle(im)


def usta_temel():
    im = buyut("usta_kaynak.png")                               # tam boy (yüz beyle dengeli kalsın)
    pad = Image.new("RGBA", (im.width + 150, im.height), (0, 0, 0, 0))
    pad.paste(im, (0, 0))
    return pad


def agiz_sil(im):
    """Ağız çizgisi (x 760-1045, y 965-1040) sakalın içinde: sakalın iki grisinden (195, 127) olmayan her piksel
    aynı sütunda en yakın gri pikselle doldurulur (kenar yumuşatma izi de kalmasın)."""
    a = np.array(im).astype(np.int32)
    x0, y0, x1, y1 = 752, 955, 1055, 1048
    def gri_mi(c):
        return abs(c[0] - c[1]) < 6 and abs(c[1] - c[2]) < 6 and (abs(c[0] - 195) < 8 or abs(c[0] - 127) < 8)
    orj = a.copy()
    for x in range(x0, x1):
        for y in range(y0, y1):
            if gri_mi(orj[y, x]):
                continue
            for d in range(1, 60):
                bul = None
                for yy in (y - d, y + d):
                    if not (y0 <= yy < y1) and gri_mi(orj[yy, x]):
                        bul = orj[yy, x]
                        break
                    if y0 <= yy < y1 and gri_mi(orj[yy, x]):
                        bul = orj[yy, x]
                        break
                if bul is not None:
                    a[y, x, :3] = bul[:3]
                    a[y, x, 3] = 255
                    break
    return Image.fromarray(a.astype(np.uint8))


def usta_sok(im):
    im = sil(im, kutu(585, 420, 860, 648), TEN, tol=-1)        # sol kaş + göz + kaş arası çizgi
    im = sil(im, kutu(968, 430, 1165, 668), TEN, tol=-1)       # sağ kaş + göz + çizgi
    im = agiz_sil(im)
    c = Cizim(im, seed=11)
    c.elips(722, 585, 80, 64, dolgu=WHITE, w=11)
    c.elips(756, 592, 15, 15, dolgu=BLACK)
    c.elips(1072, 598, 64, 54, dolgu=WHITE, w=11)
    c.elips(1100, 604, 14, 14, dolgu=BLACK)
    c.cizgi([(610, 492), (705, 470), (808, 428)], 15)
    c.cizgi([(985, 438), (1070, 458), (1158, 492)], 14)
    c.elips(905, 1000, 56, 50, dolgu=(45, 12, 12, 255), w=12)
    for i, (x0, y0) in enumerate([(700, 330), (760, 352), (690, 378), (800, 402)]):
        pts = [(x0 + k * 30, y0 + (6 if k % 2 else -6) + c.rng.uniform(-2, 2)) for k in range(6)]
        c.cizgi(pts, 6, renk=MAVI, titrek=0.6)
    return ter(c.im, [(1318, 470, 42), (1372, 600, 36), (1316, 715, 28)])


def bey():
    return buyut("bey_kaynak.png")


if __name__ == "__main__":
    u = usta_temel()
    kaydet(u, "usta_sakin")
    kaydet(usta_sok(u.copy()), "usta_sok")
    kaydet(bey(), "bey_sakin")
