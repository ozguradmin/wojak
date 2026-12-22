"""silifke-goksu-imparator-1190 karakterleri: hazır wojak çizimleri + ters köşe yüzü.

A  keşiş (solda; seferdeki din adamı, kurgu): wojakland 'sad_monk_wojak' (tonsürlü, kahverengi cüppe; 401x465). 3x LANCZOS +
   UnsharpMask ile büyütülür, göğüsten kesilir (y 1050; tur 1 görsel hakem MUST 3: yüzler küçüktü). Dosyada burun sağa;
   göz bebekleri ortadaydı, sağa alındı (yon: sag).
   Ters köşe (kesis_sok): kaş çizgileri, gözler ve ağız silinir; alın saç bandının altında kaldığı için mavi dikey çizgiler
   tonsüre (başın açık tepesi) çizilir; iç ucu kalkık kaş, iri yuvarlak göz + küçük göz bebeği (sağa), "O" ağız, yüzün
   önünde (~35 px dışarıda) üç damla (el kitabı §10 tarifi).
   (Tur 1'deki şövalye 'knight_6_wojak' konik miğfer yüzünden yüzü küçük bıraktığı için çıkarıldı.)
B  imparator (sağda): wojakland 'holy_roman_emperor_smug_wojak' (Reichskrone, düz MS-Paint yüz; 336x462), 3x büyütülür.
   Tur 2 görsel hakem SHOULD: önceki yarı gerçekçi imparatorun yüzü küçük ve üslubu keşişten farklıydı. Sırıtan göz/ağız silinip
   sakin göz, düz kaş ve düz ağız çizilir (gerçek kişiye kötü yüz yok); saç ve sakal kızıla boyanır (scipy.ndimage.label ile
   bağlı bölge; cüppe dokunulmaz); y 1300'den (sakalın altı) kesilir. Dosyada burun ve göz bebekleri sağa (yon: sag).
Çalıştır: python episodes/silifke-goksu-imparator-1190/chars/uret.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

D = Path(__file__).parent
K = D / "kaynak"
SIYAH = (0, 0, 0, 255)
BEYAZ = (255, 255, 255, 255)
MAVI = (70, 150, 235, 255)
MAVI_KOYU = (25, 80, 170, 255)
W = 7
KESIM_A = 1050


def kesis():
    src = Image.open(K / "sad_monk_wojak.png").convert("RGBA")
    # 401x465 küçük: 3x LANCZOS + UnsharpMask (el kitabı §10); çizim büyütülmüş tuvalde yapılır
    big = src.resize((src.width * 3, src.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    # sakin: göz bebekleri sağa (burun dosyada sağa bakıyor)
    s = big.copy()
    d = ImageDraw.Draw(s)
    d.rectangle((684, 440, 730, 474), fill=BEYAZ)
    d.ellipse((732, 436, 772, 478), fill=SIYAH)
    d.rectangle((958, 446, 988, 480), fill=BEYAZ)
    d.ellipse((988, 440, 1022, 478), fill=SIYAH)
    s.crop((0, 0, big.width, KESIM_A)).save(D / "kesis_sakin.png")

    v = big.copy()
    d = ImageDraw.Draw(v)
    # sil: gözler, kaş çizgileri, ağız
    d.rectangle((648, 412, 792, 492), fill=BEYAZ)
    d.rectangle((922, 422, 1034, 502), fill=BEYAZ)
    d.rectangle((794, 378, 810, 404), fill=BEYAZ)
    d.rectangle((908, 374, 924, 420), fill=BEYAZ)
    d.rectangle((748, 732, 952, 778), fill=BEYAZ)
    # tonsürde (başın açık tepesi) mavi dikey çizgiler
    for x0 in (600, 650, 700, 750, 800):
        pts = [(x0 + 5.0 * np.sin(t / 5.0), 34 + t) for t in np.arange(0, 78, 1.0)]
        d.line(pts, fill=MAVI, width=11, joint="curve")
    # iç ucu kalkık kaşlar (saç bandının hemen altı)
    d.line([(662, 424), (720, 416), (788, 400)], fill=SIYAH, width=9, joint="curve")
    d.line([(928, 398), (980, 406), (1030, 422)], fill=SIYAH, width=9, joint="curve")
    # iri yuvarlak gözler, küçük göz bebekleri sağa
    d.ellipse((672, 430, 768, 526), fill=BEYAZ, outline=SIYAH, width=9)
    d.ellipse((936, 434, 1024, 522), fill=BEYAZ, outline=SIYAH, width=9)
    d.ellipse((738, 466, 760, 488), fill=SIYAH)
    d.ellipse((994, 468, 1014, 488), fill=SIYAH)
    # "O" ağız
    d.ellipse((824, 726, 878, 800), fill=(60, 25, 25, 255), outline=SIYAH, width=9)
    d.ellipse((834, 766, 868, 796), fill=(200, 90, 100, 255))
    # yüzün önünde üç damla (yüz konturu ~x 1090)
    for cx, cy, s_ in [(1136, 446, 25), (1162, 542, 22), (1140, 630, 20)]:
        d.polygon([(cx, cy - 2.2 * s_), (cx - s_, cy), (cx + s_, cy)], fill=MAVI)
        d.ellipse((cx - s_, cy - s_, cx + s_, cy + s_), fill=MAVI, outline=MAVI_KOYU, width=5)
        d.line([(cx, cy - 2.2 * s_), (cx - s_, cy - 2)], fill=MAVI_KOYU, width=5)
        d.line([(cx, cy - 2.2 * s_), (cx + s_, cy - 2)], fill=MAVI_KOYU, width=5)
        d.ellipse((cx - s_ * 0.45, cy - s_ * 0.5, cx - s_ * 0.05, cy - s_ * 0.1), fill=(220, 240, 255, 255))
    v.crop((0, 0, big.width, KESIM_A)).save(D / "kesis_sok.png")


def imparator():
    src = Image.open(K / "holy_roman_emperor_smug_wojak.png").convert("RGBA")
    # 336x462 küçük: 3x LANCZOS + UnsharpMask; düz MS-Paint yüz, Reichskrone
    big = src.resize((src.width * 3, src.height * 3), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    a = np.array(big).astype(int)

    def ten_maskesi(a):
        r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
        return (r > 140) & (r < 215) & (g > 110) & (g < 180) & (b > 50) & (b < 130) & (r > b + 40) & (al > 0)

    # sırıtan ağız çizgisi sakal rengine boyanır
    sakal = ten_maskesi(a)
    kutu = np.zeros_like(sakal)
    kutu[995:1100, 555:900] = True
    a[kutu & (a[..., :3].sum(-1) < 200), :3] = a[sakal & kutu][:, :3].mean(0).astype(int)
    im = Image.fromarray(a.astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    # sil: kurnaz göz ve kaşlar, göz kenarı kırışığı, yanak kıvrımı
    for kutu_ in [(470, 620, 660, 815), (765, 645, 945, 825), (415, 735, 480, 815), (482, 920, 545, 960)]:
        d.rectangle(kutu_, fill=BEYAZ)
    # saç ve sakal kızıla (Barbarossa = "kızıl sakal"); alttaki cüppe ayrı bileşen, dokunulmaz
    a = np.array(im).astype(int)
    lab, n = ndimage.label(ten_maskesi(a))
    sec = np.zeros(lab.shape, bool)
    for k in range(1, n + 1):
        ys = np.nonzero(lab == k)[0]
        if len(ys) >= 300 and ys.min() >= 540 and ys.max() < 1340:
            sec |= lab == k
    l = 0.30 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2]
    kizil = np.stack([l * 1.18, l * 0.50, l * 0.30], -1).clip(0, 255)
    a[..., :3][sec] = kizil[sec]
    a[..., :3][sec] = np.median(a[sec][:, :3], 0).astype(int)   # düz renk: eski sırıtma çizgilerinin açık izleri kalmasın
    # ağız kutusunda kalan açık renkli kenar pikselleri de sakal kızılı
    kutu = np.zeros(lab.shape, bool)
    kutu[995:1100, 555:900] = True
    top = a[..., :3].sum(-1)
    a[kutu & ~sec & (top > 150) & (top < 690) & (a[..., 3] > 0), :3] = np.median(a[sec][:, :3], 0).astype(int)
    im = Image.fromarray(a.astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    # sakin yüz: düz kaşlar, kalın üst kapak, göz bebeği dosyada sağa (burun sağa bakıyor), düz ağız
    d.line([(488, 690), (560, 680), (640, 684)], fill=SIYAH, width=11, joint="curve")
    d.line([(785, 692), (870, 688), (945, 700)], fill=SIYAH, width=11, joint="curve")
    d.line([(498, 752), (560, 742), (632, 748)], fill=SIYAH, width=12, joint="curve")
    d.line([(512, 792), (570, 798), (622, 790)], fill=SIYAH, width=6, joint="curve")
    d.ellipse((584, 748, 626, 792), fill=SIYAH)
    d.line([(798, 764), (860, 756), (922, 762)], fill=SIYAH, width=12, joint="curve")
    d.line([(808, 800), (860, 806), (912, 798)], fill=SIYAH, width=6, joint="curve")
    d.ellipse((872, 762, 912, 802), fill=SIYAH)
    d.line([(650, 1040), (730, 1044), (805, 1050)], fill=SIYAH, width=9, joint="curve")
    im.crop((0, 0, im.width, 1300)).save(D / "imparator_sakin.png")

if __name__ == "__main__":
    kesis()
    imparator()
    print("tamam")
