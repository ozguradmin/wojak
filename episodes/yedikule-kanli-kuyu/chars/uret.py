"""Yedikule Kanlı Kuyu karakterleri: hazır wojak çizimleri + ters köşe yüzü.

A  kıdemli ağa (solda) : topkapi-kafes-1640/chars/aga_sakin.png (beyaz sarık, kır sakal) olduğu gibi kopyalanır.
B  yeni nöbetçi (sağda): wojakland 'ottoman_knight_wojak' (miğferli, zırhlı; 788x993). Göğüsten kesilir (y 730; miğfer yüzü küçültüyor, DERS 09.12).
                         Dosyada yüz ve göz bebekleri sağa bakıyor.
   Ters köşe (nobetci_sok): gözler ve kaş çizgileri silinir; iç ucu kalkık kaş, iri yuvarlak göz + küçük göz bebeği,
                         büyük "O" ağız, burun siperinin iki yanında alında kısa mavi soğuk ter çizgileri,
                         yüzün önünde (konturun dışında) üç damla (el kitabı §10 tarifi).
Çalıştır: python episodes/yedikule-kanli-kuyu/chars/uret.py
"""
import shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

D = Path(__file__).parent
K = D / "kaynak"
SIYAH = (0, 0, 0, 255)
MAVI = (70, 150, 235, 255)
MAVI_KOYU = (25, 80, 170, 255)
W = 7
KESIM = 730


def ten(a):
    # yanaktan ten rengi
    return tuple(int(v) for v in a[470, 560, :3]) + (255,)


def nobetci():
    src = Image.open(K / "nobetci_kaynak.png").convert("RGBA")
    base = src.crop((0, 0, src.width, KESIM))
    base.save(D / "nobetci_sakin.png")
    a = np.array(base)
    TEN = ten(a)
    v = base.copy()
    d = ImageDraw.Draw(v)
    # sil: gözler ve kaş/çatık çizgileri (burun siperi x 476-512 korunur)
    d.rectangle((382, 384, 474, 452), fill=TEN)
    d.rectangle((514, 384, 570, 454), fill=TEN)
    # iç ucu kalkık kaşlar (iç uç burun siperine yakın ve yukarıda)
    d.line([(384, 404), (420, 396), (466, 384)], fill=SIYAH, width=W, joint="curve")
    d.line([(520, 384), (546, 392), (570, 402)], fill=SIYAH, width=W, joint="curve")
    # iri yuvarlak gözler, küçük göz bebekleri dosyada sağa
    d.ellipse((392, 408, 462, 468), fill=(255, 255, 255, 255), outline=SIYAH, width=W)
    d.ellipse((516, 410, 570, 466), fill=(255, 255, 255, 255), outline=SIYAH, width=W)
    d.ellipse((438, 430, 454, 446), fill=SIYAH)
    d.ellipse((548, 431, 562, 445), fill=SIYAH)
    # büyük "O" ağız (bıyığın altında; eski küçük ağzın yerine)
    d.ellipse((466, 566, 504, 616), fill=(60, 25, 25, 255), outline=SIYAH, width=W)
    d.ellipse((474, 594, 496, 612), fill=(200, 90, 100, 255))
    # alında, kaşların üstünde kısa mavi soğuk ter çizgileri
    for x0, y0, ln in [(398, 380, 12), (426, 378, 12), (528, 378, 12), (556, 382, 12)]:
        pts = [(x0 + 2.0 * np.sin(t / 3.0), y0 + t) for t in np.arange(0, ln, 1.0)]
        d.line(pts, fill=MAVI, width=6, joint="curve")
    # yüzün önünde (dosyada sağda, konturun ~40 px dışında) üç ter damlası
    for cx, cy, s in [(652, 440, 15), (672, 500, 13), (656, 556, 12)]:
        d.polygon([(cx, cy - 2.2 * s), (cx - s, cy), (cx + s, cy)], fill=MAVI)
        d.ellipse((cx - s, cy - s, cx + s, cy + s), fill=MAVI, outline=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx - s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx + s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.ellipse((cx - s * 0.45, cy - s * 0.5, cx - s * 0.05, cy - s * 0.1), fill=(220, 240, 255, 255))
    v.save(D / "nobetci_sok.png")


def aga():
    shutil.copyfile(D.parent.parent / "topkapi-kafes-1640" / "chars" / "aga_sakin.png", D / "aga_sakin.png")


if __name__ == "__main__":
    nobetci()
    aga()
    print("tamam")
