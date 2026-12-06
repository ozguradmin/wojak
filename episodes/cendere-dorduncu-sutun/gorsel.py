"""cendere-dorduncu-sutun: arka plan ve kanıt görsellerini hazırlar.

    python episodes/cendere-dorduncu-sutun/gorsel.py

Kaynaklar (img/ altında, tools/commons.py indir ile, 1920 px):
  arka_aday4.jpg        'Severus Bridge (CENDERE KÖPRÜSÜ).jpg', Mutlu88, CC BY-SA 4.0 (sol üst kare: kemer + kaya;
                        köprü üstündeki iki küçük ziyaretçi ve sudaki yüzücüler kırpım dışında)
  kanit1_bos_uc.jpg     'Cendere Bridge (4996058723).jpg', Klearchos Kapoutsis, CC BY 2.0 (özgün 1024 px)
  kanit2_yazit.jpg      '1366 - Inscription for Geta (198-209 AD) - Museo Archeologico, Cagliari - Photo by Giovanni
                        Dall'Orto, November 11 2016.jpg', G.dallorto, {{self|Attribution}} (CC BY eşdeğeri)
  (tur 1-2'de son kare Berlin tondosuydu (ArchaiOptix, CC BY-SA 4.0); görsel hakem "kazınmış yüz telefonda okunmuyor" dedi)
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

IMG = Path(__file__).resolve().parent / "img"


def olc(im, ad):
    a = np.asarray(im.convert("RGB").resize((720, 720 * im.height // im.width))).astype(np.float32)
    hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(np.float32)
    g = np.asarray(im.convert("L").resize((720, 720 * im.height // im.width))).astype(np.float32)
    lap = (np.roll(g, 1, 0) + np.roll(g, -1, 0) + np.roll(g, 1, 1) + np.roll(g, -1, 1) - 4 * g)[2:-2, 2:-2].var()
    print(f"{ad}: {im.size} parlaklık {a.mean():.0f} doygunluk {hsv[..., 1].mean() / 255:.2f} laplace {lap:.0f}")


def arka(renk=0.85, parlak=1.18, kutu=(0, 90, 900, 990)):
    im = Image.open(IMG / "arka_aday4.jpg").convert("RGB").crop(kutu).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(renk)
    im = ImageEnhance.Brightness(im).enhance(parlak)
    im.save(IMG / "arka.jpg", quality=92)
    olc(im, "arka.jpg")


def kanit1():
    """Köprünün tek sütunlu ucu, yolun ekseninden: solda Caracalla sütunu, sağda karşısı boş."""
    im = Image.open(IMG / "kanit1_bos_uc.jpg").convert("RGB")
    # tepedeki modern elektrik direği: 35 px soldaki aynı yükseklikteki gökyüzüyle örtülür
    a = np.asarray(im).copy()
    a[116:184, 658:692] = a[116:184, 623:657]
    # sağ tepedeki ahşap direk ve tel: gökyüzü satırlarında koyu pikseller satırın gökyüzü rengine çekilir
    for y in range(100, 155):
        satir = a[y, 760:880].astype(int)
        lum = satir.sum(-1)
        gok = np.median(satir[lum > np.percentile(lum, 40)], axis=0)
        koyu = lum < gok.sum() - 25
        a[y, 760:880][koyu] = gok.astype(np.uint8)
    im = Image.fromarray(a).crop((0, 0, 880, 666))  # sağdaki modern metal korkuluk dışarıda
    im = im.resize((1080, 816), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.85)
    im.save(IMG / "kanit_1.jpg", quality=92)
    olc(im, "kanit_1.jpg")


def kanit2():
    """Cagliari yazıtı (AE 1928, 117): Geta'nın adının geçtiği satır kazınmış, alttaki iki satır sağlam."""
    # sol üst yarıya sıkı kırpım: kazınmış satır ~110 px yükseklikte (görsel hakem tur 3 SHOULD)
    im = Image.open(IMG / "kanit2_yazit.jpg").convert("RGB").crop((20, 320, 1300, 1078))
    im = im.resize((1080, 640), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im = im.point(lambda v: round(255 * (v / 255) ** 0.85))
    im.save(IMG / "kanit_2.jpg", quality=92)
    olc(im, "kanit_2.jpg")


if __name__ == "__main__":
    arka()
    kanit1()
    kanit2()
