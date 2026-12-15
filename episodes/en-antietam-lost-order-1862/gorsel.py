"""en-antietam-lost-order-1862 gorselleri:  python episodes/en-antietam-lost-order-1862/gorsel.py
img/ icinde ham dosyalar (Commons/LoC, kamu malı ya da CC BY-SA); burada arka plan ve iki kanit hazirlanir.
arka.jpg  : Dunker Church (Chris Light, 2006, CC BY-SA 4.0) kare kirpim 930x930 (1920 px orijinalden) -> 1080, renk 1.4, mavi kanal x0.96 (cok soluk gun isigi), parlaklik 0.82
ev_1.jpg  : SO 191 kopyasi, McClellan Papers sayfa 76 (LoC), ust kisim (son tam satirdan once) kirpim (sol tarama bandi atildi) -> 1080x809, yalniz autocontrast
ev_2.jpg  : Lee portresi (Vannerson, 1864, LoC/Commons), 1080x816 kirpim
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageOps, ImageFilter

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"


def olc(im: Image.Image, nm: str):
    a = np.asarray(im.convert("RGB").resize((720, 720)), float)
    g = a.mean(-1)
    hsv = np.asarray(im.convert("HSV").resize((720, 720)), float)
    lap = np.abs(g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:])
    print(f"{nm}: parlaklik {g.mean():.0f} doygunluk {hsv[..., 1].mean() / 255:.2f} laplace_var {lap.var():.0f}")


def main():
    bg = Image.open(IMG / "bg-dunker-church.jpg").convert("RGB").crop((375, 0, 1305, 930)).resize((1080, 1080), Image.LANCZOS)
    bg = ImageEnhance.Color(bg).enhance(1.4)
    bg = ImageEnhance.Brightness(bg).enhance(0.82)
    r_, g_, b_ = bg.split()
    bg = Image.merge("RGB", (r_, g_, b_.point(lambda v: int(v * 0.96))))
    bg.save(IMG / "arka.jpg", quality=93)
    olc(bg, "arka")

    p = Image.open(IMG / "kanit-so191-p76.jpg").convert("L")
    p = p.crop((120, 135, 1200, 944))
    p = ImageOps.autocontrast(p, cutoff=0.5).resize((1080, 809), Image.LANCZOS).convert("RGB")
    p = p.crop((0, 0, 1080, 809))
    p.save(IMG / "ev_1.jpg", quality=94)

    L = Image.open(IMG / "kanit-lee-1864.jpg").convert("RGB")
    L = L.crop((0, 40, 1280, 40 + 960)).resize((1080, 810), Image.LANCZOS)
    L.save(IMG / "ev_2.jpg", quality=94)


if __name__ == "__main__":
    main()
