"""en-norwegian-rocket-1995 gorselleri:  python episodes/en-norwegian-rocket-1995/gorsel.py
arka.jpg : Moscow 05-2012 Kremlin 22 (A.Savin, CC BY-SA 3.0): kare kirpim, renk 1.15, parlaklik 0.95.
ev_1.jpg : Yeltsin Presidential Address (N.E. Malysheva, CC BY 4.0): Yeltsin kursude, kirpim 1080 genislik.
ev_2.jpg : NASA Black Brant XII KiNet-X launch (NASA Wallops, PD): roket + alev kirpimi (son kare).
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"


def fit_w(im, w=1080):
    return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)


def metrics(im):
    hsv = np.array(im.convert("HSV")).astype(float)
    g = np.array(im.convert("L").resize((720, 720)))
    lap = (g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]).var()
    return round(float(np.array(im.convert("L")).mean()), 1), round(float(hsv[..., 1].mean() / 255), 3), round(float(lap), 1)


def arka(x0=40, y0=0, side=808, color=1.15, bright=0.95):
    im = Image.open(IMG / "arka-kremlin-2012.jpg").convert("RGB")
    im = im.crop((x0, y0, x0 + side, y0 + side)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(color)
    im = ImageEnhance.Brightness(im).enhance(bright)
    return im


def ev1(box=(0, 250, 880, 848)):
    im = Image.open(IMG / "kanit-yeltsin-1995-address.jpg").convert("RGB").crop(box)
    return fit_w(im)


def ev2(box=(0, 700, 1280, 1667)):
    im = Image.open(IMG / "kanit-black-brant-xii-kinetx.jpg").convert("RGB").crop(box)
    return fit_w(im)


if __name__ == "__main__":
    a = arka(); a.save(IMG / "arka.jpg", quality=93); print("arka", metrics(a))
    for n, f in (("ev_1", ev1), ("ev_2", ev2)):
        im = f(); im.save(IMG / f"{n}.jpg", quality=93); print(n, im.size)
