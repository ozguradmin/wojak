"""en-ney-iron-cage-1815 gorselleri: python episodes/en-ney-iron-cage-1815/gorsel.py
arka.jpg <- fontainebleau-cour-des-adieux-lccn.jpg (PD): kare kirpim (cerceve ve alt yazi disarida) -> 1080, renk x0.80, parlaklik x0.82
ev_1.jpg <- ney-portre-gerard-1805.jpg (PD): ust kisim kirpimi (yuz + uniforma), 1080x816
ev_2.jpg <- ney-proclamation-1815.jpg (PD): bildirinin baslik ve ilk satirlari (cerceve disarida), 1080x816, autocontrast
"""
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps, ImageFilter

IMG = Path(__file__).resolve().parent / "img"

a = Image.open(IMG / "fontainebleau-cour-des-adieux-lccn.jpg").convert("RGB")
a = a.crop((200, 25, 1055, 880)).resize((1080, 1080), Image.LANCZOS)
a = ImageEnhance.Color(a).enhance(0.80)
a = ImageEnhance.Brightness(a).enhance(0.82)
a.save(IMG / "arka.jpg", quality=93)

b = Image.open(IMG / "ney-portre-gerard-1805.jpg").convert("RGB")
h = round(b.width * 816 / 1080)
b = b.crop((0, 60, b.width, 60 + h)).resize((1080, 816), Image.LANCZOS)
b.save(IMG / "ev_1.jpg", quality=93)

c = Image.open(IMG / "ney-proclamation-1815.jpg").convert("RGB")
x0, x1 = 131, 839
h = round((x1 - x0) * 816 / 1080)
y0 = 160
c = c.crop((x0, y0, x1, y0 + h)).resize((1080, 816), Image.LANCZOS)
c = ImageOps.autocontrast(c, cutoff=0.3)
c.save(IMG / "ev_2.jpg", quality=93)
