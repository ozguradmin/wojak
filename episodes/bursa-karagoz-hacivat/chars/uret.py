"""bursa-karagoz-hacivat: hazır kıyafetli iki düz wojak ve ters köşe yüz varyantı.

    python episodes/bursa-karagoz-hacivat/chars/uret.py

Tur 1 görsel hakem MUST'ları üzerine (gölgeli "Muslim 2 Wojak" ve gerçekçi "Arab Chad" profili, yama gibi şok yüzü)
iki karakter de düz MS-Paint wojak ailesinden seçildi.
Kaynaklar (kaynak/ altında; tools/wojak_site.py get ile indirildi, şeffaf kenarı kırpıldı):
  muslim_kaynak.png   wojakland "Muslim Wojak" (https://wojakland.com/gmedia/muslim_wojak-png/), 1117x1027: beyaz takke,
                      kahve sakal, beyaz giysi, düz ten. A (sol): duvarcı ustası (efsanede Hacivat).
  sarikli_kaynak.png  wojakland "Muslim Wojak" (Muslim_Wojak.png, https://wojakland.com/gmedia/muslim_wojak-png-2/),
                      784x955: klasik beyaz wojak yüzü, gri-beyaz sarık. B (sağ): demirci (efsanede Karagöz).
                      (konya-mevlana-sanduka'da derviş olarak kullanılmıştı.)
Yapılanlar:
  - usta_sakin: kaynaktaki öfkeli/iğrenmiş yüz (çatık alın kırışıkları, açık ağız, dışa bakan bebekler) sakin, kaygılı yüze
    çevrildi: kırışıklar ve gözler ten rengiyle silinip klasik wojak gözü (üst kapak çizgisi + siyah bebek, içeri bakan)
    çizildi; açık ağız silinip uçları hafif aşağı kapalı ağız çizildi. Göğüsten kesik.
  - demirci_sakin: kaynağın kendisi; hüzünlü düz ağız hafif gülümsemeye çevrildi (umursamaz demirci, sırıtma değil).
  - demirci_sok: aynı kutu; kaşlar ve gözler silinip iri yuvarlak göz + küçük bebek, iç ucu kalkık kaş, "O" ağız, alında
    5 düzensiz mavi çizgi, yüzün önünde (sağda, kontur dışında) 3 damla. Çizgi kalınlığı kaynağınki (~9 px).
Bakış yönü dosyanın kendisine göre kaydedilir (python -m wojak yon ...); episode.yaml'da faces: yok.
Çizim yardımcıları hezarfen-galata-ucusu/chars/uret.py'den kopyalandı.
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

TEN_U = (235, 182, 138)   # ustanın ten rengi (kaynaktan ölçüldü)
PAD_D = 110               # demircinin sağına açılan boşluk (damlalar yüzün önüne, kontur dışına)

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




def usta():
    im = kontur_sabitle(Image.open(KAYNAK / "muslim_kaynak.png").convert("RGBA"))
    # alın ve kaş arası kırışıklar (öfke) silinir
    im = sil(im, kutu(655, 160, 722, 218), TEN_U, tol=-1)
    im = sil(im, kutu(632, 258, 668, 292), TEN_U, tol=-1)
    im = sil(im, kutu(728, 264, 752, 306), TEN_U, tol=-1)
    # gözler silinir
    im = sil(im, [(500, 292), (648, 292), (652, 348), (505, 348)], TEN_U, tol=-1)
    im = sil(im, [(738, 300), (836, 298), (836, 350), (738, 350)], TEN_U, tol=-1)
    # açık ağız silinir (sakalın içindeki ten lekesi korunur)
    im = sil(im, [(572, 436), (650, 424), (760, 436), (796, 470), (786, 546), (700, 550), (600, 542), (570, 492)],
             TEN_U, tol=-1)
    c = Cizim(im, seed=3)
    # sakin, hafif kaygılı gözler: üst kapak + siyah bebek (sağa, karşıdakine) + beyaz parıltı + kısa alt kapak
    c.cizgi([(536, 316), (580, 306), (632, 310)], 10)
    c.elips(608, 323, 15, 15, dolgu=BLACK)
    c.elips(603, 318, 4, 4, dolgu=WHITE)
    c.cizgi([(560, 338), (600, 341)], 6)
    c.cizgi([(746, 318), (785, 310), (822, 314)], 10)
    c.elips(806, 326, 14, 14, dolgu=BLACK)
    c.elips(801, 321, 4, 4, dolgu=WHITE)
    c.cizgi([(764, 340), (800, 342)], 6)
    # kapalı ağız, uçları hafif aşağı (kaygı)
    c.cizgi([(628, 500), (660, 490), (705, 488), (748, 498)], 10)
    return c.im


def demirci_temel():
    im = kontur_sabitle(Image.open(KAYNAK / "sarikli_kaynak.png").convert("RGBA"))
    pad = Image.new("RGBA", (im.width + PAD_D, im.height), (0, 0, 0, 0))
    pad.paste(im, (0, 0))
    return pad


def demirci_sakin(im):
    """Kaynak 784x955 (+110 sağ boşluk). Ölçülen hatlar: ağız çizgisi 445-600 x 748-785, sol göz 365-470 x 510-565,
    sağ göz 580-665 x 520-575, sol kaş 430-500 x 445-470, sağ kaş 565-645 x 455-520, burun 460-605 x 580-700,
    yüz üst sınırı (sarık) y ~360-400. Çizgi ~9 px."""
    im = sil(im, kutu(440, 740, 605, 790), (255, 255, 255), tol=-1)
    c = Cizim(im, seed=4)
    c.cizgi([(452, 760), (490, 772), (540, 774), (592, 758)], 9)
    return c.im


def demirci_sok(im):
    im = sil(im, kutu(440, 740, 605, 790), (255, 255, 255), tol=-1)
    im = sil(im, [(366, 440), (520, 432), (520, 585), (366, 585)], (255, 255, 255), tol=-1)
    im = sil(im, [(555, 440), (680, 440), (684, 588), (606, 588), (555, 520)], (255, 255, 255), tol=-1)
    c = Cizim(im, seed=9)
    # iri yuvarlak gözler, küçük bebekler sağa (yüzün baktığı yön)
    c.elips(422, 540, 50, 44, dolgu=WHITE, w=9)
    c.elips(440, 542, 11, 11, dolgu=BLACK)
    c.elips(624, 548, 42, 40, dolgu=WHITE, w=9)
    c.elips(640, 550, 10, 10, dolgu=BLACK)
    # kaşlar yukarıda, iç uçları (burun tarafı) kalkık
    c.cizgi([(370, 482), (420, 470), (488, 446)], 11)
    c.cizgi([(578, 448), (622, 462), (668, 482)], 11)
    # "O" ağız
    c.elips(522, 768, 30, 38, dolgu=(70, 20, 20, 255), w=9)
    # alında mavi soğuk ter çizgileri (düzensiz, hafif S)
    MAVI = (60, 120, 230, 255)
    for x, y0, L, s in [(450, 400, 30, 1), (490, 394, 36, -1), (530, 392, 38, 1), (570, 396, 34, -1), (610, 404, 28, 1)]:
        c.cizgi([(x, y0), (x + 4 * s, y0 + L * 0.5), (x - 2 * s, y0 + L)], 7, renk=MAVI, titrek=0.5)
    return ter(c.im, [(790, 470, 34), (812, 560, 28), (786, 640, 22)])


if __name__ == "__main__":
    u = usta()
    kaydet(u.crop((0, 0, u.width, 880)), "usta_sakin")
    d = demirci_temel()
    # tur 2 görsel SHOULD 1: B'nin yüzü A'dan küçüktü; çene altındaki atkı kesilir (yüz büyür), height 0,55
    kaydet(demirci_sakin(d.copy()).crop((0, 0, d.width, 885)), "demirci_sakin")
    kaydet(demirci_sok(d.copy()).crop((0, 0, d.width, 885)), "demirci_sok")
