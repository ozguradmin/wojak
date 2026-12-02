"""en-elser-1939 gorselleri:  python episodes/en-elser-1939/gorsel.py

ev_1.jpg: Burgerbraukeller'deki Elser yer plakasi (Iki / de.wikipedia, CC BY-SA 3.0), 960x720; sag-sol kenar ve ustteki
          kaldirim tasi seridi atilarak (15,38)-(945,720) kirpildi, 1080x793e buyutuldu (1,16x).
arka.jpg: Hofbrauhaus Festsaal kartpostali (PD), (190,150)-(690,650) kare kirpim (tavan orani azaltildi) -> 1080 (2,16x), gama 0,7 (karanlik salon aydinlatildi), renk 0,72.
ev_2.jpg: Bundesarchiv 183-E12329 (Wagner, CC BY-SA 3.0 de), 800x590 -> 1080x797 (1,35x), kirpim yok; yalniz gri ton duzeltme.
"""
from __future__ import annotations
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
K = HERE / "img" / "kaynak"
OUT = HERE / "img"


def ev1():
    im = Image.open(K / "plakett-1280.jpg").convert("RGB").crop((15, 38, 945, 720))
    im = ImageOps.autocontrast(im, cutoff=0.2)
    im = im.resize((1080, round(682 * 1080 / 930)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 35, 2))
    im.save(OUT / "ev_1.jpg", quality=95)


def ev2():
    im = Image.open(K / "kanit2-hasar-ba183-e12329-1939.jpg").convert("L")
    im = ImageOps.autocontrast(im, cutoff=0.3)
    im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 30, 2))
    im.convert("RGB").save(OUT / "ev_2.jpg", quality=95)


def arka():
    from PIL import ImageEnhance
    im = Image.open(K / "arka-plan-hofbrauhaus-festsaal-1910.jpg").convert("RGB").crop((190, 150, 690, 650))
    im = im.resize((1080, 1080), Image.LANCZOS)
    a = (np.asarray(im).astype(float) / 255) ** 0.7
    im = Image.fromarray((a * 255).astype("uint8"))
    im = ImageEnhance.Color(im).enhance(0.72)
    im.save(OUT / "arka.jpg", quality=95)


if __name__ == "__main__":
    arka()
    ev1()
    ev2()
