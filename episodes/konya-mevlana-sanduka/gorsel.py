"""konya-mevlana-sanduka: arka plan ve kanıt 1 hazırlığı.

    python episodes/konya-mevlana-sanduka/gorsel.py   # -> img/arka.jpg, img/kanit_1.jpg (+ ölçüler)

img/arka_2.jpg = 'Konya, Mevlana museum, inside-1.jpg' (Dguendel, 2007, CC BY 3.0)
img/kanit_turbe.jpg = 'Konya Mevlana Museum from park 2573.jpg' (Dosseman, 2010, CC BY-SA 4.0)
Kanıt 2 (son kare) kupur.py'de üretilir.
"""
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"


def olc(im, ad):
    k = im.convert("RGB").resize((720, int(720 * im.height / im.width)))
    a = np.asarray(k).astype(np.float32)
    hsv = np.asarray(k.convert("HSV")).astype(np.float32) / 255
    g = np.asarray(k.convert("L")).astype(np.float32)
    lap = g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]
    print(f"{ad}: parlaklık {g.mean():.0f}  doygunluk {hsv[..., 1].mean():.2f}  laplace var {lap.var():.0f}")


def kavuk_sil(k):
    """Tur 2 (takipçi hakem MUST): kapı önündeki sandukanın üstündeki beyaz kavuk telefonda ayakta duran bir ziyaretçi gibi
    okunuyordu. Bölge, hemen üstündeki duvar (kapı solunda) ve kapı içi (kapı pervazının sağında) şeritleri aşağı doğru
    aynalanarak doldurulur; dikiş yumuşatılır. Arka plan renderde ayrıca bulanıklaşır."""
    a = np.asarray(k).astype(np.float32).copy()
    y0, y1 = 372, 590                      # kavuğun dikey aralığı (sandukanın üst kenarına kadar)
    bant = 70                              # örnek alınan şeridin yüksekliği (kavuğun hemen üstü)
    for xa, xb in ((185, 270), (270, 400)):   # duvar | kapı içi
        ornek = a[y0 - bant:y0, xa:xb]
        dolgu = []
        n = 0
        while sum(len(d) for d in dolgu) < y1 - y0:
            dolgu.append(ornek[::-1] if n % 2 == 0 else ornek)
            n += 1
        a[y0:y1, xa:xb] = np.concatenate(dolgu)[: y1 - y0]
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    yum = im.filter(ImageFilter.GaussianBlur(3))
    m = Image.new("L", im.size, 0)
    from PIL import ImageDraw
    ImageDraw.Draw(m).rectangle((178, y0 - 6, 408, y1 + 2), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(6))
    return Image.composite(yum, im, m)


def arka():
    im = Image.open(IMG / "arka_2.jpg").convert("RGB")
    # tur 2: iki yandaki açık mermer sütunlar (sağdaki B'nin gri başlığıyla kaynaşıyordu) kırpımla dışarıda
    x0 = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    k = im.crop((x0, 0, x0 + 975, 975)).resize((1080, 1080), Image.LANCZOS)
    k = ImageEnhance.Color(k).enhance(0.62)
    k = ImageEnhance.Brightness(k).enhance(1.22)
    k = kavuk_sil(k)
    k.save(IMG / "arka.jpg", quality=92)
    olc(k, "arka")
    olc(k.filter(ImageFilter.GaussianBlur(1.6)), "arka (blur 1.6)")


def kanit_1():
    im = Image.open(IMG / "kanit_turbe.jpg").convert("RGB")      # 1920x1278
    k = im.crop((100, 0, 1920, 1000)).resize((1080, 593), Image.LANCZOS)   # alttaki bahçe lambaları dışarıda
    k = ImageEnhance.Color(k).enhance(0.9)
    k.save(IMG / "kanit_1.jpg", quality=92)
    olc(k, "kanit_1")


if __name__ == "__main__":
    arka()
    kanit_1()
