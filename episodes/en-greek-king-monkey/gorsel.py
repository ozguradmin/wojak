from __future__ import annotations
"""en-greek-king-monkey gorselleri:  python episodes/en-greek-king-monkey/gorsel.py

Kaynaklar (img/kaynak/, hepsi Commons / Internet Archive, kamu malı):
  arka_1.jpg     <- "Aspiotis 276.jpg" (Tatoi kraliyet villası, c.1915 renkli kartpostal)
  kanit_kral.jpg <- "King Alexander of Greece oval with signature.jpg" (1917)
  gazete_ham.png <- Victoria Daily Times, 26 Ekim 1920, s.3 (IA victoriadailytimes19201026, 4440x5257 tarama; depoya girmez, IA/Commons PDF sayfa 3 ~300 dpi)
Üretilen:
  arka.jpg  : 1080x1080 kare kırpım (alt yazı bandı atılır), renk 0,80 / parlaklık 0,95
  ev_1.jpg  : kral portresi 1080x760
  ev_2.jpg  : gazete manşeti 1080x816 (SON KARE)
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"
SRC = IMG / "kaynak"

# --- arka plan
a = Image.open(SRC / "arka_1.jpg").convert("RGB")          # 1920x1204
arka = a.crop((470, 32, 470 + 1062, 32 + 1062)).resize((1080, 1080), Image.LANCZOS)
arka = ImageEnhance.Color(arka).enhance(0.72)
arka = ImageEnhance.Brightness(arka).enhance(1.32)
arka.save(IMG / "arka.jpg", quality=93)

# --- kanit 1: portre (960x1267) -> 1080x760: yüz + omuz
k = Image.open(SRC / "kanit_kral.jpg").convert("RGB")
print("kral", k.size)
k = k.crop((110, 240, 850, 240 + 521)).resize((1080, 761), Image.LANCZOS)
k.save(IMG / "ev_1.jpg", quality=93)

# --- kanit 2 (SON KARE): gazete manşeti, 4440x5257 sayfa taramasından yerel çözünürlükte kırpım (x 1165-1700, y 352-756)
g = Image.open(SRC / "gazete_ham.png").convert("L")
g = g.crop((1165, 352, 1165 + 535, 352 + 404))
g = ImageOps.autocontrast(g, cutoff=1)
g = g.resize((1080, 816), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 35, 2)).convert("RGB")
g.save(IMG / "ev_2.jpg", quality=93)
print("tamam")
