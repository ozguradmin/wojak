"""en-cromwell-posthumous gorselleri: python episodes/en-cromwell-posthumous/gorsel.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"


def arka():
    im = Image.open(IMG / "arka_aday1.jpg").convert("RGB")
    im = im.crop((720, 140, 1280, 700)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.35)
    im = ImageEnhance.Brightness(im).enhance(0.82)
    im.save(IMG / "arka.jpg", quality=93)
    a = np.asarray(im.convert("HSV")).astype(float)
    g = np.asarray(im.convert("L").resize((720, 720))).astype(float)
    lap = g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]
    print("arka: parlaklik %.0f doygunluk %.2f laplace %.1f" % (np.asarray(im.convert("L")).mean(), a[..., 1].mean() / 255, lap.var()))


def asilma():
    im = Image.open(IMG / "kanit_aday7.jpg").convert("RGB")
    im = im.crop((60, 170, 1150, 994)).resize((1080, 816), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im.save(IMG / "ev_1.jpg", quality=94)
    print("ev_1", im.size)


def plaket():
    im = Image.open(IMG / "kanit_aday1.jpg").convert("RGB")
    im = im.crop((0, 0, 821, 545))
    im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(1.5, 50, 2))
    im.save(IMG / "ev_2.jpg", quality=94)
    print("ev_2", im.size)


if __name__ == "__main__":
    arka()
    asilma()
    plaket()
