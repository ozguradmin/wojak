"""en-dday-crossword-1944 gorselleri:  python episodes/en-dday-crossword-1944/gorsel.py
img/ icinde ham dosyalar (Commons; CC0 / kamu mali); burada arka plan ve kanit 1 hazirlanir. Kanit 2 (son kare) kupur.py ile uretilir.
arka.jpg : Utah Beach towards the South (Jebulon, 2015, CC0) kare kirpim 864x864 (x1056,y100, 1920 px orijinalden) -> 1080, renk x0.62, parlaklik x1.12
ev_1.jpg : 1944 NormandyLST (Robert F. Sargent, US Coast Guard, 6 Haziran 1944, PD) 1080x800 kirpim, yalniz autocontrast
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageOps

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"


def olc(im, nm):
    a = np.asarray(im.convert("RGB").resize((720, 720)), float)
    g = a.mean(-1)
    hsv = np.asarray(im.convert("HSV").resize((720, 720)), float)
    lap = np.abs(g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:])
    print(f"{nm}: parlaklik {g.mean():.0f} doygunluk {hsv[..., 1].mean() / 255:.2f} laplace_var {lap.var():.0f}")


def main():
    bg = Image.open(IMG / "bg-utah-beach-bugun.jpg").convert("RGB").crop((1056, 100, 1920, 964)).resize((1080, 1080), Image.LANCZOS)
    bg = ImageEnhance.Color(bg).enhance(0.62)
    bg = ImageEnhance.Brightness(bg).enhance(1.12)
    bg.save(IMG / "arka.jpg", quality=93)
    olc(bg, "arka")
    e = Image.open(IMG / "kanit-1-uscg-1944.jpg").convert("L")
    w, h = e.size
    ch = int(w * 800 / 1080)
    y0 = int((h - ch) * 0.35)
    e = e.crop((0, y0, w, y0 + ch))
    e = ImageOps.autocontrast(e, cutoff=0.3).resize((1080, 800), Image.LANCZOS).convert("RGB")
    e.save(IMG / "ev_1.jpg", quality=94)


if __name__ == "__main__":
    main()
