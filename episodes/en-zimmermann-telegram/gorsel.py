"""en-zimmermann-telegram gorselleri:  python episodes/en-zimmermann-telegram/gorsel.py
arka.jpg : 'Berlin Unter den Linden um 1900' (LoC Photochrom, kamu mali) kare kirpim -> 1080, renk x1.8 (soluk photochrom), parlaklik ayarli
ev_1.jpg : NARA 'Zimmermann Telegram as Received by the German Ambassador to Mexico' ust yarisi, 1920x960 -> 1080x540
ev_2.jpg : New York Times 4 Mart 1917 ilk sayfa (Internet Archive, kamu mali) manset sol parcasi + 'ZIMMERMANN DEFENDS ACT' sutunu (son kare)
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


a = Image.open(IMG / "arka_src.jpg").convert("RGB")
a = a.crop((330, 240, 330 + 1133, 240 + 1133)).resize((1080, 1080), Image.LANCZOS)
a = ImageEnhance.Color(a).enhance(1.8)
a = ImageEnhance.Brightness(a).enhance(0.8)
a.save(IMG / "arka.jpg", quality=95)
hsv = np.array(a.convert("HSV"), float)
print("arka: parlaklik %.1f doygunluk %.2f lap %.1f" % (np.array(a.convert("L")).mean(), hsv[..., 1].mean() / 255, lap(a)))

n = Image.open(IMG / "kanit-telegram-nara-302025.jpg").convert("RGB")
e1 = n.crop((0, 10, 1920, 10 + 960)).resize((1080, 540), Image.LANCZOS)
e1.save(IMG / "ev_1.jpg", quality=95)

t = Image.open(IMG / "kanit_nyt_0304_src.jpg").convert("RGB")
e2 = t.crop((85, 525, 85 + 1345, 525 + 697)).resize((1080, 560), Image.LANCZOS)
e2.save(IMG / "ev_2.jpg", quality=95)
print(e1.size, e2.size)
