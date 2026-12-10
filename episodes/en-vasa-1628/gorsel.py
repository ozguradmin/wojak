"""en-vasa-1628 gorselleri:  python episodes/en-vasa-1628/gorsel.py
arka.jpg   : Vasa dumen/rampa bolumu (arka_3), orijinal gemi ici; saga dogru 830x830 kirpim -> 1080, renk 0.8, parlaklik ayarli
ev_1.jpg   : kic aynalik kraliyet arması (kanit_2) kirpim 1280x967 -> 1080x816
ev_2.jpg   : Vasa yan gorunum (kanit_1) kirpim 1130x853 -> 1080x815 (son kare)
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"

def lap(im):
    g = np.array(im.convert("L").resize((720, 720)), float)
    l = g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]
    return l.var()

a = Image.open(IMG / "arka_3_vasa_merdiven.jpg").convert("RGB").crop((560, 840, 1280, 1560))
a = a.resize((1080, 1080), Image.LANCZOS)
a = ImageEnhance.Color(a).enhance(0.7)
a = ImageEnhance.Brightness(a).enhance(1.5)
a.save(IMG / "arka.jpg", quality=95)
arr = np.array(a.convert("HSV"), float)
print("arka: parlaklik %.1f doygunluk %.2f lap %.1f" % (np.array(a.convert("L")).mean(), arr[..., 1].mean() / 255, lap(a)))

e1 = Image.open(IMG / "kanit_2_kic_aynalik.jpg").convert("RGB").crop((0, 480, 1280, 1447)).resize((1080, 816), Image.LANCZOS)
e1.save(IMG / "ev_1.jpg", quality=95)
e2 = Image.open(IMG / "kanit_1_vasa_tam_gorunum.jpg").convert("RGB").crop((150, 0, 1280, 853)).resize((1080, 815), Image.LANCZOS)
e2.save(IMG / "ev_2.jpg", quality=95)
print(e1.size, e2.size)
