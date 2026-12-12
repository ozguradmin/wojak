# Görsel hazırlığı: cemberlitas-palladion (kaynaklar Commons; lisanslar episode.yaml sources'ta)
from PIL import Image, ImageEnhance, ImageOps, ImageStat
from pathlib import Path
import numpy as np
D = Path(__file__).parent / "img"

# Arka plan: Konstantin Sütunu (Çemberlitaş), kaideden göğe (Vmenkov 2010, CC BY-SA 3.0). Alt köşelerdeki direk, kablo,
# bina ve ağaç kırpım dışında kalır (y < 1300).
a = Image.open(D / "arka_cemberlitas_1.jpg").convert("RGB")
bg = a.crop((60, 180, 1200, 1320)).resize((1080, 1080), Image.LANCZOS)
bg = ImageEnhance.Color(bg).enhance(0.40)
bg = ImageEnhance.Brightness(bg).enhance(0.95)
bg.save(D / "arka.jpg", quality=92)

def kanit(src, box, out, gama=None, w=1080):
    im = Image.open(D / src).convert("RGB").crop(box)
    if gama:
        im = im.point([round(255 * (v / 255) ** gama) for v in range(256)] * 3)
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im.save(D / out, quality=93)
    print(out, im.size)

# Kanıt 1: Odysseus ve Diomedes Palladion'u Truva'dan kaçırıyor; Apulia kırmızı figürlü oinokhoe, MÖ 360-350, Louvre K36
# (Bibi Saint-Pol, PD-self). Tur 1 MUST (görsel): yalnız baş-gövde + ortadaki beyaz Palladion, bel altı kadraj dışında;
# 1,5x büyütme, 1080x537. (Tur 2'deki Pompeii freski, Commons açıklamasındaki müze ticari kullanım notu yüzünden çıkarıldı.)
kanit("kanit_palladion_2.jpg", (300, 790, 1020, 1148), "kanit_1.jpg", gama=0.9)   # görsel hakem tur 3 SHOULD: koyu
# Kanıt 2 (son kare): "The burnt column, Constantinople" fotokrom baskı, 1890-1900, LOC Photochrom (PD-1923).
kanit("kanit_eski_1.jpg", (620, 1110, 1880, 2062), "kanit_2.jpg")

def olc(p):
    im = Image.open(p).convert("RGB").resize((720, 720))
    hsv = np.array(im.convert("HSV")).astype(float)
    g = np.array(im.convert("L")).astype(float)
    lap = np.abs(g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:])
    print(p.name, "parlaklik %.0f doygunluk %.2f laplace_var %.0f" % (g.mean(), hsv[..., 1].mean() / 255, lap.var()))
olc(D / "arka.jpg")
