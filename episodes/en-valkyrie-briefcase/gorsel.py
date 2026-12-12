"""en-valkyrie-briefcase gorselleri:  python episodes/en-valkyrie-briefcase/gorsel.py
arka.jpg : 'Wolfsschanze bunker.jpg' (Przemek Pietrak, CC BY-SA 3.0) kare kirpim -> 1080, renk/parlaklik ayarli
ev_1.jpg : 'Bundesarchiv Bild 146-1972-025-10, Hitler-Attentat, 20. Juli 1944' (CC BY-SA 3.0 de) 787x534 -> 1080x733 (x1.37)
ev_2.jpg : '20 July plot Wolfsschanze conference.svg' (Sandstorm de, CC BY-SA 4.0) oda plani, kirpim -> 1080 genislik (son kare)
"""
from pathlib import Path
import sys
import numpy as np
from PIL import Image, ImageEnhance

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"
X0 = int(sys.argv[1]) if len(sys.argv) > 1 else 380


def lap(im):
    g = np.array(im.convert("L").resize((720, 720)), float)
    l = g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]
    return l.var()


a = Image.open(IMG / "arka_src.jpg").convert("RGB")
a = a.crop((X0, 0, X0 + 1080, 1080)).resize((1080, 1080), Image.LANCZOS)
a = ImageEnhance.Color(a).enhance(0.75)
a = ImageEnhance.Brightness(a).enhance(1.06)
a.save(IMG / "arka.jpg", quality=95)
hsv = np.array(a.convert("HSV"), float)
print("arka: parlaklik %.1f doygunluk %.2f lap %.1f" % (np.array(a.convert("L")).mean(), hsv[..., 1].mean() / 255, lap(a)))

b = Image.open(IMG / "kanit_2_yedek_787px.jpg").convert("RGB")
e1 = b.resize((1080, round(534 * 1080 / 787)), Image.LANCZOS)
e1.save(IMG / "ev_1.jpg", quality=95)

s = Image.open(IMG / "svg_big.png").convert("RGBA")
bg = Image.new("RGBA", s.size, (255, 255, 255, 255))
bg.alpha_composite(s)
s = bg.convert("RGB")
from PIL import ImageDraw
cream = s.getpixel((3 * 700, 3 * 480))
d = ImageDraw.Draw(s)
for cx, cy in [(231, 109), (314, 116), (373, 105), (255, 157), (418, 167), (466, 164), (530, 163), (579, 141), (635, 165), (752, 105), (812, 197), (215, 242), (230, 291), (280, 329), (330, 344), (395, 293), (770, 345), (572, 375), (655, 366)]:
    r = 24 * 3
    d.ellipse([cx * 3 - r, cy * 3 - r, cx * 3 + r, cy * 3 + r], fill=cream)
e2 = s.crop((420 * 3, 175 * 3, 745 * 3, 385 * 3)).resize((1080, 698), Image.LANCZOS)
e2.save(IMG / "ev_2.jpg", quality=95)
print(e1.size, e2.size)
