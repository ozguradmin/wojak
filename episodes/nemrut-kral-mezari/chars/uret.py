"""Nemrut Dağı (kral mezarı aranıyor, 1950-60'lar) karakterleri: hazır wojak çizimleri + ters köşe yüzü.

A  genç kazı işçisi (sol): wojakland 'farmer_wojak' (fötr şapka, sakal gölgesi, mavi ceket; 857x918).
   - Ağızdaki saman çöpü silinir. Şapkanın sağ kenarı dosyada kesik: tuval sağa açılır, kenar elle tamamlanır.
   - Dosyada yüz ve göz bebekleri sağa bakıyor (solda durur, içeri bakar).
   Ters köşe (isci_sok): kaşlar, gözler, alın kırışıkları ve ağız silinir; iç ucu kalkık kaş, iri yuvarlak göz + küçük
   göz bebeği, "O" ağız, alında 5 düzensiz mavi çizgi, yüzün önünde (konturun dışında) üç damla (el kitabı §10).
B  ustabaşı (sağ): HF clayshoaf/Wojaks '5_Oomer/14809' (kasket, bıyık, tulum; 822x839).
   - Sigara ve dumanı silinir, çene konturu yeniden çizilir; Oomer'in geniş sırıtması (kötü karakter kodu) düz ağza, çatık siyah gözleri sakin wojak gözüne çevrilir.
   - Dosyada yüz sağa bakıyor (sağda durur, motor aynalar).
Çalıştır: python episodes/nemrut-kral-mezari/chars/uret.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

D = Path(__file__).parent
K = D / "kaynak"
SIYAH = (0, 0, 0, 255)
KONTUR = (38, 40, 38, 255)
BEYAZ = (255, 255, 255, 255)
MAVI = (70, 150, 235, 255)
MAVI_KOYU = (25, 80, 170, 255)
W = 8


def isci_taban():
    a = np.array(Image.open(K / "nm_farmer.png").convert("RGBA"))
    r, g, b = (a[..., i].astype(int) for i in range(3))
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    saman = (a[..., 3] > 0) & (r - b > 25) & (r > 100) & (yy > 640) & (yy < 780) & (xx > 585)
    cx = 684 - 0.34 * (yy - 632)          # yanak konturunun yaklaşık x'i (y 632-700)
    ic = saman & (xx < cx - 6)
    a[ic] = BEYAZ
    a[saman & ~ic] = (0, 0, 0, 0)
    lum = a[..., :3].astype(int).mean(axis=2)
    sari = (a[..., 0].astype(int) - a[..., 2].astype(int)) > 8
    iz = (yy >= 632) & (yy <= 700) & (xx >= 586) & (xx < cx - 6) & (lum > 60) & (sari | (lum > 150))
    a[(yy >= 632) & (yy <= 700) & (xx > cx + 6) & (xx < 720) & (a[..., 3] > 0) & sari] = (0, 0, 0, 0)
    a[iz] = BEYAZ
    im = Image.fromarray(a, "RGBA")
    # saman çöpünün kestiği yanak konturunu kapat
    ImageDraw.Draw(im).line([(686, 628), (674, 662), (664, 690), (660, 704)], fill=KONTUR, width=W, joint="curve")
    # tuvali aç: üstte 16 px, sağda 90 px
    t = Image.new("RGBA", (im.width + 90, im.height + 16), (0, 0, 0, 0))
    t.alpha_composite(im, (0, 16))
    d = ImageDraw.Draw(t)
    # şapka kenarının devamı (dosyada x=856'da kesik: üst kontur y~208, alt kontur y~266; +16 kaydırma)
    ust, alt = 208 + 16, 266 + 16
    kenar = [(850, ust), (880, ust + 5), (908, ust + 13), (928, ust + 24), (934, ust + 33),
             (926, alt - 10), (900, alt - 4), (872, alt + 1), (850, alt)]
    d.polygon(kenar, fill=(104, 97, 71, 255))
    d.line(kenar[:6], fill=KONTUR, width=W, joint="curve")
    d.line(kenar[5:], fill=KONTUR, width=W, joint="curve")
    return t


def isci():
    base = isci_taban()
    base.save(D / "isci_sakin.png")
    v = base.copy()
    d = ImageDraw.Draw(v)
    o = 16  # üst dolgu
    # sil: alın kırışıkları, kaşlar, gözler; ağız çizgisi
    d.rectangle((325, 256 + o, 678, 468 + o), fill=BEYAZ)
    d.rectangle((325, 468 + o, 560, 488 + o), fill=BEYAZ)
    d.rectangle((462, 646 + o, 606, 684 + o), fill=BEYAZ)
    # iç ucu kalkık kaşlar (iç uçlar burna doğru, x ~505-590)
    d.line([(372, 372 + o), (440, 352 + o), (505, 322 + o)], fill=SIYAH, width=W + 1, joint="curve")
    d.line([(588, 322 + o), (640, 340 + o), (684, 356 + o)], fill=SIYAH, width=W + 1, joint="curve")
    # iri yuvarlak gözler, küçük göz bebekleri öne (dosyada sağa)
    d.ellipse((378, 380 + o, 498, 482 + o), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((602, 380 + o, 684, 470 + o), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((462, 420 + o, 486, 444 + o), fill=SIYAH)
    d.ellipse((650, 414 + o, 672, 436 + o), fill=SIYAH)
    # açık "O" ağız
    d.ellipse((510, 640 + o, 572, 722 + o), fill=(60, 25, 25, 255), outline=SIYAH, width=W)
    d.ellipse((522, 688 + o, 560, 716 + o), fill=(200, 90, 100, 255))
    # alında mavi soğuk ter çizgileri (şapka kenarının altında), düzensiz
    for x0, y0, ln in [(392, 266, 38), (446, 260, 46), (500, 258, 40), (554, 256, 46), (604, 260, 36)]:
        pts = [(x0 + 3.0 * np.sin(t / 4.0), y0 + o + t) for t in np.arange(0, ln, 1.0)]
        d.line(pts, fill=MAVI, width=8, joint="curve")
    # yüzün önünde (dosyada sağda, konturun ~40 px dışında) üç ter damlası
    for cx, cy, s in [(800, 360, 15), (818, 424, 13), (804, 486, 12)]:
        cy += o
        d.polygon([(cx, cy - 2.2 * s), (cx - s, cy), (cx + s, cy)], fill=MAVI)
        d.ellipse((cx - s, cy - s, cx + s, cy + s), fill=MAVI, outline=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx - s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx + s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.ellipse((cx - s * 0.45, cy - s * 0.5, cx - s * 0.05, cy - s * 0.1), fill=(220, 240, 255, 255))
    v.save(D / "isci_sok.png")


def usta():
    a = np.array(Image.open(K / "nm_oomer.png").convert("RGBA"))
    rgb = a[..., :3].astype(int)
    lum = rgb.mean(axis=2)
    ptp = np.ptp(rgb, axis=2)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    # yeni sağ yanak/çene konturu (sigara ve dumanın kapattığı yer; üstte özgün kontura bağlanır)
    kontur = [(651, 318), (648, 356), (639, 392), (625, 428), (604, 462), (578, 488), (552, 504), (534, 510)]
    sag = Image.new("L", (a.shape[1], a.shape[0]), 0)
    ImageDraw.Draw(sag).polygon(kontur + [(534, 530), (740, 530), (740, 318)], fill=255)
    sag = np.array(sag) > 0
    # duman: gri, yarı saydam. Kontur içinde beyaz, dışında saydam
    sig = Image.new("L", (a.shape[1], a.shape[0]), 0)
    ImageDraw.Draw(sig).polygon([(500, 438), (520, 432), (612, 466), (610, 506), (556, 512), (500, 470)], fill=255)
    a[np.array(sig) > 0] = BEYAZ
    gri = (a[..., 3] > 0) & (ptp < 32) & (lum > 45) & (lum < 253)
    ust = (yy >= 222) & (yy < 318) & (xx >= 600) & (xx <= 740)
    a[ust & gri & (xx < 646)] = BEYAZ
    a[ust & gri & (xx >= 646)] = (0, 0, 0, 0)
    alt = (yy >= 318) & (yy <= 530) & (xx >= 520)
    a[alt & sag & ~((yy > 512) & (xx < 600))] = (0, 0, 0, 0)
    a[alt & ~sag & gri & (xx >= 585)] = BEYAZ
    im = Image.fromarray(a, "RGBA")
    d = ImageDraw.Draw(im)
    # sırıtma çizgisini sil (bıyığa dokunmadan)
    d.rectangle((398, 392, 446, 456), fill=BEYAZ)
    d.rectangle((440, 424, 552, 460), fill=BEYAZ)
    d.rectangle((548, 440, 586, 460), fill=BEYAZ)
    d.rectangle((552, 429, 578, 440), fill=BEYAZ)
    d.rectangle((576, 398, 610, 460), fill=BEYAZ)
    # Oomer'in kalın, çatık siyah gözleri sert/kötü okunuyor: sakin klasik wojak gözü (badem + göz bebeği öne)
    d.rectangle((384, 244, 482, 306), fill=BEYAZ)
    d.rectangle((550, 254, 624, 309), fill=BEYAZ)
    d.ellipse((398, 260, 472, 298), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((562, 265, 618, 301), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((440, 264, 466, 294), fill=SIYAH)
    d.ellipse((592, 268, 614, 298), fill=SIYAH)
    d.ellipse((446, 268, 454, 276), fill=BEYAZ)
    d.ellipse((597, 272, 604, 279), fill=BEYAZ)
    # düz, sakin ağız (bıyığın altında)
    d.line([(474, 452), (515, 455), (554, 451)], fill=SIYAH, width=W, joint="curve")
    # kontur
    d.line(kontur, fill=SIYAH, width=W + 3, joint="curve")
    t = Image.new("RGBA", (im.width, im.height + 16), (0, 0, 0, 0))
    t.alpha_composite(im, (0, 16))
    # görsel hakem SHOULD (tur 1): göğüsten 70 px kırp, yüz büyüsün
    t = t.crop((0, 0, t.width, t.height - 70))
    t.save(D / "usta_sakin.png")


if __name__ == "__main__":
    isci()
    usta()
    print("tamam")
