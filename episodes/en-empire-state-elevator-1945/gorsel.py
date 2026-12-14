"""en-empire-state-elevator-1945 gorselleri:  python episodes/en-empire-state-elevator-1945/gorsel.py
arka.jpg : Commons 'Empire State Building lobby 20240521' (CC BY 4.0) kare kirpim 1280 -> 1080, renk x0,7, parlaklik ayarli
ev_1.jpg : INP 'Empire State Building on fire 1945' kule ucu + duman, 1400x1050 kirpim -> 1080x810
ev_2.jpg : Carol M. Highsmith 'Empire State Building elevators 01' (2018, kamu mali) asansor kapilari, 1080x810 kirpim (son kare)
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"


def lap(im):
    g = np.array(im.convert("L").resize((720, 720)), float)
    l = g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]
    return l.var()


a = Image.open(IMG / "bg_lobby_2024.jpg").convert("RGB")
BOX = (0, 120, 1280, 120 + 1280)
a = a.crop(BOX).resize((1080, 1080), Image.LANCZOS)
a = ImageEnhance.Color(a).enhance(0.7)
a = ImageEnhance.Brightness(a).enhance(1.0)
a.save(IMG / "arka.jpg", quality=95)
hsv = np.array(a.convert("HSV"), float)
print("arka: parlaklik %.1f doygunluk %.2f lap %.1f" % (np.array(a.convert("L")).mean(), hsv[..., 1].mean() / 255, lap(a)))

f = Image.open(IMG / "kaynak_fire_1945_inp.jpg").convert("RGB")
f = f.crop((340, 40, 1740, 40 + 1050)).resize((1080, 810), Image.LANCZOS)
f.save(IMG / "ev_1.jpg", quality=95)

e = Image.open(IMG / "kaynak_elevators_highsmith.jpg").convert("RGB")
e = e.crop((380, 120, 380 + 1080, 120 + 810))
ImageEnhance.Brightness(e).enhance(1.3).save(IMG / "ev_2.jpg", quality=95)
print("ok")
