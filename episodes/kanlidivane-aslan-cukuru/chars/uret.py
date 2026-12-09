"""Kanlıdivane karakterleri (episodes/kanlidivane-aslan-cukuru/chars/uret.py).

Kaynaklar (kaynak/ altında, wojakland, kanal standardı; filigran yok, tam boyda bakıldı):
  kd_roman_crying_wojak.png     wojakland "Roman Crying Wojak" (roman_crying_wojak.png, 1407x1425 → kesik 1313x1212):
                                kırmızı tunik, saç bandı, ağlayan yüz → mahkûm (sağda, B)
  kd_roman_soldier_5_wojak_1.png wojakland "Roman Soldier 5 Wojak" (roman_soldier_5_wojak_1.png, 677x782): mavi
                                sorguçlu miğfer, kırmızı pelerin → muhafız (solda, A)
Çıktılar: muhafiz_sakin.png, mahkum_sakin.png, mahkum_sok.png (ters köşe: aynı kutu, yüz varyantı; el kitabı §10 tarifi).
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent
K = HERE / "kaynak"


def buyut(im, k):
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(2, 60, 2))


def mahkum():
    im = Image.open(K / "kd_roman_crying_wojak.png").convert("RGBA")
    # alt kenar düz kesik değil; tunik yüzün altında geniş: göğüs hizasından kes (yüz büyük kalsın)
    im = im.crop((300, 0, im.width, 1060))
    return im


def sok(im):
    """Ağlayan yüz → şok: yaş izleri silinir, iri yuvarlak göz + küçük bebek, kalkık kalın kaş, 'O' ağız, ter damlaları."""
    ox = 300  # mahkum() kırpımının x kayması
    a = np.array(im).astype(np.int16)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    H, W = r.shape
    yy, xx = np.mgrid[0:H, 0:W]
    yuz = (xx > 610 - ox) & (xx < 1000 - ox) & (yy > 290) & (yy < 690)
    # yaş izleri ve kenarlarındaki açık mavi/gri kenar yumuşatması: siyah çizgiler (< 150) kalır
    mavi = ((np.minimum(np.minimum(r, g), b) >= 150) | (b > r + 15)) & yuz & (al > 200)
    a[..., 0][mavi] = 255
    a[..., 1][mavi] = 255
    a[..., 2][mavi] = 255
    # çene dışına taşmış eski gözyaşı damlası (beyaz leke olarak kalıyordu): şeffaf yap
    from scipy import ndimage
    kutu = (xx > 900 - ox) & (xx < 950 - ox) & (yy > 620) & (yy < 675)
    etiket, _ = ndimage.label(mavi & kutu)
    ys, xs = np.nonzero(mavi & kutu)
    if len(xs):
        en_sag = np.argmax(xs)                       # konturun sağındaki (dışarıdaki) bileşen
        a[..., 3][etiket == etiket[ys[en_sag], xs[en_sag]]] = 0
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    B = (255, 255, 255, 255)
    S = (0, 0, 0, 255)
    X = lambda x: x - ox
    # göz + kaş + kırışık bandı ve ağız: beyazla
    for kutu in [(652, 292, 800, 418), (878, 318, 990, 425), (790, 300, 850, 352), (716, 543, 928, 632), (622, 350, 648, 372)]:
        d.rectangle((X(kutu[0]), kutu[1], X(kutu[2]), kutu[3]), fill=B)
    # iri yuvarlak gözler, küçük bebek (dosya sağa bakar: bebek hafif sağda)
    for cx, cy, rr in [(722, 362, 40), (930, 368, 36)]:
        d.ellipse((X(cx - rr), cy - rr, X(cx + rr), cy + rr), fill=B, outline=S, width=7)
        d.ellipse((X(cx + 4 - 8), cy - 8, X(cx + 4 + 8), cy + 8), fill=S)
    # iç ucu kalkık kalın kaşlar
    d.line([(X(652), 312), (X(700), 302), (X(786), 286)], fill=S, width=12, joint="curve")
    d.line([(X(890), 290), (X(940), 302), (X(980), 316)], fill=S, width=12, joint="curve")
    # 'O' ağız
    d.ellipse((X(790), 550, X(860), 628), fill=(70, 30, 30, 255), outline=S, width=8)
    # ter damlaları: yüzün önünde (sağ), konturun ~20 px dışında
    for cx, cy in [(1030, 300), (1048, 352), (1030, 404)]:
        d.ellipse((X(cx - 9), cy - 4, X(cx + 9), cy + 18), fill=(120, 180, 235, 255), outline=S, width=3)
        d.polygon([(X(cx - 8), cy + 4), (X(cx), cy - 14), (X(cx + 8), cy + 4)], fill=(120, 180, 235, 255))
    return im


def muhafiz():
    im = Image.open(K / "kd_roman_soldier_5_wojak_1.png").convert("RGBA")
    # miğfer altındaki yüz telefonda küçük kalıyordu (görsel hakem tur 1): göğüsten kes, yüz ~1,2x büyür
    im = im.crop((0, 0, im.width, int(im.height * 0.82)))
    return buyut(im, 1.6)


if __name__ == "__main__":
    m = mahkum()
    m.save(HERE / "mahkum_sakin.png")
    sok(m).save(HERE / "mahkum_sok.png")
    muhafiz().save(HERE / "muhafiz_sakin.png")
    print("tamam")
