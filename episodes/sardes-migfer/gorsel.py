"""sardes-migfer görselleri: arka plan + iki kanıt (kırpım, renk). Kaynaklar img/*_kaynak değil, araştırmacının indirdiği dosyalar."""
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps, ImageStat
import numpy as np

D = Path(__file__).resolve().parent / "img"


def olc(im, ad):
    k = im.convert("RGB").resize((720, int(720 * im.height / im.width)))
    hsv = np.asarray(k.convert("HSV")).astype(float) / 255
    g = np.asarray(k.convert("L")).astype(float)
    lap = (g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:])
    ust = hsv[: int(hsv.shape[0] * 0.19), :, 1].mean()
    print(f"{ad}: {im.size} parlaklık {g.mean():.0f} doygunluk {hsv[...,1].mean():.2f} üst bant doygunluk {ust:.2f} üst parlaklık {g[: int(g.shape[0]*0.19)].mean():.0f} laplace var {lap.var():.0f}")


# arka plan: Artemis Tapınağı sütunları + arkada akropolün kayalığı (Mark Landon 1991, CC BY 4.0)
a = Image.open(D / "arka_1.jpg").convert("RGB")
# tur 2 (görsel hakem MUST 2): gökyüzü bandı daraltıldı (kırpım aşağı kaydı), renk 0,72 -> 0,50
x0, y0, s = 440, 100, 1161   # iki yüksek sütun da kadrajda (yarım sütun yok)
a = a.crop((x0, y0, x0 + s, y0 + s)).resize((1080, 1080), Image.LANCZOS)
a = ImageEnhance.Color(a).enhance(0.50)
a = ImageEnhance.Brightness(a).enhance(0.95)
a.save(D / "arka.jpg", quality=92)
olc(a, "arka")

# kanıt 1: akropolün sarp yamacı (Klaus-Peter Simon 2000, CC BY 3.0) — üst kısım, modern öğeler altta kalıyor
k = Image.open(D / "kanit1_burgberg.jpg").convert("RGB")
print("burgberg", k.size)
# tur 2 (görsel hakem MUST 1): gökyüzü ve çam dışarıda, yalnız kayalık yamaç + tepedeki kale kalıntısı; autocontrast
KX0, KY0, KX1, KY1 = 680, 270, 1424, 640   # tur 2 SHOULD: üstteki soluk gök şeridi daraltıldı (1,45x)
k = k.crop((KX0, KY0, KX1, KY1))
k = k.resize((1080, round(1080 * k.height / k.width)), Image.LANCZOS)
k = ImageEnhance.Contrast(k).enhance(1.35)
k = ImageEnhance.Brightness(k).enhance(0.97)
k = ImageEnhance.Color(k).enhance(0.75)   # taramadaki mor/mavi pus
k.save(D / "kanit_1.jpg", quality=92)
olc(k, "kanit_1")

# kanıt 2 (son kare): Myson amforası, Louvre G 197 — odun yığını üstünde Kroisos (Bibi Saint-Pol, kamu malı)
m = Image.open(D / "kanit2_amfora.jpg").convert("RGB")
print("amfora", m.size)
MX0, MY0, MX1, MY1 = 300, 120, 1920, 1342
m = m.crop((MX0, MY0, MX1, MY1))
m = m.resize((1080, round(1080 * m.height / m.width)), Image.LANCZOS)
m.save(D / "kanit_2.jpg", quality=92)
olc(m, "kanit_2")
