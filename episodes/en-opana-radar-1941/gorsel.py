"""en-opana-radar-1941 gorselleri:  python episodes/en-opana-radar-1941/gorsel.py

arka.jpg: Kaiwi State Scenic Shoreline 05 (Farragutful, 2018, CC BY-SA 4.0): Oahu kiyisi, yamac + okyanus, yapi/arac/insan yok; 1440x1440 kare kirpim (x 240-1680) -> 1080, renk 0,35, parlaklik 0,97.
          Opana'nin kendisi degil (renkli serbest 1941 Oahu fotografi bulunamadi; metinde yazili).
ev_1.jpg: Harold Zahl, SCR-270 radar kurulumu (Army Signal Corps, PD-USGov-Military-Army), 960x720 kirpim (y 300-1020) -> 1080x810 (1,125x).
ev_2.jpg: 'Original Radar Plot of Station OPANA' (7 Aralik 1941; NPS / Commons, PD-USGov-Military-Army), 1920 px indirmeden
          etiket seridi (60,2113)-(810,2486) kirpim -> 1080x537 (1,44x), yalniz autocontrast.
"""
from __future__ import annotations
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
K = HERE / "img" / "kaynak"
OUT = HERE / "img"


def arka():
    im = Image.open(K / "kaiwi05.jpg").convert("RGB").crop((240, 0, 1680, 1440))
    im = im.resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.35)
    im = ImageEnhance.Brightness(im).enhance(0.97)
    im.save(OUT / "arka.jpg", quality=95)


def ev1():
    im = Image.open(K / "scr270.jpg").convert("L").crop((0, 300, 960, 1020))
    im = ImageOps.autocontrast(im, cutoff=0.2)
    im = im.resize((1080, 810), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 30, 2))
    im.convert("RGB").save(OUT / "ev_1.jpg", quality=95)


def ev2():
    im = Image.open(K / "opana_plot_1920.jpg").convert("RGB").crop((60, 2113, 810, 2486))
    im = ImageOps.autocontrast(im, cutoff=0.2)
    im = im.resize((1080, round(373 * 1080 / 750)), Image.LANCZOS)
    im.save(OUT / "ev_2.jpg", quality=95)


if __name__ == "__main__":
    arka()
    ev1()
    ev2()
