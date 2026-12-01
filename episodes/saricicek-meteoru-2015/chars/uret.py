"""Sarıçiçek göktaşı (2015) karakterleri: hazır wojak çizimleri + ters köşe yüzü.

A  taşları bulan köylü : wojakland 'worker_wojak' (kasket, kahverengi ceket, sakal gölgesi; 464x463).
                         Kasket ve ceketteki gölge bantları tek tona indirilir, 2,5x LANCZOS + UnsharpMask.
                         Dosyada yüz ve göz bebekleri sağa bakıyor.
   Ters köşe (koylu_sok): gözler, alın kırışıkları ve ağız silinir; iç ucu kalkık kaş, iri yuvarlak göz + küçük göz
                         bebeği, "O" ağız, alında mavi soğuk ter çizgileri, yüzün önünde (konturun dışında) üç damla
                         (el kitabı §10 tarifi).
B  köyün yaşlısı       : HF clayshoaf/Wojaks '5_Doomer/13794' (Eldery Wojak: kırışık yüz, kır saç, gri tişört;
                         542x569). 2x LANCZOS + UnsharpMask. Dosyada yüz ve göz bebekleri sağa.
   (Tur 1 SHOULD: önceki ekose gömlekli '1970s_dad_wojak_1' köye uymuyordu, değiştirildi.)
Çalıştır: python episodes/saricicek-meteoru-2015/chars/uret.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

D = Path(__file__).parent
K = D / "kaynak"
SIYAH = (0, 0, 0, 255)
BEYAZ = (255, 255, 255, 255)
MAVI = (70, 150, 235, 255)
MAVI_KOYU = (25, 80, 170, 255)
W = 9


def koylu_taban():
    a = np.array(Image.open(K / "kaynak_isci.png").convert("RGBA"))
    rgb = a[..., :3].astype(int)
    lum = rgb.mean(axis=2)
    ptp = np.ptp(rgb, axis=2)
    yy, _ = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    gor = a[..., 3] > 0
    # kasket: gölgeli kahverengi bantlar tek tona (saç ve kontur daha koyu, dokunulmaz)
    a[gor & (yy < 112) & (lum > 55) & (lum < 125) & (ptp < 45), :3] = (88, 74, 64)
    # ceket: bej/gri gölge bantları tek tona (askılar ve atlet hariç)
    a[gor & (yy > 270) & (lum > 100) & (lum < 175) & (ptp < 45), :3] = (156, 144, 126)
    im = Image.fromarray(a, "RGBA")
    im = im.resize((im.width * 5 // 2, im.height * 5 // 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    return im.crop((0, 0, im.width, 1000))


def koylu():
    base = koylu_taban()
    base.save(D / "koylu_sakin.png")

    v = base.copy()
    d = ImageDraw.Draw(v)
    # sil: alın kırışıkları, gözler, ağız
    d.rectangle((540, 292, 885, 356), fill=BEYAZ)
    d.rectangle((555, 356, 700, 436), fill=BEYAZ)
    d.rectangle((765, 356, 885, 446), fill=BEYAZ)
    d.rectangle((640, 588, 812, 632), fill=BEYAZ)
    # iç ucu kalkık kaşlar (iç uçlar burna doğru, x ~710-745)
    d.line([(566, 352), (640, 338), (706, 306)], fill=SIYAH, width=W, joint="curve")
    d.line([(748, 306), (810, 326), (868, 346)], fill=SIYAH, width=W, joint="curve")
    # iri yuvarlak gözler, küçük göz bebekleri öne (dosyada sağa)
    d.ellipse((568, 360, 690, 462), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((772, 366, 874, 462), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((650, 400, 674, 424), fill=SIYAH)
    d.ellipse((840, 404, 862, 426), fill=SIYAH)
    # açık "O" ağız
    d.ellipse((690, 588, 756, 672), fill=(60, 25, 25, 255), outline=SIYAH, width=W)
    d.ellipse((702, 636, 744, 666), fill=(200, 90, 100, 255))
    # alında mavi soğuk ter çizgileri (kasketin altında)
    for x0, y0, ln in [(592, 272, 26), (642, 268, 30), (694, 266, 30), (746, 268, 30), (798, 272, 26)]:
        pts = [(x0 + 3.0 * np.sin(t / 4.0), y0 + t) for t in np.arange(0, ln, 1.0)]
        d.line(pts, fill=MAVI, width=8, joint="curve")
    # yüzün önünde (dosyada sağda, konturun ~35 px dışında) üç ter damlası
    for cx, cy, s in [(962, 330, 15), (980, 394, 13), (966, 456, 12)]:
        d.polygon([(cx, cy - 2.2 * s), (cx - s, cy), (cx + s, cy)], fill=MAVI)
        d.ellipse((cx - s, cy - s, cx + s, cy + s), fill=MAVI, outline=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx - s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx + s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.ellipse((cx - s * 0.45, cy - s * 0.5, cx - s * 0.05, cy - s * 0.1), fill=(220, 240, 255, 255))
    v.save(D / "koylu_sok.png")


def yasli():
    im = Image.open(K / "kaynak_yasli.png").convert("RGBA")
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    im.save(D / "yasli_sakin.png")


if __name__ == "__main__":
    koylu()
    yasli()
    print("tamam")
