"""en-trinity-atmosphere-bet gorselleri:  python episodes/en-trinity-atmosphere-bet/gorsel.py
arka.jpg : 'Desert grassland looking across a basin to distant ranges, Dona Ana County, New Mexico.jpg' (Z3lvs, CC0; Jornada del Muerto
           cevresindeki cols) kare kirpim -> 1080, renk 0,70 (olay yerinin renkli esdegeri; 1945 sahasi renkli fotografi serbest degil)
ev_1.jpg : 'Trinity Test Fireball 16ms.jpg' (Berlyn Brixner / LANL, PD-USGov) 1280x863 -> 1080x728
ev_2.jpg : 'Trinitite backlight.jpg' (Weirdmeister, CC BY-SA 4.0) testin cole sapladigi yesil cam (son kare, renkli nesne yakin plani)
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


a = Image.open(IMG / "c_arka1.jpg").convert("RGB")
a = a.crop((500, 20, 1920, 1440)).resize((1080, 1080), Image.LANCZOS)
a = ImageEnhance.Color(a).enhance(0.62)
a = ImageEnhance.Brightness(a).enhance(0.90)
a.save(IMG / "arka.jpg", quality=95)
hsv = np.array(a.convert("HSV"), float)
print("arka: parlaklik %.1f doygunluk %.2f lap %.1f" % (np.array(a.convert("L")).mean(), hsv[..., 1].mean() / 255, lap(a)))

b = Image.open(IMG / "kanit_1.jpg").convert("RGB")
b.resize((1080, round(b.height * 1080 / b.width)), Image.LANCZOS).save(IMG / "ev_1.jpg", quality=95)

c = Image.open(IMG / "c_trinitite2.jpg").convert("RGB")
c = c.crop((60, 40, 1740, 1075))
c = c.resize((1080, round(c.height * 1080 / c.width)), Image.LANCZOS)
c.save(IMG / "ev_2.jpg", quality=95)
print("ev_1", Image.open(IMG / "ev_1.jpg").size, "ev_2", c.size)
