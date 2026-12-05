"""en-nazi-saboteur-fbi gorselleri:  python episodes/en-nazi-saboteur-fbi/gorsel.py
arka.jpg: Carol M. Highsmith, 'Interior, fifth floor lobby, Department of Justice Building' (LOC/Commons, PD): kare kirpim, renk 0.93, parlaklik ~0.93.
ev_1: (eski) -> JAG memorandumu; ev_2.jpg: George Dasch FBI vesikaligi (25 Haziran 1942, PD-USGov-FBI, 620x413 -> 1080x720, 1,74x).
ev_2.jpg: ayni dosya, JAG memorandumu 20 Ekim 1947 'Extension of Clemency to ... Burger and George John Dasch, German Saboteurs' (sayfa 40): ust bolum kirpim, 1080 genislik.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageOps, ImageFilter

H = Path(__file__).resolve().parent
IMG = H / "img"


def arka():
    im = Image.open(IMG / "arka_lobi.jpg").convert("RGB")
    w, h = im.size
    x0 = 240
    im = im.crop((x0, 0, x0 + 1440, 1442)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.93)
    im = ImageEnhance.Brightness(im).enhance(0.93)
    im.save(IMG / "arka.jpg", quality=93)
    a = np.array(im.convert("HSV")).astype(float)
    g = np.array(im.convert("L")).astype(float)
    print("arka: parlaklik %.1f doygunluk %.3f" % (g.mean(), a[..., 1].mean() / 255))


def kanit(src, box, out):
    im = Image.open(IMG / "kaynak" / src).convert("L").crop(box)
    im = ImageOps.autocontrast(im, cutoff=0.5)
    w = 1080
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).convert("RGB")
    im = im.filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    im.save(IMG / out, quality=93)
    print(out, im.size)


def mugshot():
    im = Image.open(IMG / "kaynak" / "dasch_fbi_mugshot_1942.jpg").convert("L").crop((0, 0, 608, 413))
    im = ImageOps.autocontrast(im, cutoff=0.3)
    im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 70, 2)).convert("RGB")
    im.save(IMG / "ev_2.jpg", quality=93)
    print("ev_2.jpg", im.size)


if __name__ == "__main__":
    arka()
    kanit("nara_p40_full.jpg", (330, 555, 1700, 1272), "ev_1.jpg")
    mugshot()
