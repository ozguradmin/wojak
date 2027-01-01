"""bergama-asklepion-kapi: oğul ve sırtındaki hasta babası (A, sol), kapıdaki görevli (B, sağ); hepsi kurgu.

    python episodes/bergama-asklepion-kapi/chars/uret.py

Kaynaklar (wojakland, hazır çizim): kaynak/ogul_taban.png "Ancient Roman" ailesi (silifke-kopru-kurban'daki temiz hâli),
kaynak/gorevli_taban.png "Crying Roman Wojak", kaynak/baba_taban.png "Monk Praying Wojak".
Yapılanlar: giysi renkleri, yüz varyantları, babanın kır saçı ve sakalı, görevlinin yılanlı asası (düz çizim).
"""
import importlib.util
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

D = Path(__file__).resolve().parent
K = D / "kaynak"
_s = importlib.util.spec_from_file_location("fener_uret", D.parents[1] / "van-akdamar-feneri/chars/uret.py")
c = importlib.util.module_from_spec(_s)
_s.loader.exec_module(c)                        # ortak çizim yardımcıları: ciz, cizgi, alan, elips, egri, goz, agiz, damla
S, SIYAH, BEYAZ, SU = c.S, c.SIYAH, c.BEYAZ, c.SU
TEN = (253, 232, 218, 255)
SOLUK = (240, 231, 215, 255)


def boya(a, maske, hedef, taban):
    oran = (a[..., :3].astype(float) @ [.3, .59, .11]) / np.dot(taban, [.3, .59, .11])
    for i in range(3):
        a[..., i][maske] = np.clip(hedef[i] * oran, 0, 255)[maske]


def yas(d, x, y, boy, r):
    """Gözden yanağa inen yaş."""
    for ek, renk in ((4, (52, 120, 200, 255)), (0, (166, 216, 248, 255))):
        for t in np.linspace(0, 1, 40):
            c.elips(d, x + 7 * np.sin(3 * t), y + boy * t, r * (.75 + .5 * t) + ek, r * (.75 + .5 * t) + ek, renk)


