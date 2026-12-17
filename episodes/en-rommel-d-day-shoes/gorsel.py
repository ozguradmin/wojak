"""en-rommel-d-day-shoes gorselleri:  python episodes/en-rommel-d-day-shoes/gorsel.py
arka.jpg  : La Roche-Guyon bahce/mey bahcesi (Philippe Ales, 2017, CC BY-SA 4.0) kare kirpim -> 1080, renk 0.85, parlaklik 0.93
arka2.jpg : Villa Lindenhof, Herrlingen (Wald-Burger8, 2015, CC BY-SA 3.0) ust bolum kare kirpim (arabalar ve lamba disarida) -> 1080, renk 0.85, parlaklik 0.93
ev_1.jpg  : Bundesarchiv 101I-298-1780-27 (Scheck, 1944, CC BY-SA 3.0 de) 800x511 -> 1080x690
ev_2.jpg  : 'Into the Jaws of Death' (Robert F. Sargent, USCG, 6.6.1944, kamu malı) kirpim -> 1080x675
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"


def olc(im, nm):
    a = np.asarray(im.convert("RGB").resize((720, 720)), float)
    g = a.mean(-1)
    hsv = np.asarray(im.convert("HSV").resize((720, 720)), float)
    lap = np.abs(g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:])
    print(f"{nm}: parlaklik {g.mean():.0f} doygunluk {hsv[..., 1].mean() / 255:.2f} laplace_var {lap.var():.0f}")


def bg(src, box, out, color=0.85, bright=0.93):
    im = Image.open(IMG / src).convert("RGB").crop(box).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(color)
    im = ImageEnhance.Brightness(im).enhance(bright)
    im.save(IMG / out, quality=93)
    olc(im, out)


def main():
    bg("arka_2.jpg", (560, 150, 1560, 1150), "arka.jpg", color=0.55)
    bg("arka_1.jpg", (660, 0, 1660, 1000), "arka2.jpg")
    e1 = Image.open(IMG / "kanit_1.jpg").convert("RGB").resize((1080, 690), Image.LANCZOS)
    e1.save(IMG / "ev_1.jpg", quality=94)
    e2 = Image.open(IMG / "kanit_2.jpg").convert("RGB").crop((0, 300, 1920, 1500)).resize((1080, 675), Image.LANCZOS)
    e2.save(IMG / "ev_2.jpg", quality=94)


if __name__ == "__main__":
    main()
