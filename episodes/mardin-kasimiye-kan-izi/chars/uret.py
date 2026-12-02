"""Kasımiye kan izi karakterleri: hazır wojak çizimleri + ters köşe yüzü.

A  restorasyon işçisi : wojakland 'worker_2_wojak' (kasket, bej ceket, lacivert tulum; 1153x1177).
                        Kasket, ceket ve tulumdaki gölge bantları tek tona indirilir (düz MS-Paint ailesi); göğüsten kesilir (y 880).
                        Dosyada yüz ve göz bebekleri sağa bakıyor.
   Ters köşe (isci_sok): gözler ve alın kırışıkları silinir; iç ucu kalkık kaş, iri yuvarlak göz + küçük göz bebeği,
                        "O" ağız, alında mavi soğuk ter çizgileri, yüzün önünde (konturun dışında) üç damla
                        (el kitabı §10 tarifi).
B  medrese bekçisi    : wojakland 'grandpa_wojak' (gözlük, bıyık, süveter yelek; 1000x947). Saç ve gömlekteki gölge
                        bantları tek tona; göğüsten kesilir (y 800). Dosyada yüz ve göz bebekleri sağa.
Çalıştır: python episodes/mardin-kasimiye-kan-izi/chars/uret.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

D = Path(__file__).parent
K = D / "kaynak"
SIYAH = (0, 0, 0, 255)
BEYAZ = (255, 255, 255, 255)
MAVI = (70, 150, 235, 255)
MAVI_KOYU = (25, 80, 170, 255)
W = 9


def isci_taban():
    a = np.array(Image.open(K / "isci_kaynak.png").convert("RGBA"))
    rgb = a[..., :3].astype(int)
    lum = rgb.mean(axis=2)
    ptp = np.ptp(rgb, axis=2)
    yy, _ = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    gor = a[..., 3] > 0
    # kasket: gri bantlar tek tona (kontur dokunulmaz)
    a[gor & (yy < 275) & (lum > 90) & (lum < 225) & (ptp < 18), :3] = (168, 168, 168)
    # ceket: bej bantlar tek tona
    bej = gor & (yy > 480) & (lum > 120) & (lum < 235) & (rgb[..., 0] > rgb[..., 2] + 12)
    a[bej, :3] = (200, 188, 160)
    # tulum: lacivert doku tek tona
    lac = gor & (rgb[..., 2] > rgb[..., 0] + 25) & (lum < 120)
    a[lac, :3] = (22, 34, 92)
    # göğüsten kes (tulum tokalarının üstü): aynı boyda yüz büyür
    return Image.fromarray(a, "RGBA").crop((0, 0, a.shape[1], 880))


def isci():
    base = isci_taban()
    base.save(D / "isci_sakin.png")

    v = base.copy()
    d = ImageDraw.Draw(v)
    # sil: alın kırışıkları ve gözler
    d.rectangle((655, 262, 950, 312), fill=BEYAZ)
    d.rectangle((662, 318, 780, 390), fill=BEYAZ)
    d.rectangle((858, 330, 948, 392), fill=BEYAZ)
    # iç ucu kalkık kaşlar (iç uçlar burna doğru)
    d.line([(668, 318), (722, 306), (782, 280)], fill=SIYAH, width=W, joint="curve")
    d.line([(842, 282), (892, 300), (944, 316)], fill=SIYAH, width=W, joint="curve")
    # iri yuvarlak gözler, küçük göz bebekleri öne (dosyada sağa)
    d.ellipse((668, 318, 778, 412), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((852, 326, 944, 410), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((738, 354, 760, 376), fill=SIYAH)
    d.ellipse((910, 358, 930, 378), fill=SIYAH)
    # açık "O" ağız (bıyığın altında, keçi sakalın üstünde)
    d.ellipse((786, 536, 850, 616), fill=(60, 25, 25, 255), outline=SIYAH, width=W)
    d.ellipse((797, 582, 839, 610), fill=(200, 90, 100, 255))
    # alında mavi soğuk ter çizgileri (kasketin altında)
    for x0, y0, ln in [(690, 268, 22), (738, 266, 24), (790, 266, 24), (842, 268, 22), (890, 272, 20)]:
        pts = [(x0 + 3.0 * np.sin(t / 4.0), y0 + t) for t in np.arange(0, ln, 1.0)]
        d.line(pts, fill=MAVI, width=8, joint="curve")
    # yüzün önünde (dosyada sağda, konturun ~35 px dışında) üç ter damlası
    for cx, cy, s in [(1040, 330, 15), (1058, 394, 13), (1044, 456, 12)]:
        d.polygon([(cx, cy - 2.2 * s), (cx - s, cy), (cx + s, cy)], fill=MAVI)
        d.ellipse((cx - s, cy - s, cx + s, cy + s), fill=MAVI, outline=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx - s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx + s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.ellipse((cx - s * 0.45, cy - s * 0.5, cx - s * 0.05, cy - s * 0.1), fill=(220, 240, 255, 255))
    v.save(D / "isci_sok.png")


def bekci():
    a = np.array(Image.open(K / "bekci_kaynak.png").convert("RGBA"))
    rgb = a[..., :3].astype(int)
    lum = rgb.mean(axis=2)
    ptp = np.ptp(rgb, axis=2)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    gor = a[..., 3] > 0
    # saç: gri bantlar tek tona
    sac = gor & (yy < 380) & (lum > 70) & (lum < 200) & (ptp < 25)
    sac &= ~((yy > 250) & (xx > 440))  # gözlük çerçevesi ve camlar hariç
    a[sac, :3] = (118, 112, 106)
    # gömlek: gri bantlar tek tona
    a[gor & (yy > 520) & (lum > 90) & (lum < 215) & (ptp < 25), :3] = (150, 150, 152)
    # göğüsten kes: aynı boyda yüz büyür
    Image.fromarray(a, "RGBA").crop((0, 0, a.shape[1], 800)).save(D / "bekci_sakin.png")


if __name__ == "__main__":
    isci()
    bekci()
    print("tamam")
