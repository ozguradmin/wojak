"""en-roanoke-croatoan gorselleri:  python episodes/en-roanoke-croatoan/gorsel.py
arka.jpg  : Fort Raleigh earthworks (CC BY 4.0, Sarah Stierch) - 775px kare kirpim (alt-sol; bayrak diregi, kazik kutukleri disarida), 1080'e, renk 0.5, parlaklik 1.05
ev_1.jpg  : de Bry 1590 harita (LOC, PD) - 600x298 kirpim -> 1080x538 (1,8x; 'Croatoan' etiketi okunur)
ev_2.jpg  : Sheppard & Linton 1876 gravur "CROATOAN" - 1080 genislik, yatay kirpim, autocontrast
"""
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
I = HERE / "img"

bg = Image.open(I / "bg_fort-raleigh-earthworks-2_1920x1280.jpg").convert("RGB")
bg = bg.crop((0, 505, 775, 1280)).resize((1080, 1080), Image.LANCZOS)
bg = bg.filter(ImageFilter.GaussianBlur(1.3))
bg = ImageEnhance.Color(bg).enhance(0.5)
bg = ImageEnhance.Brightness(bg).enhance(1.08)
bg.save(I / "arka.jpg", quality=93)

m = Image.open(I / "kanit-0_map_de-bry-1590_loc-78694920_1920x1466.jpg").convert("RGB")
m = m.crop((180, 800, 780, 1098)).resize((1080, 538), Image.LANCZOS)
m = ImageOps.autocontrast(m, cutoff=1)
m = ImageEnhance.Contrast(m).enhance(1.25)
m.save(I / "ev_1.jpg", quality=93)

s = Image.open(I / "kanit-1_croatoan-sheppard-linton-1876_1920x1196.jpg").convert("RGB")
print(s.size)
import sys
box = tuple(int(v) for v in sys.argv[1:5]) if len(sys.argv) > 4 else (0, 0, 1920, 1196)
s = s.crop(box)
s = s.resize((1080, round(1080 * s.height / s.width)), Image.LANCZOS)
s = ImageOps.autocontrast(s, cutoff=0.5)
print("ev_2", s.size)
s.save(I / "ev_2.jpg", quality=93)
