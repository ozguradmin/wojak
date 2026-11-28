"""1963 Ankara hava çarpışması karakterleri: hazır wojak çizimleri + ters köşe yüzü.

A  Ulus'ta çırak/işçi : wojakland 'worker_2_wojak' (kasket, bej gömlek, tulum; 1153x1177). Göğüsten kesilir.
                        Dosyada yüz ve göz bebekleri sağa bakıyor.
B  Ulus'ta esnaf usta : wojakland 'grandpa_wojak' (gözlük, bıyık, süveter yelek; 996x947). Dosyada göz bebekleri sağa.
   Ters köşe (b_usta_sok): göz camlarının içindeki çizimler, alın kırışıkları ve ağız silinir; iç ucu kalkık kaş,
   camların içinde iri yuvarlak göz + küçük göz bebeği, bıyığın altında "O" ağız, alında mavi soğuk ter çizgileri,
   yüzün önünde (konturun dışında) üç ter damlası (el kitabı §10 tarifi).
Çalıştır: python episodes/ankara-ulus-ucak-1963/chars/uret.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

D = Path(__file__).parent
K = D / "kaynak"
SIYAH = (0, 0, 0, 255)
BEYAZ = (255, 255, 255, 255)
MAVI = (70, 150, 235, 255)
MAVI_KOYU = (25, 80, 170, 255)
W = 9


def temizle(im):
    a = np.array(im).astype(int)
    rgb = a[..., :3]
    lum = rgb.mean(axis=2)
    duz = np.ptp(rgb, axis=2) < 25
    rgb[(lum < 60) & duz] = 0
    rgb[(lum > 230) & duz] = 255
    a[..., :3] = rgb
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def duzlestir(im, kosul, renk):
    """Gri kademeli (cel-shading) bantları tek tona indirir: koşula uyan dolgu pikselleri (kontur değil) tek renk."""
    a = np.array(im)
    rgb = a[..., :3].astype(int)
    lum = rgb.mean(axis=2)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    m = kosul(rgb, lum, yy, xx) & (a[..., 3] > 0) & (lum > 60)
    a[m, :3] = renk
    return Image.fromarray(a, "RGBA")


def isci():
    im = temizle(Image.open(K / "kaynak_isci.png").convert("RGBA"))
    # tur 1 SHOULD: kasketteki gri bantlar ve gömlekteki bej bantlar tek tona
    gri = lambda rgb, lum, yy, xx: (np.ptp(rgb, axis=2) < 20) & (lum < 235) & (yy < 300)  # noqa: E731
    im = duzlestir(im, gri, (178, 178, 178))
    bej = lambda rgb, lum, yy, xx: (rgb[..., 0] - rgb[..., 2] > 18) & (lum > 120) & (yy > 480)  # noqa: E731
    im = duzlestir(im, bej, (214, 200, 170))
    im.crop((0, 0, im.width, 1000)).save(D / "a_isci.png")


def _cam_ici_temizle(a, kutu, cam_rengi):
    """Kutudaki koyu bileşenlerden çerçeveye (kutu kenarına) değmeyenleri cam rengine boyar: göz çizimleri gider."""
    x0, y0, x1, y1 = kutu
    bolge = a[y0:y1, x0:x1]
    koyu = (np.abs(bolge[..., :3].astype(int) - np.array(cam_rengi)).max(axis=2) > 14) & (bolge[..., 3] > 0)
    lab, n = ndimage.label(koyu)
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if ys.min() == 0 or xs.min() == 0 or ys.max() == lab.shape[0] - 1 or xs.max() == lab.shape[1] - 1:
            continue
        bolge[lab == i, :3] = cam_rengi
    a[y0:y1, x0:x1] = bolge


def usta():
    base = temizle(Image.open(K / "kaynak_dede.png").convert("RGBA"))
    # tur 1 SHOULD: saç ve gömlekteki gri bantlar tek tona (gözlük çerçevesi ve bıyık hariç)
    sac = lambda rgb, lum, yy, xx: ((np.ptp(rgb, axis=2) < 25) & (lum < 235) & (yy < 420)  # noqa: E731
                                    & ((yy < 255) | (xx < 445) | (xx > 845)))
    base = duzlestir(base, sac, (128, 124, 120))
    gom = lambda rgb, lum, yy, xx: (np.ptp(rgb, axis=2) < 25) & (lum < 235) & (yy > 600)  # noqa: E731
    base = duzlestir(base, gom, (168, 168, 168))
    base.save(D / "b_usta.png")

    a = np.array(base)
    cam = tuple(int(c) for c in a[400, 520, :3])
    _cam_ici_temizle(a, (478, 288, 632, 412), cam)
    _cam_ici_temizle(a, (688, 290, 808, 410), cam)
    v = Image.fromarray(a, "RGBA")
    d = ImageDraw.Draw(v)
    # sil: alın kırışıkları, kaş işaretleri, bıyık altındaki somurtkan ağız
    d.rectangle((450, 150, 770, 222), fill=BEYAZ)
    d.rectangle((520, 222, 612, 252), fill=BEYAZ)
    d.rectangle((676, 222, 760, 252), fill=BEYAZ)
    d.rectangle((480, 236, 540, 262), fill=BEYAZ)
    d.rectangle((680, 236, 740, 262), fill=BEYAZ)
    d.rectangle((616, 556, 700, 600), fill=BEYAZ)
    # iç ucu kalkık kaşlar (iç uçlar burna doğru, x ~600 ve ~690)
    d.line([(478, 262), (540, 250), (604, 224)], fill=SIYAH, width=W, joint="curve")
    d.line([(686, 224), (744, 242), (800, 260)], fill=SIYAH, width=W, joint="curve")
    # camların içinde iri yuvarlak gözler, küçük göz bebekleri öne (dosyada sağa)
    d.ellipse((505, 300, 605, 396), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((704, 304, 794, 392), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((568, 338, 588, 358), fill=SIYAH)
    d.ellipse((758, 340, 777, 359), fill=SIYAH)
    # bıyığın altında açık "O" ağız
    d.ellipse((632, 552, 684, 622), fill=(60, 25, 25, 255), outline=SIYAH, width=W)
    d.ellipse((642, 594, 674, 618), fill=(200, 90, 100, 255))
    # alında mavi soğuk ter çizgileri
    for x0, y0, ln in [(500, 160, 40), (552, 152, 48), (606, 150, 50), (660, 152, 48), (712, 160, 40)]:
        pts = [(x0 + 3.0 * np.sin(t / 5.0), y0 + t) for t in np.arange(0, ln, 1.0)]
        d.line(pts, fill=MAVI, width=8, joint="curve")
    # yüzün önünde (dosyada sağda, konturun ~35 px dışında) üç ter damlası
    for cx, cy, s in [(872, 300, 15), (888, 362, 13), (874, 422, 12)]:
        d.polygon([(cx, cy - 2.2 * s), (cx - s, cy), (cx + s, cy)], fill=MAVI)
        d.ellipse((cx - s, cy - s, cx + s, cy + s), fill=MAVI, outline=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx - s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx + s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.ellipse((cx - s * 0.45, cy - s * 0.5, cx - s * 0.05, cy - s * 0.1), fill=(220, 240, 255, 255))
    v.save(D / "b_usta_sok.png")


if __name__ == "__main__":
    isci()
    usta()
    print("tamam")
