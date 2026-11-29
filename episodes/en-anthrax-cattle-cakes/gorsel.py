from __future__ import annotations
"""en-anthrax-cattle-cakes gorselleri:  python episodes/en-anthrax-cattle-cakes/gorsel.py

Kaynaklar (img/kaynak/):
  gruinard.jpg <- Commons "Gruinard Island.jpg", Kevin Walsh, CC BY 2.0 (1920 px)
  linseed.jpg  <- Commons "Linseed Meal. Wellcome L0010302.jpg", Wellcome Collection, CC BY 4.0
Uretilen:
  arka.jpg : 1233x1233 kare kirpim (ada ortada) -> 1080, renk 0,70 / parlaklik 0,93, hafif blur (blur yaml'da).
  gr1981.jpg   <- Commons "Gruinard Island - 1981 - geograph.org.uk - 2252447.jpg", Helmut Zozmann, CC BY-SA 2.0
Uretilen:
  arka.jpg : 1233x1233 kare kirpim (ada ortada) -> 1080, renk 0,70 / parlaklik 0,93, hafif blur (blur yaml'da).
  ev_1.jpg : linseed kirpimi 1080x700.
  ev_2.jpg : 1981 ada fotografi kirpimi 1080x639 (son kare).
"""
import random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"
SRC = IMG / "kaynak"
FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
random.seed(7)
np.random.seed(7)

# --- arka plan
g = Image.open(SRC / "gruinard.jpg").convert("RGB")
arka = g.crop((330, 0, 330 + 1233, 1233)).resize((1080, 1080), Image.LANCZOS)
arka = ImageEnhance.Color(arka).enhance(0.70)
arka = ImageEnhance.Brightness(arka).enhance(0.93)
arka.save(IMG / "arka.jpg", quality=93)

# --- kanit 1: linseed
l = Image.open(SRC / "linseed.jpg").convert("RGB")
# 1280x1084: ustten el/kolu kirp, 1280x960 pencere (y 60-1020)
l = l.crop((0, 110, 1280, 940)).resize((1080, 700), Image.LANCZOS)
l.save(IMG / "ev_1.jpg", quality=93)

# --- kanit 2 (SON KARE): Gruinard Adasi, Agustos 1981 (Commons "Gruinard Island - 1981 - geograph.org.uk - 2252447.jpg",
# Helmut Zozmann, CC BY-SA 2.0): adanin karantinadaki hali; yalniz kirpim + 1080 genislik, renk dokunulmaz.
r = Image.open(SRC / "gr1981.jpg").convert("RGB")      # 1280x853 (indirilen)
r = r.crop((0, 70, 1280, 70 + 757)).resize((1080, 639), Image.LANCZOS)
r.save(IMG / "ev_2.jpg", quality=93)
print("tamam")
