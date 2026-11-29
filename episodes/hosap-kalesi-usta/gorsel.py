"""hosap-kalesi-usta görselleri: arka plan + iki kanıt (yalnız kırpım, ölçek, renk; rötuş ve üretken model yok).

    python episodes/hosap-kalesi-usta/gorsel.py

Kaynaklar (img/ altında, tools/commons.py indir ile):
  arka_3.jpg       'Hosap Kale - panoramio.jpg', Raki_Man (2007), CC BY 3.0 — 1280x960 (özgün 1600x1200)
  kanit_kale.jpg   'Hoşap 24 05 2010 Burg.jpg', Volker Höhfeld (2010), CC BY-SA 4.0 — 1920x1440 küçük resim
  kanit_kapi.jpg   'Güzelsu, Burg Hoşap (kurdisch, 17. Jhdt.) (38611354250).jpg', Herbert Frank (2007), CC BY 2.0 — 1920x1440
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance

D = Path(__file__).resolve().parent / "img"

# Arka plan: kale alttan, yuvarlak burç ve sur; bulutlu gün ışığı, modern öğe yok. Kare kırpım; renk, kontrast ve parlaklık ayarı.
a = Image.open(D / "arka_3.jpg").convert("RGB").crop((160, 15, 1080, 935))   # gök bandı azaltıldı, kule tepesine baş boşluğu (hakem 1-2)
a = ImageEnhance.Color(a).enhance(1.15)          # kaynak soluk: renderde doygunluk 0,16 ölçüldü (referans 0,19-0,27)
a = ImageEnhance.Contrast(a).enhance(1.08)
a = ImageEnhance.Brightness(a).enhance(0.84)
a.save(D / "arka.jpg", quality=92)

# Kanıt 1: bütün kale kayalık tepenin üstünde (Güzelsu). Soldaki iskele, elektrik direği ve sağ alttaki modern
# yapı kırpımın dışında; 840x635 -> 1080x816 (1,23x).
k = Image.open(D / "kanit_kale.jpg").convert("RGB").crop((690, 250, 1530, 885))
k = k.resize((1080, round(k.height * 1080 / k.width)), Image.LANCZOS)
k.save(D / "kanit_1.jpg", quality=92)

# Kanıt 2 (son kare): iç kale taçkapısının ortası: iki aslan kabartması, damla madalyon ve Farsça kitabe levhası;
# 885x669 -> 1080x816 (1,22x).
p = Image.open(D / "kanit_kapi.jpg").convert("RGB").crop((340, 525, 1225, 1194))
p = p.resize((1080, 816), Image.LANCZOS)
p.save(D / "kanit_2.jpg", quality=92)

for ad in ("arka", "kanit_1", "kanit_2"):
    x = Image.open(D / f"{ad}.jpg")
    h = np.asarray(x.convert("HSV")).astype(float)
    g = np.asarray(x.convert("L").resize((720, round(720 * x.height / x.width))), dtype=float)
    lap = (np.roll(g, 1, 0) + np.roll(g, -1, 0) + np.roll(g, 1, 1) + np.roll(g, -1, 1) - 4 * g)[2:-2, 2:-2]
    print(f"{ad}: {x.size} parlaklik {h[..., 2].mean():.0f} doygunluk {h[..., 1].mean() / 255:.2f} laplace {lap.var():.0f}")
