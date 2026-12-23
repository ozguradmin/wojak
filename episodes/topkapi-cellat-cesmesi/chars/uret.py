"""Cellat Çeşmesi karakterleri: hazır wojak çizimleri (HF clayshoaf/Wojaks) + ters köşe yüzü.

A  yaşlı amca (sol) : kütüphane 5_Crying_Wojak/438 'Sad Ottoman Person' (fes, kır saç, kır bıyık, siyah ceket; 429x492).
                      2,5x LANCZOS + UnsharpMask; mavi gözyaşları beyaza boyanır (kaygılı kaş ve kırışıklar kalır).
                      Dosyada yüz ve göz bebekleri sağa bakıyor. Göğüsten kesilir.
B  genç efendi (sağ): kütüphane 5_Bloomer/3574 'Ottoman Bloomer' (fes, siyah bıyık, siyah ceket, kapalı gözle gülümser;
                      435x499). 2,5x büyütülür, göğüsten kesilir. Dosyada yüz sağa bakar (motor aynalar).
   Ters köşe (genc_sok): kapalı göz yayları, gülümseme ve alın çizgileri silinir; iç ucu kalkık kaş, iri yuvarlak göz +
                      küçük göz bebeği (dosyada sağa), "O" ağız, alında mavi soğuk ter çizgileri, yüzün önünde konturun
                      dışında üç damla (el kitabı §10 tarifi).
Çalıştır: python episodes/topkapi-cellat-cesmesi/chars/uret.py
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


def buyut(ad):
    im = Image.open(K / ad).convert("RGBA")
    im = im.resize((im.width * 5 // 2, im.height * 5 // 2), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(2, 60, 2))


def amca():
    a = np.array(buyut("lib_sad_ottoman.png"))
    rgb = a[..., :3].astype(int)
    yy, _ = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    mavi = (a[..., 3] > 0) & (rgb[..., 2] > rgb[..., 0] + 30) & (rgb[..., 2] > 110) & (yy < 900)
    mavi = np.array(Image.fromarray((mavi * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))) > 0
    mavi &= ~((rgb.mean(axis=2) < 90) & (np.ptp(rgb, axis=2) < 40))  # siyah kontur korunur
    a[mavi, :3] = 255
    Image.fromarray(a, "RGBA").crop((0, 0, a.shape[1], KES_A)).save(D / "amca_sakin.png")


def genc_taban():
    return buyut("lib_ottoman_bloomer.png").crop((0, 0, 1087, KES_B))


def genc():
    base = genc_taban()
    base.save(D / "genc_sakin.png")
    a = np.array(base)
    ten = tuple(int(c) for c in a[600, 520, :3]) + (255,)
    v = base.copy()
    d = ImageDraw.Draw(v)
    # sil: kapalı göz yayları, kaş arası çizgiler, alın kırışıkları, gülümseme
    d.rectangle((545, 452, 690, 508), fill=ten)
    d.rectangle((760, 455, 865, 508), fill=ten)
    d.rectangle((630, 415, 700, 462), fill=ten)
    d.rectangle((748, 360, 870, 476), fill=ten)
    d.rectangle((650, 722, 800, 756), fill=ten)
    # iç ucu kalkık kaşlar (iç uçlar burna doğru)
    d.line([(560, 462), (612, 450), (668, 420)], fill=SIYAH, width=W, joint="curve")
    d.line([(768, 420), (818, 440), (862, 456)], fill=SIYAH, width=W, joint="curve")
    # iri yuvarlak gözler, küçük göz bebekleri öne (dosyada sağa)
    d.ellipse((566, 470, 668, 560), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((774, 470, 858, 552), fill=BEYAZ, outline=SIYAH, width=W)
    d.ellipse((628, 503, 650, 525), fill=SIYAH)
    d.ellipse((820, 502, 840, 522), fill=SIYAH)
    # açık "O" ağız (bıyığın altında)
    d.ellipse((684, 724, 748, 800), fill=(60, 25, 25, 255), outline=SIYAH, width=W)
    d.ellipse((695, 768, 737, 796), fill=(200, 90, 100, 255))
    # alında mavi soğuk ter çizgileri (fesin altında)
    for x0, y0, ln in [(585, 418, 22), (640, 412, 22), (700, 404, 22), (760, 392, 20), (815, 380, 20)]:
        pts = [(x0 + 3.0 * np.sin(t / 4.0), y0 + t) for t in np.arange(0, ln, 1.0)]
        d.line(pts, fill=MAVI, width=8, joint="curve")
    # yüzün önünde (dosyada sağda, konturun dışında) üç ter damlası
    for cx, cy, s in [(944, 440, 19), (962, 515, 17), (946, 588, 15)]:  # tur 1 SHOULD: daha iri, başa daha yakın
        d.polygon([(cx, cy - 2.2 * s), (cx - s, cy), (cx + s, cy)], fill=MAVI)
        d.ellipse((cx - s, cy - s, cx + s, cy + s), fill=MAVI, outline=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx - s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx + s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.ellipse((cx - s * 0.45, cy - s * 0.5, cx - s * 0.05, cy - s * 0.1), fill=(220, 240, 255, 255))
    v.save(D / "genc_sok.png")


KES_A = 1130
KES_B = 1060

if __name__ == "__main__":
    amca()
    genc()
    print("tamam")
