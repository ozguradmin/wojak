"""en-nyt-flying-machine-1903 gorselleri: python episodes/en-nyt-flying-machine-1903/gorsel.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"


def arka():
    im = Image.open(IMG / "bg-detroit-0597.jpg").convert("RGB")
    im = im.crop((150, 8, 1106, 964)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.95)
    im = ImageEnhance.Brightness(im).enhance(0.84)
    im.save(IMG / "arka.jpg", quality=93)
    a = np.asarray(im.convert("HSV")).astype(float)
    g = np.asarray(im.convert("L").resize((720, 720))).astype(float)
    lap = g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]
    print("arka: parlaklik %.0f doygunluk %.2f laplace %.1f" % (np.asarray(im.convert("L")).mean(), a[..., 1].mean() / 255, lap.var()))


def nyt():
    im = Image.open(IMG / "nyt-1903-10-09-flying-machines.jpg").convert("RGB")
    import cv2
    a = np.asarray(im).copy()
    # iki dikey tarama cizgisi (x ~225-239 ve ~280-291): yalniz koyu cekirdek, cv2.inpaint (Telea) ile onarilir
    mask = np.zeros(a.shape[:2], np.uint8)
    mask[:, 225:240] = 255
    mask[:, 280:292] = 255
    a = cv2.inpaint(a, mask, 3, cv2.INPAINT_TELEA).astype(float)
    im = Image.fromarray(a.astype("uint8"))
    im = im.crop((0, 0, 812, 421)).resize((1080, 560), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(1.6, 70, 2))
    im = ImageOps.autocontrast(im, cutoff=0.3)
    im.save(IMG / "ev_1.jpg", quality=94)
    print("ev_1", im.size)


def ucus():
    im = Image.open(IMG / "wright-first-flight-1903-12-17.jpg").convert("RGB")
    im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS)
    im.save(IMG / "ev_2.jpg", quality=94)
    print("ev_2", im.size)


if __name__ == "__main__":
    arka()
    nyt()
    ucus()
