"""en-nobel-hitler gorselleri:  python episodes/en-nobel-hitler/gorsel.py
img/arka.jpg  : Hoetorget Stockholm 1937 (Lundh, PD) kare kirpim, renk/parlaklik
img/ev_1.jpg  : MunichAgreement.jpg (Heston, 30.9.1938, PD) 1080 genislik
img/ev_2.jpg  : yeniden uretilmis arsiv kaydi (son kare). Soz birebir: nobelprize.org aday arsivi, 1939 9-1 'Comments' alani.
"""
from __future__ import annotations
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"
rng = np.random.default_rng(1939)


def arka():
    im = Image.open(IMG / "arka-plan-stockholm-hoetorget-1937.jpg").convert("RGB")
    w, h = im.size
    s = h
    x0 = 60
    im = im.crop((x0, 0, x0 + s, s)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.12)
    im = ImageEnhance.Brightness(im).enhance(0.95)
    im.save(IMG / "arka.jpg", quality=93)


def ev1():
    im = Image.open(IMG / "kanit-munih-1920.jpg").convert("L")
    im = im.crop((590, 300, 1610, 300 + 654))   # Chamberlain ve kagit, sik kirpim
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS).convert("RGB")
    im.save(IMG / "ev_1.jpg", quality=93)
    return im.size


def paper(w, h):
    base = np.zeros((h, w, 3), float)
    base[:] = (238, 228, 203)
    yy, xx = np.mgrid[0:h, 0:w]
    vig = 1 - 0.20 * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / 2
    n1 = rng.normal(0, 3.2, (h, w))
    n2 = np.array(Image.fromarray(rng.normal(128, 40, (h // 14, w // 14)).clip(0, 255).astype("uint8")).resize((w, h), Image.BICUBIC)).astype(float)
    n2 = (n2 - 128) / 40 * 1.6
    img = base * vig[..., None] + (n1 + n2)[..., None]
    return Image.fromarray(img.clip(0, 255).astype("uint8"))


def ev2():
    import textwrap
    W, H = 1080, 800
    im = paper(W, H)
    d = ImageDraw.Draw(im)
    mono = "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"
    monob = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"
    f_head = ImageFont.truetype(mono, 40)
    f_big = ImageFont.truetype(monob, 62)
    f_com = ImageFont.truetype(monob, 54)
    ink = (36, 32, 28)
    d.rectangle([20, 20, W - 20, H - 20], outline=(176, 160, 128), width=3)
    d.text((48, 40), "PEACE 1939   NO. 9-1", font=f_head, fill=(110, 92, 74))
    d.line([(20, 108), (W - 20, 108)], fill=(170, 60, 55), width=3)
    d.text((48, 124), "Nominee: Adolf Hitler", font=f_big, fill=ink)
    quote = ("The nomination was withdrawn 1 February 1939 by nominator E.G.C. Brandt, an anti-fascist "
             "member of the Swedish parliament who never intended his submission to be taken seriously.")
    y = 224
    for ln in ["The nomination was withdrawn", "1 February 1939 by nominator", "E.G.C. Brandt, an anti-fascist", "member of the Swedish", "parliament who never intended", "his submission to be taken", "seriously."]:
        d.text((48, y), ln, font=f_com, fill=ink)
        y += 66
    # tarama dokusu: hafif blur, toz, kenar golgesi, buruşuk izi
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    a = np.array(im).astype(float)
    yy, xx = np.mgrid[0:H, 0:W]
    edge = np.minimum(np.minimum(xx, W - 1 - xx), np.minimum(yy, H - 1 - yy)).astype(float)
    a *= (0.80 + 0.20 * np.clip(edge / 70, 0, 1))[..., None]
    fold = np.exp(-((yy - 468) ** 2) / 8.0)
    a *= (1 - 0.05 * fold)[..., None]
    dust = (rng.random((H, W)) > 0.99985)
    dust = ndi_dilate(dust)
    a[dust] *= 0.75
    a += rng.normal(0, 3.0, a.shape)
    out = Image.fromarray(a.clip(0, 255).astype("uint8"))
    out = out.rotate(0.35, resample=Image.BICUBIC, fillcolor=(120, 108, 90))
    out.save(IMG / "ev_2.jpg", quality=92)

def ndi_dilate(m):
    from scipy import ndimage as ndi
    return ndi.binary_dilation(m, iterations=1)


if __name__ == "__main__":
    arka()
    print("ev_1", ev1())
    ev2()
