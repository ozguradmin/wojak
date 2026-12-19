"""en-blood-crown-jewels-1671 gorselleri: python episodes/en-blood-crown-jewels-1671/gorsel.py
arka.jpg  <- kaynak_white-tower-cc0.jpg (CC0): kare kirpim 960x960 -> 1080, renk x0.60, parlaklik x0.80 (blur render'da)
ev_1.jpg  <- kaynak_briggs-boyama.jpg (PD): 1080 genislik, 816 yukseklige kirpim
ev_2.jpg  <- kaynak_charles-ii-lely.jpg (PD): ust kisim kirpimi (yuz + zirh), 1080x816
"""
from pathlib import Path
from PIL import Image, ImageEnhance

IMG = Path(__file__).resolve().parent / "img"

a = Image.open(IMG / "kaynak_white-tower-cc0.jpg").convert("RGB")
a = a.crop((170, 140, 1130, 1100)).resize((1080, 1080), Image.LANCZOS)
a = ImageEnhance.Color(a).enhance(0.60)
a = ImageEnhance.Brightness(a).enhance(0.80)
a.save(IMG / "arka.jpg", quality=93)

b = Image.open(IMG / "kaynak_briggs-boyama.jpg").convert("RGB")
b = b.resize((1080, round(b.height * 1080 / b.width)), Image.LANCZOS)
top = (b.height - 816) // 2
ImageEnhance.Brightness(b.crop((0, top, 1080, top + 816))).enhance(1.25).save(IMG / "ev_1.jpg", quality=93)

c = Image.open(IMG / "kaynak_charles-ii-lely.jpg").convert("RGB")
h = round(c.width * 816 / 1080)
c = c.crop((0, 60, c.width, 60 + h)).resize((1080, 816), Image.LANCZOS)
c.save(IMG / "ev_2.jpg", quality=93)
