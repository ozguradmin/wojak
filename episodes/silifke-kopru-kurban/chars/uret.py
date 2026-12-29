"""silifke-kopru-kurban: üç hazır karakterin yüz varyantları (kaynak/ altındaki tabanlardan).

    python episodes/silifke-kopru-kurban/chars/uret.py

kalfa (A, sol): herostratos-artemis-356 (wojakland "Ancient Roman Male Wojak"); telaşlı, sakin, memnun ağız.
isci  (B, sağ): sardes-migfer askeri (wojakland); saç bantlı, mavi giysili, kaygılı yüz; değişmeden.
usta  (karttan sonra gelen, sağ): oludeniz-kaptan-efsanesi (wojakland "Medieval Peasant 2 Wojak"); ceket hardal rengi.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

H = Path(__file__).resolve().parent
K = H / "kaynak"
SS = 4


def ac(ad):
    return Image.open(K / ad).convert("RGBA")


def agiz(im, cx, cy, rx, ry, cevre=None, gulen=False):
    kat = Image.new("RGBA", (im.width * SS, im.height * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(kat)

    def e(x, y, a, b, **k):
        d.ellipse([(x - a) * SS, (y - b) * SS, (x + a) * SS, (y + b) * SS], **k)

    if gulen:
        k = [(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS]
        if cevre:
            d.chord([k[0] - 9 * SS, k[1] - 9 * SS, k[2] + 9 * SS, k[3] + 9 * SS], -8, 188, fill=cevre)
        d.chord(k, 0, 180, fill=(70, 20, 22, 255), outline=(0, 0, 0, 255), width=7 * SS)
        d.rectangle([(cx - rx * .8) * SS, (cy + 4) * SS, (cx + rx * .8) * SS, (cy + ry * .32) * SS], fill=(255, 255, 255, 255))
    else:
        if cevre:
            e(cx, cy, rx + 9, ry + 9, fill=cevre)
        e(cx, cy, rx, ry, fill=(70, 20, 22, 255), outline=(0, 0, 0, 255), width=7 * SS)
        e(cx, cy + ry * .5, rx * .6, ry * .32, fill=(196, 84, 92, 255))
    im.alpha_composite(kat.resize(im.size, Image.LANCZOS))
    return im


def saskin(im):
    """Sakin yüzden şok yüzü: kaş ve göz ten rengiyle (yumuşak kenarlı) silinir, iri göz ve iç ucu kalkık kaş çizilir."""
    m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(m)
    for b in [(436, 274, 545, 320), (628, 268, 776, 318), (506, 304, 548, 360), (606, 292, 646, 358), (436, 342, 536, 420), (622, 332, 750, 406)]:
        d.rectangle(b, fill=255)
    im.paste(Image.new("RGB", im.size, (229, 203, 182)), (0, 0), m.filter(ImageFilter.GaussianBlur(3)))
    kat = Image.new("RGBA", (im.width * SS, im.height * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(kat)
    for cx, cy, r, px in [(492, 376, 44, 480), (694, 372, 41, 682)]:
        d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], fill="white", outline="black", width=9 * SS)
        d.ellipse([(px - 9) * SS, (cy - 6) * SS, (px + 9) * SS, (cy + 12) * SS], fill="black")
    for p in ([(446, 318), (500, 304), (562, 280)], [(630, 280), (690, 300), (752, 312)]):
        d.line([(x * SS, y * SS) for x, y in p], fill="black", width=10 * SS, joint="curve")
        for x, y in (p[0], p[-1]):
            d.ellipse([(x - 5) * SS, (y - 5) * SS, (x + 5) * SS, (y + 5) * SS], fill="black")
    for x, y, b in [(338, 360, 15), (326, 420, 13), (338, 478, 12)]:
        d.polygon([(x * SS, (y - 2 * b) * SS), ((x + b * .95) * SS, y * SS), ((x - b * .95) * SS, y * SS)], fill=(150, 205, 245, 255))
        d.ellipse([(x - b) * SS, (y - b * .7) * SS, (x + b) * SS, (y + b * 1.2) * SS], fill=(150, 205, 245, 255))
    im.alpha_composite(kat.resize(im.size, Image.LANCZOS))
    return im


def gozyasi(im):
    """Ustanın yanaklarından akan iki yaş; öteki yüzlerin şaşkınlığından ayrılsın."""
    kat = Image.new("RGBA", (im.width * SS, im.height * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(kat)
    for x, y0, y1, e in [(672, 640, 905, -10), (1092, 640, 870, 8)]:
        n = [(x + e * np.sin(t * 3.1), y0 + (y1 - y0) * t, 13 + 7 * t) for t in np.linspace(0, 1, 40)]
        for ek, renk in ((5, (52, 120, 200, 255)), (0, (166, 216, 248, 255))):
            for cx, cy, r in n:
                r += ek
                d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], fill=renk)
    im.alpha_composite(kat.resize(im.size, Image.LANCZOS))
    return im


def boya(im, secim, hedef, taban):
    """Seçili pikselleri parlaklık oranını koruyarak hedef renge çevirir."""
    a = np.array(im).astype(float)
    m = secim(a[..., 0], a[..., 1], a[..., 2]) & (a[..., 3] > 0)
    l = lambda c: 0.3 * c[..., 0] + 0.59 * c[..., 1] + 0.11 * c[..., 2]
    o = l(a) / l(np.array(taban, float))
    for i in range(3):
        a[..., i][m] = np.clip(hedef[i] * o[m], 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def yana_uzat(im, px=110):
    """Dosyanın sağ kenarında düz kesilen giysiyi, kenar sütununu yana tekrarlayarak uzatır."""
    a = np.array(im)
    kol = a[:, -1:].copy()
    ust = np.argmax(kol[:, 0, 3] > 200) + 10                    # üst kontur kalsın, altındaki kıvrım çizgileri düz renk olsun
    kol[ust:] = np.median(kol[ust:], axis=0)
    ek = np.zeros((a.shape[0], px, 4), a.dtype)
    for i in range(px):                                         # omuz düz değil, hafif aşağı insin
        n = int(i * 0.55)
        ek[n:, i] = kol[:a.shape[0] - n, 0]
    return Image.fromarray(np.concatenate([a, ek], axis=1))



def kaydet(im, ad):
    im.save(H / ad, optimize=True)
    print(ad, im.size)


if __name__ == "__main__":
    a = np.array(ac("kalfa_taban.png"))
    beyaz = (a[..., :3].min(-1) > 205)
    ic = np.zeros_like(beyaz); ic[560:660, 480:700] = True
    a[..., :3][beyaz & ic] = (229, 203, 182)                    # ağzın iki yanındaki beyaz lekeler
    Image.fromarray(a).save(K / "kalfa_temiz.png")
    kaydet(yana_uzat(agiz(saskin(ac("kalfa_temiz.png")), 596, 606, 40, 44)), "kalfa_telasli.png")
    kaydet(yana_uzat(ac("kalfa_temiz.png")), "kalfa_sakin.png")
    kaydet(yana_uzat(agiz(ac("kalfa_temiz.png"), 590, 582, 60, 50, gulen=True)), "kalfa_memnun.png")

    a = np.array(ac("isci_taban.png"))                          # eski yüz düzenlemesinden kalan soluk izler
    a[297:309, 655:717, :3] = 255
    a[299:309, 804:843, :3] = 255
    a[655:681, 824:846, :3] = 255
    soluk = a[..., :3].min(-1) > 200
    ic = np.zeros_like(soluk); ic[600:735, 690:905] = True
    a[..., :3][soluk & ic] = 255
    dis = np.zeros_like(soluk); dis[634:664, 918:945] = True
    a[..., 3][soluk & dis] = 0
    kaydet(Image.fromarray(a), "isci_kaygili.png")

    a = np.array(ac("usta_sok_taban.png"))
    a[400:705, 1254:1345] = 0                                   # ter damlaları
    a[284:406, 527:1095] = np.array(ac("usta_sakin_taban.png"))[284:406, 527:1095]    # alındaki mavi çizgiler
    im = Image.fromarray(a)
    im = boya(im, lambda r, g, b: (r > 110) & (g < 90) & (b < 100) & (np.arange(im.height)[:, None] > 960), (206, 152, 58), (237, 28, 36))
    kaydet(gozyasi(agiz(im, 921, 1000, 58, 76)), "usta_sok.png")