# ------------------------------------------------------------- baba: yalnız baş, gözleri kapalı
def baba(aralik=False):
    t = Image.open(K / "baba_taban.png").convert("RGBA")
    t = t.resize((t.width * 2, t.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    a = np.array(t)
    rgb = a[..., :3].astype(int)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    koyu = (rgb.max(2) > 26) & (rgb.max(2) < 95) & (yy < 480) & (a[..., 3] > 0)
    a[ndimage.binary_dilation(ndimage.binary_opening(koyu, iterations=2), iterations=2) & (yy < 480), :3] = (186, 186, 190)
    ten = (rgb.min(2) > 225) & (a[..., 3] > 0)
    a[ten, :3] = SOLUK[:3]
    tepe = (yy < 190) & (xx > 480) & (rgb.min(2) > 120) & (a[..., 3] > 0)      # tepedeki açık yer de kır saç
    a[tepe, :3] = (186, 186, 190)
    cuppe = (rgb[..., 0] > rgb[..., 2] + 40) & (rgb[..., 0] > 110)
    a[ndimage.binary_dilation(cuppe, iterations=6), 3] = 0
    m = Image.new("L", t.size, 0)               # boyunla birlikte baş
    ImageDraw.Draw(m).polygon([(300, -5), (960, -5), (960, 420), (850, 640), (800, 690), (610, 752), (560, 720), (500, 670), (330, 520)], fill=255)
    a[..., 3] = np.minimum(a[..., 3], np.array(m))
    ic = ndimage.distance_transform_edt(a[..., 3] > 128)                        # saçın içindeki ikinci kenar çizgisi
    cift = (ic > 15) & (a[..., :3].max(2) < 150) & (yy < 215) & (xx > 420)
    a[ndimage.binary_dilation(cift, iterations=3) & (ic > 11), :3] = (186, 186, 190)
    im = Image.fromarray(a, "RGBA")
    d = ImageDraw.Draw(im)
    for k in ((390, 352, 500, 388), (575, 348, 715, 388), (462, 552, 618, 588)):
        d.rectangle(k, fill=SOLUK)
    def yuz(d):
        for x, rx in ((446, 54), (642, 60)):    # kapalı göz kapakları
            if aralik:                          # yarı açık: yorgun ama yaşıyor
                dis_ = -1 if x < 540 else 1     # dış köşe düşük, göz bebeği aşağıda
                d.chord([(x - rx + 6) * S, 356 * S, (x + rx - 6) * S, 416 * S], 0, 180, fill=BEYAZ, outline=SIYAH, width=7 * S)
                c.elips(d, x - 6, 401, 12, 11, SIYAH)
                c.alan(d, 10, *c.egri((x - dis_ * rx, 372), (x, 376), (x + dis_ * rx, 396)), *c.egri((x + dis_ * rx, 396), (x, 402), (x - dis_ * rx, 386)), dolgu=SOLUK)
            else:
                c.cizgi(d, 10, *c.egri((x - rx, 372), (x, 402), (x + rx, 372)))
            c.cizgi(d, 5, *c.egri((x - rx + 14, 424), (x, 440), (x + rx - 14, 424)), renk=(120, 120, 120, 255))
        c.cizgi(d, 9, *c.egri((388, 346), (440, 326), (494, 300)))
        c.cizgi(d, 9, *c.egri((588, 300), (650, 322), (710, 350)))
        gri, koyu = (200, 200, 204, 255), (110, 110, 114, 255)
        dis = [(388, 520), (378, 560), (396, 580), (386, 622), (410, 634), (406, 676), (436, 684), (440, 724), (470, 724), (486, 764), (512, 748),
               (540, 786), (562, 748), (590, 764), (606, 722), (640, 722), (648, 678), (682, 672), (692, 628), (724, 612), (730, 566), (764, 540), (776, 440)]
        ic = [*c.egri((756, 430), (742, 486), (700, 502)), *c.egri((700, 502), (640, 512), (600, 548)), *c.egri((600, 548), (540, 566), (480, 548)),
              *c.egri((480, 548), (440, 530), (404, 530))]
        c.alan(d, 7, *dis, *ic, dolgu=gri)
        for x, y, boy, e in ((410, 120, 90, -26), (470, 60, 140, -34), (540, 110, 120, -20), (585, 40, 90, -14), (640, 90, 150, 22), (700, 50, 110, 30), (745, 120, 150, 34), (812, 110, 90, 30),
                            (850, 200, 120, 24), (500, 190, 60, -12), (690, 200, 60, 16)):
            c.cizgi(d, 5, *c.egri((x, y), (x + e, y + boy / 2), (x + e / 2, y + boy)), renk=(140, 140, 146, 255))
        for p in (((470, 640), (470, 680), (486, 724)), ((530, 660), (530, 700), (540, 750)), ((590, 650), (596, 690), (584, 724)),
                  ((646, 590), (650, 630), (632, 674)), ((700, 540), (702, 574), (686, 612)), ((426, 575), (428, 610), (440, 650)),
                  ((500, 650), (502, 690), (512, 726)), ((560, 650), (564, 690), (560, 726)), ((676, 560), (676, 600), (660, 640))):
            c.cizgi(d, 5, *c.egri(*p), renk=koyu)
        c.elips(d, 536, 624, 30, 15, c.AGIZ, 6)                                       # ağız bıyığın altında aralık
        c.alan(d, 7, *c.egri((540, 556), (480, 548), (430, 606)), (452, 606), (462, 626), (486, 612), (504, 628), (540, 600),
               (574, 628), (592, 612), (616, 626), (626, 604), (650, 604), *c.egri((650, 604), (600, 548), (540, 556)), dolgu=gri)
        for p in (((520, 574), (486, 578), (464, 604)), ((560, 574), (594, 578), (618, 602))):
            c.cizgi(d, 5, *c.egri(*p), renk=koyu)
    c.ciz(im, yuz)
    im = im.crop((300, 0, 960, 790)).transpose(Image.FLIP_LEFT_RIGHT)
    kenar = Image.new("RGBA", (im.width + 20, im.height + 20), (0, 0, 0, 0))                  # ince kesim kenarına düz kontur
    kenar.alpha_composite(im, (10, 10))
    dolu = ndimage.binary_dilation(np.asarray(kenar)[..., 3] > 128, iterations=8)
    dis = Image.fromarray((dolu * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1))
    alt = Image.new("RGBA", kenar.size, SIYAH)
    alt.putalpha(dis)
    alt.alpha_composite(kenar)
    return alt


# ------------------------------------------------------------- oğul
SOL = 262


def ogul():
    a = np.array(Image.open(K / "ogul_taban.png").convert("RGBA"))
    rgb = a[..., :3].astype(int)
    mavi = (rgb[..., 2] > rgb[..., 0] + 25) & (rgb[..., 2] > 60) & (a[..., 3] > 0)
    boya(a, mavi, (170, 64, 52), (52, 74, 140))
    a[(rgb.min(2) > 232) & (a[..., 3] > 0), :3] = TEN[:3]
    t = Image.fromarray(a, "RGBA")
    d = ImageDraw.Draw(t)
    for k in ((668, 306, 792, 422), (856, 306, 962, 422), (748, 576, 896, 612)):
        d.rectangle(k, fill=TEN)

    def yaka(d):                                # diş gibi duran püsküllerin üstüne düz şerit
        c.alan(d, 9, *c.egri((470, 652), (600, 734), (763, 722)), *c.egri((763, 722), (880, 718), (1000, 678)), (1012, 748),
               *c.egri((1012, 748), (890, 786), (763, 812)), *c.egri((763, 812), (560, 824), (396, 742)), dolgu=(240, 200, 140, 255))
        c.elips(d, 1002, 766, 42, 42, (214, 164, 62, 255), 9)
    c.ciz(t, yaka)
    z = np.array(t)                             # alında kopuk duran çizgi ve kaş arasındaki nokta
    lab, _ = ndimage.label((z[..., :3].max(2) < 190) & (z[..., 3] > 0))
    n = np.bincount(lab.ravel())
    for y0, y1, x0, x1 in ((225, 312, 868, 985), (296, 336, 846, 880)):
        for k in np.unique(lab[y0:y1, x0:x1]):
            if k and n[k] < 2600:
                z[ndimage.binary_dilation(lab == k, iterations=4) & (z[..., 3] > 0), :3] = TEN[:3]
    t = Image.fromarray(z, "RGBA")
    acik, kapali = (_taban(t, baba(x)) for x in (True, False))
    o = lambda x: x + SOL

    def kas(d, ic, w=13):
        c.cizgi(d, w, *c.egri((o(672), 338), (o(728), 322 - ic * .3), (o(786), 318 - ic)))
        c.cizgi(d, w, *c.egri((o(860), 316 - ic), (o(912), 320 - ic * .3), (o(958), 338)))

    a = acik.copy()                             # "Babam üç gün yol geldi"
    def yalvar(d):
        c.goz(d, o(730), 376, 52, 42, 14, 2, 17, 9)
        c.goz(d, o(908), 376, 44, 41, 12, 2, 16, 9)
        kas(d, 10)
        c.agiz(d, o(822), 604, 46, 30, 9)
    c.ciz(a, yalvar)
    a.save(D / "ogul_yalvaran.png")

    a = acik.copy()                             # "Daha nefes alıyor!"
    def bagir(d):
        c.goz(d, o(730), 376, 55, 52, 15, 2, 16, 9)
        c.goz(d, o(908), 376, 46, 50, 13, 2, 15, 9)
        kas(d, 2, 15)
        c.agiz(d, o(822), 612, 58, 52, 10)
    c.ciz(a, bagir)
    a.save(D / "ogul_bagiran.png")

    a = kapali.copy()                            # "Baba... Elin niye soğudu?"
    def sok(d):
        yas(d, o(706), 430, 190, 13)
        yas(d, o(930), 428, 170, 12)
        c.goz(d, o(728), 380, 60, 60, 12, 6, 11, 10)
        c.goz(d, o(910), 380, 50, 57, 10, 6, 10, 10)
        kas(d, 22, 15)
        c.agiz(d, o(822), 612, 40, 56, 10, dis=False)
    c.ciz(a, sok)
    a.save(D / "ogul_gozyasli.png")


def _taban(t, b):
    """Oğulun yüzsüz gövdesi + omzundaki baba."""
    b = b.resize((round(b.width * .8), round(b.height * .8)), Image.LANCZOS).rotate(-24, Image.BICUBIC, expand=True)
    zemin = Image.new("RGBA", (t.width + SOL, t.height), (0, 0, 0, 0))

    def govde(d):                               # babanın omzu ve örtüsü, oğlunun arkasında
        c.alan(d, 9, (20, 1260), (24, 1060), (60, 930), (130, 830), (230, 780), (420, 770), (640, 860), (640, 1260), dolgu=(150, 140, 120, 255))
        c.cizgi(d, 6, *c.egri((110, 900), (150, 1010), (130, 1180)), renk=(96, 88, 74, 255))
        c.cizgi(d, 6, *c.egri((220, 850), (250, 960), (230, 1080)), renk=(96, 88, 74, 255))
    c.ciz(zemin, govde)
    zemin.alpha_composite(b, (0, 224), (6, 0))
    zemin.alpha_composite(t, (SOL, 0))

    def kol(d):                                 # babanın oğlunun omzundan sarkan kolu
        x = SOL
        c.alan(d, 9, (x - 96, 1010), (x - 70, 900), (x + 20, 830), (x + 120, 772), (x + 210, 736), *c.egri((x + 210, 736), (x + 360, 726), (x + 478, 846)), (x + 364, 914),
               (x + 270, 884), (x + 170, 896), (x + 70, 960), (x + 10, 1050), dolgu=(150, 140, 120, 255))
        c.cizgi(d, 6, *c.egri((x + 190, 812), (x + 290, 800), (x + 366, 850)), renk=(96, 88, 74, 255))
        c.cizgi(d, 6, *c.egri((x + 20, 900), (x - 20, 950), (x - 40, 1010)), renk=(96, 88, 74, 255))
        e = lambda a, b: (x + 418 + (a - 334) * 1.22, 878 + (b - 1038) * 1.22)
        for i, (dx, boy) in enumerate(((0, 96), (28, 110), (56, 108), (82, 92))):      # sarkan parmaklar
            px, py = e(302 + dx, 1082 - i * 9)
            d.rounded_rectangle([(px - 19) * S, py * S, (px + 19) * S, (py + boy * 1.22) * S], 18 * S, fill=SOLUK, outline=SIYAH, width=7 * S)
        c.alan(d, 8, *(e(*p) for p in ((290, 1056), (376, 1014), (402, 1080), (394, 1110), (300, 1130), (284, 1100))), dolgu=SOLUK)
        d.polygon([(p[0] * S, p[1] * S) for p in (e(296, 1100), e(392, 1078), e(390, 1116), e(298, 1138))], fill=SOLUK)
    k = Image.new("RGBA", zemin.size, (0, 0, 0, 0))
    c.ciz(k, kol)
    zemin.alpha_composite(k)
    bas = Image.new("RGBA", zemin.size, (0, 0, 0, 0))                         # çene ve sakal kolun üstünde
    bas.alpha_composite(b, (0, 224), (6, 0))
    ust = np.where(ndimage.binary_dilation(np.asarray(k)[..., 3] > 0, iterations=3), np.asarray(bas)[..., 3], 0).astype("uint8")
    bas.putalpha(Image.fromarray(ust))
    zemin.alpha_composite(bas)
    z = np.array(zemin)                         # giysi aşağı uzar; son satırdaki kıvrım gölgeleri düz renge döner
    son = z[1196].copy()
    r = son[:, :3].astype(int)
    son[(r[:, 0] > 120) & (r[:, 1] < 90) & (r[:, 2] < 90), :3] = (170, 64, 52)
    son[(r[:, 0] > 140) & (r[:, 1] > 120) & (r[:, 2] < 200) & (np.arange(len(r)) > 1100), :3] = (218, 190, 150)
    zemin = Image.fromarray(np.concatenate([z[:1197], np.repeat(son[None], 420, axis=0)]), "RGBA")
    return zemin


# ------------------------------------------------------------- görevli (koordinatlar kaynağın 3 katı, dosya sola bakar)
def gorevli():
    t = Image.open(K / "gorevli_taban.png").convert("RGBA")
    t = t.resize((t.width * 3, t.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 90, 2)).crop((0, 0, 1773, 1548))
    a = np.array(t)
    a[..., 3] = np.where(ndimage.binary_erosion(a[..., 3] > 128, iterations=3), a[..., 3], 0)
    a[..., 3] = np.asarray(Image.fromarray(a[..., 3]).filter(ImageFilter.GaussianBlur(1.2)))
    rgb = a[..., :3].astype(int)
    yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    pelerin = (rgb[..., 0] > 60) & (rgb[..., 1] < 70) & (yy > 1150)
    pelerin = ndimage.binary_dilation(pelerin, iterations=4) & (rgb[..., 1] < 90) & (yy > 1150) & (rgb[..., 0] > 42)
    a[pelerin, :3] = (238, 236, 228)
    yuz = (yy < 1210) & (a[..., 3] > 0) & (rgb.min(2) > 120)
    a[yuz, :3] = TEN[:3]
    mavi = (rgb[..., 2] > rgb[..., 0] + 6) & (yy < 1240) & (rgb.max(2) > 70)                 # yaş izleri
    a[ndimage.binary_dilation(mavi, iterations=4) & (yy < 1240) & (xx > 400) & (xx < 1300) & (rgb.max(2) > 45), :3] = TEN[:3]
    a[(yy >= 1180) & (yy < 1420) & (rgb[..., 0] > 200) & (rgb[..., 2] > 150) & ~pelerin & (xx > 600) & (xx < 1340), :3] = TEN[:3]
    benek = (a[..., :3].min(2) < 215) & (a[..., 3] > 0)                                    # silinen yaşlardan kalan benekler
    lab, _ = ndimage.label(benek)
    benek &= np.bincount(lab.ravel())[lab] < 700
    a[ndimage.binary_dilation(benek, iterations=4) & (yy < 1330) & (xx > 440) & (xx < 1300) & (a[..., :3].min(2) < 250), :3] = TEN[:3]
    t = Image.fromarray(a, "RGBA")
    d = ImageDraw.Draw(t)
    d.polygon([(470, 300), (720, 240), (900, 240), (1060, 480), (1060, 740), (800, 745), (800, 690), (650, 690), (610, 745), (430, 745), (418, 540)], fill=TEN)
    d.polygon([(446, 740), (560, 740), (560, 910), (640, 915), (900, 915), (925, 760), (985, 760), (985, 1060), (870, 1160), (700, 1178), (610, 1165), (540, 1080), (496, 960), (470, 900)], fill=TEN)
    d.polygon([(800, 760), (850, 780), (920, 930), (920, 1010), (880, 1000), (858, 910), (815, 800)], fill=TEN)
    d.rectangle([640, 1478, 900, 1548], fill=(238, 236, 228))
    d.ellipse([720, 1408, 824, 1520], fill=(214, 164, 62), outline=SIYAH, width=9)      # kurukafalı broş: düz altın
    genis = Image.new("RGBA", (t.width + 160, t.height + 420), (0, 0, 0, 0))

    def etek(d):                                # pelerin aşağı uzar: motorun uzattığı satırda çizgiler çubuk gibi duruyordu
        c.alan(d, 10, (196, 1500), (196, 2000), (1950, 2000), (1950, 1500), dolgu=(238, 236, 228, 255))
        for x, y in ((560, 1640), (800, 1600), (1010, 1620), (1300, 1590), (1620, 1610)):
            c.cizgi(d, 9, *c.egri((x, y), (x - 24, 1790), (x + 6, 2000)), renk=(120, 116, 104, 255))

    def asa(d):
        for w, renk in ((52, SIYAH), (34, (132, 92, 56, 255))):
            c.cizgi(d, w, (222, 190), (222, 1600), renk=renk)
        c.elips(d, 222, 176, 38, 38, (132, 92, 56, 255), 9)
        n = [(222 + 62 * np.sin(y / 74), y) for y in np.arange(330, 1120, 8)]
        on = lambda y: np.cos(y / 74) > 0       # yılanın asanın önünden geçen yarısı
        for w, renk in ((50, SIYAH), (32, (92, 142, 84, 255))):
            c.cizgi(d, w, *n, renk=renk)
        y = 330
        for w, renk in ((34, (132, 92, 56, 255)),):
            for k in range(-2, 8):              # öteki yarı asanın arkasında kalır
                o_ = (np.pi * (2 * k + 1)) * 74
                if 370 < o_ < 1080:
                    d.rectangle([(222 - 17) * S, (o_ - 44) * S, (222 + 17) * S, (o_ + 44) * S], fill=renk)
                    c.cizgi(d, 9, (222 - 22, o_ - 44), (222 - 22, o_ + 44))
                    c.cizgi(d, 9, (222 + 22, o_ - 44), (222 + 22, o_ + 44))
        bx, by = n[0]
        c.alan(d, 9, *c.egri((bx + 8, by + 24), (bx - 30, by - 60), (bx - 108, by - 40)), *c.egri((bx - 108, by - 40), (bx - 130, by + 8), (bx - 20, by + 26)), dolgu=(92, 142, 84, 255))
        c.elips(d, bx - 62, by - 22, 8, 8, SIYAH)
    c.ciz(genis, asa)
    c.ciz(genis, etek)
    genis.alpha_composite(t.crop((0, 0, t.width, 1530)), (160, 0))

    def el(d):                                  # asayı tutan el
        c.alan(d, 10, (420, 1290), (330, 1210), (236, 1190), (206, 1330), (214, 1985), (700, 1985), (610, 1560), dolgu=(238, 236, 228, 255))
        c.cizgi(d, 8, *c.egri((330, 1300), (370, 1390), (360, 1500)), renk=(120, 116, 104, 255))
        c.alan(d, 9, (170, 1130), (276, 1130), (290, 1226), (160, 1226), dolgu=TEN)
        d.rounded_rectangle([146 * S, 1086 * S, 300 * S, 1244 * S], 44 * S, fill=TEN, outline=SIYAH, width=11 * S)     # asayı saran yumruk
        for y in (1126, 1164, 1202):
            c.cizgi(d, 9, *c.egri((150, y), (186, y - 6), (226, y)))
        c.alan(d, 10, *c.egri((296, 1180), (300, 1100), (254, 1082)), *c.egri((254, 1082), (214, 1078), (222, 1112)), *c.egri((222, 1112), (256, 1130), (252, 1190)),
               dolgu=TEN)
        d.polygon([(262 * S, 1176 * S), (289 * S, 1168 * S), (289 * S, 1214 * S), (258 * S, 1206 * S)], fill=TEN)
    c.ciz(genis, el)
    o = lambda x: x + 160

    a = genis.copy()                            # "Burada can vermek yasak!"
    def sert(d):
        c.goz(d, o(540), 640, 78, 50, -24, 2, 24, 11)
        c.goz(d, o(900), 636, 92, 54, -28, 2, 26, 11)
        c.cizgi(d, 24, *c.egri((o(440), 520), (o(540), 530), (o(640), 596)))
        c.cizgi(d, 24, *c.egri((o(776), 592), (o(900), 524), (o(1024), 506)))
        c.cizgi(d, 9, *c.egri((o(690), 500), (o(700), 540), (o(690), 580)))
        c.cizgi(d, 9, *c.egri((o(730), 500), (o(724), 540), (o(732), 580)))
        c.agiz(d, o(715), 1024, 100, 68, 12)
    c.ciz(a, sert)
    a.save(D / "gorevli_sert.png")

    a = genis.copy()                            # "İyileşmeyecek hasta giremez"
    def soguk(d):
        for x, rx in ((540, 78), (900, 92)):
            c.goz(d, o(x), 650, rx, 46, -22, 8, 23, 11)
            d.chord([(o(x) - rx) * S, 604 * S, (o(x) + rx) * S, 696 * S], 180, 360, fill=TEN, outline=SIYAH, width=10 * S)
        c.cizgi(d, 20, *c.egri((o(446), 560), (o(540), 540), (o(636), 570)))
        c.cizgi(d, 20, *c.egri((o(786), 566), (o(900), 530), (o(1016), 548)))
        c.agiz(d, o(715), 1020, 70, 30, 11)
    c.ciz(a, soguk)
    a.save(D / "gorevli_soguk.png")


if __name__ == "__main__":
    ogul()
    gorevli()
