"""herostratos-artemis-356: hazır kıyafetli iki karakter ve ters köşe yüz varyantı.

    python episodes/herostratos-artemis-356/chars/uret.py

Kaynaklar (kaynak/ altında, tools/wojak_site.py get ile indirildiği gibi; klaros-kehanet-suyu'dan kopyalandı):
  kahin_kaynak.png      wojakland "Ancient Greece Chad" (https://wojakland.com/gmedia/ancient_greece_chad-png/), 439x463;
                        ak sakallı yaşlı Yunan. Videoda Artemis Tapınağı'nın adsız yaşlı bekçisi (B, sağda).
  germanicus_kaynak.png wojakland "Ancient Roman Male Wojak"
                        (https://wojakland.com/wp-content/grand-media/image/original/ancient_roman_male_wojak.png), 370x374;
                        kıvırcık saç, sakal, düz klasik wojak yüzü. Videoda Herostratos (A, solda).
Yapılanlar:
  - kahin: 3x büyütme, başka değişiklik yok.
  - herostratos: 3x büyütme; mor (soylu boyası) üst giysi sıradan bir Efeslinin boyasız yün himationu gibi
    gri-kahverengiye çevrildi (yalnız mor tonlu pikseller, gölgelendirme korunarak); kıyafetin biçimine dokunulmadı.
  - herostratos_sok: el kitabı §10 tarifi (iri yuvarlak göz + küçük göz bebeği, iç ucu kalkık kaş, "O" ağız, alında mavi
    çizgi, başın önünde 3 damla); klaros-kehanet-suyu/germanicus_sok ile aynı koordinatlar.
Bakış yönü dosyanın kendisine göre kaydedilir (python -m wojak yon ...); episode.yaml'da faces: yok.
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




TEN = (255, 255, 255)
MAVI = (60, 120, 230, 255)


def kahin():
    im = kontur_sabitle(Image.open(KAYNAK / "kahin_kaynak.png").convert("RGBA"))
    return buyut(im, 3)


def boyasiz(im):
    """Mor tonlu pikselleri (kenar yumuşatması dahil) boyasız yün rengine çevirir; parlaklık oranı korunur."""
    a = np.array(im).astype(np.float64)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (a[..., 3] > 0) & (b > g + 25) & (r > g + 12)
    taban = np.array([105.0, 49.0, 116.0])
    hedef = np.array([128.0, 112.0, 92.0])
    lum = (0.3 * r + 0.59 * g + 0.11 * b) / (0.3 * taban[0] + 0.59 * taban[1] + 0.11 * taban[2])
    for k in range(3):
        a[..., k][m] = np.clip(hedef[k] * lum[m], 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def germanicus():
    """wl 'Ancient Roman Male Wojak' (370x374): 3x büyütme, mor giysi boyasız yüne. Bakış: göz bebekleri sola."""
    im = kontur_sabitle(Image.open(KAYNAK / "germanicus_kaynak.png").convert("RGBA"))
    return buyut(boyasiz(im), 3)


TEN_G = (229, 203, 182)


def germanicus_sok(im):
    """3x hatlar: sol göz 445-540 x 350-410, sağ göz 630-745 x 350-400, kaşlar y 275-310, alın y 235-265,
    ağız sakal içinde ~ (520-690, 590-610). Göz bebekleri dosyanın baktığı yöne (sola)."""
    for b in [(436, 336, 548, 414), (622, 336, 760, 408), (440, 268, 790, 322), (612, 296, 650, 352)]:
        im = sil(im, kutu(*b), TEN_G, tol=-1)
    c = Cizim(im, seed=5)
    w = 9
    # iri yuvarlak gözler + küçük göz bebeği (sola)
    c.elips(492, 376, 44, 40, dolgu=WHITE, w=w)
    c.elips(694, 376, 41, 38, dolgu=WHITE, w=w)
    c.elips(480, 379, 8.5, 8.5, dolgu=BLACK)
    c.elips(682, 379, 8.0, 8.0, dolgu=BLACK)
    # iç ucu kalkık kaşlar
    c.cizgi([(448, 316), (480, 308), (520, 296), (566, 280)], w)
    c.cizgi([(628, 280), (668, 292), (708, 302), (748, 310)], w)
    # alında mavi çizgiler
    for x0, y0, x1 in [(520, 254, 580), (596, 250, 652), (548, 266, 612), (470, 270, 506), (660, 268, 700)]:
        c.cizgi([(x0, y0), ((x0 + x1) / 2, y0 - 3), (x1, y0 + 1)], 4.5, renk=MAVI)
    # "O" ağız: sakalın içinde ten halkası + koyu iç
    c.elips(600, 604, 30, 34, dolgu=(229, 203, 182, 255))
    c.elips(600, 604, 21, 26, dolgu=(70, 18, 22, 255), w=w)
    return ter(c.im, [(338, 360, 15), (326, 420, 13), (338, 478, 12)])


if __name__ == "__main__":
    kaydet(kahin(), "bekci_sakin")
    g = germanicus()
    kaydet(g, "herostratos_sakin")
    kaydet(germanicus_sok(g.copy()), "herostratos_sok")
