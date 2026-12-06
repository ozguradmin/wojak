"""cendere-dorduncu-sutun: hazır kıyafetli iki karakter ve ters köşe yüz varyantı.

    python episodes/cendere-dorduncu-sutun/chars/uret.py

Kaynaklar (kaynak/ altında, tools/wojak_site.py get ile indirildiği gibi):
  lejyoner_kaynak.png  wojakland "Roman Soldier Wojak"
                       (https://wojakland.com/wp-content/grand-media/image/original/roman_soldier_wojak.png), 554x856;
                       yanaklıklı Roma miğferi, zincir zırh, düz klasik wojak yüzü. Videoda köprüyü yapan adsız lejyoner (A, solda).
  yardimci_kaynak.png  wojakland "Ancient Helm Wojak"
                       (https://wojakland.com/wp-content/grand-media/image/original/ancient_helm_wojak.png), 726x1011;
                       sarı miğfer, sakallı, gergin klasik wojak yüzü. Videoda adsız yardımcı asker (B, sağda).
Kıyafete dokunulmaz. Yapılanlar:
  - lejyoner: 2x büyütme (LANCZOS + UnsharpMask), göğüs hizasından (2x y 1150) kesildi: yüz büyüsün.
  - lejyoner_sok: el kitabı §10 tarifi (iri yuvarlak göz + küçük göz bebeği, iç ucu kalkık kaş, "O" ağız, başın önünde
    3 damla). Alın miğferin altında kaldığı için mavi alın çizgileri yanaklık üstüne değil, yalnız yüzün üst şeridine.
  - yardimci: değişiklik yok (kontur sabitleme).
Bakış yönü dosyanın kendisine göre kaydedilir (python -m wojak yon ...); episode.yaml'da faces: yok.
Çizim yardımcıları klaros-kehanet-suyu/chars/uret.py'den kopyalandı.
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
KAYNAK = HERE / "kaynak"
sys.path.insert(0, str(ROOT / "tools"))
import kit_varyant  # noqa: E402

SS = 4
BLACK = (0, 0, 0, 255)
WHITE = (255, 255, 255, 255)
MAVI = (60, 120, 230, 255)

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




def buyut(im, k):
    im = im.resize((im.width * k, im.height * k), Image.LANCZOS)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    out = rgb.convert("RGBA")
    out.putalpha(im.getchannel("A"))
    return out


def lejyoner():
    im = kontur_sabitle(Image.open(KAYNAK / "lejyoner_kaynak.png").convert("RGBA"))
    # göğüs hizasından kesilir (kaynak y 575): miğferli baş kadrajda büyüsün
    return buyut(im, 2).crop((0, 0, 1108, 1150))


def lejyoner_sok(im):
    """2x hatlar: yüz beyazı x ~565-970, y ~520-875; sol göz 580-697 x 540-593, sağ göz 837-923 x 553-607,
    ağız 677-850 x 823-853. Göz bebekleri dosyanın baktığı yöne (sağa)."""
    for b in [(584, 532, 704, 600), (828, 545, 934, 614)]:
        im = sil(im, kutu(*b), (255, 255, 255), tol=-1)
    # ağız çizgisi: sol kenarı çene konturunun çaprazını izleyen dörtgenle silinir (kontur ve miğfer bandı kalır)
    im = sil(im, [(688, 812), (860, 812), (860, 860), (702, 860)], (255, 255, 255), tol=-1)
    c = Cizim(im, seed=7)
    w = 8
    c.elips(642, 584, 40, 38, dolgu=WHITE, w=w)
    c.elips(880, 588, 36, 35, dolgu=WHITE, w=w)
    c.elips(654, 588, 8.0, 8.0, dolgu=BLACK)
    c.elips(891, 592, 7.5, 7.5, dolgu=BLACK)
    # iç ucu kalkık kaşlar (iç uç burna yakın, yukarıda)
    c.cizgi([(598, 542), (630, 536), (664, 530), (700, 524)], w)
    c.cizgi([(834, 526), (864, 532), (896, 538), (926, 546)], w)
    # "O" ağız
    c.elips(768, 834, 24, 29, dolgu=(70, 18, 22, 255), w=w)
    return ter(c.im, [(1040, 560, 15), (1056, 625, 13), (1044, 690, 12)])


def yardimci():
    return kontur_sabitle(Image.open(KAYNAK / "yardimci_kaynak.png").convert("RGBA"))


if __name__ == "__main__":
    a = lejyoner()
    kaydet(a, "lejyoner_sakin")
    kaydet(lejyoner_sok(a.copy()), "lejyoner_sok")
    kaydet(yardimci(), "yardimci_sakin")
