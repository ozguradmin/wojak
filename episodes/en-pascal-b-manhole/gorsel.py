"""en-pascal-b-manhole gorselleri:  python episodes/en-pascal-b-manhole/gorsel.py

Kaynaklar (hepsi kamu malı; Commons ham sayfada {{PD-USGov}} dogrulandi):
- arka.jpg   : Commons "North end of Yucca Flat.jpg" (NNSA/NSO N-1048), 940x746 -> kare kirpim, renk/blur
- ev_2.jpg   : Commons "Nevada Test Site craters.jpg" (NNSA/NSO NF-474), 1280 genislik indirme -> 1080x800 kirpim
- ev_1.jpg   : DOE/NV-209 Rev. 16 (2015) "United States Nuclear Tests July 1945 through September 1992", s. 8 (PDF s. 32);
               https://nnss.gov/wp-content/uploads/2023/08/DOE_NV-209_Rev16.pdf  -> 400 dpi, Test+Date sutunlari, 1080x549
"""
from __future__ import annotations
import subprocess
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"
SRC = IMG / "kaynak"


def arka() -> None:
    im = Image.open(SRC / "north_end_yucca_flat.jpg").convert("RGB")
    w, h = im.size
    s = 680
    x0 = 130
    y0 = 66
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((1080, 1080), Image.LANCZOS)
    im.save(IMG / "arka.jpg", quality=93)


def ev2() -> None:
    im = Image.open(SRC / "nevada_test_site_craters.jpg").convert("RGB")
    w, h = im.size
    ch = round(w * 800 / 1080)
    y0 = h - ch
    im = im.crop((0, y0, w, h)).resize((1080, 800), Image.LANCZOS)
    im.save(IMG / "ev_2.jpg", quality=93)


def ev1() -> None:
    pdf = SRC / "DOE_NV-209_Rev16.pdf"
    out = SRC / "nv209_p32"
    subprocess.run(["pdftoppm", "-r", "400", "-f", "32", "-l", "32", "-png", "-singlefile",
                    "-x", "640", "-y", "3300", "-W", "1260", "-H", "632", str(pdf), str(out)], check=True)
    im = Image.open(str(out) + ".png").convert("RGB").resize((1080, 542), Image.LANCZOS)
    im.save(IMG / "ev_1.jpg", quality=95)


if __name__ == "__main__":
    arka()
    ev2()
    ev1()
