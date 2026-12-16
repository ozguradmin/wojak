"""en-dday-crossword-1944: son kare icin gercekci 1940'lar basili bulmaca sayfasi kupuru (kendi tasarimimiz).

    python episodes/en-dday-crossword-1944/kupur.py     # -> img/kanit_2_kupur.jpg (1080x800, tam genislik tarama gorunumu)

Gobeklitepe/emu-war kupurunun kagit/murekkep yontemi. Gercek olan TEK sey ipucu: 17 across, 2 Mayis 1944, "One of the U.S." (4),
cevap UTAH (Wikipedia 'D-Day Daily Telegraph crossword security alarm' Telegraph'a atifla; War History Online; Veterans Breakfast Club).
Izgara bir canlandirmadir (gercek bulmacanin kareleri bilinmiyor): yalniz UTAH dolu, oteki kareler bos; diger ipuclari bulanik
okunmaz satirlar. Yayin logosu/adi/duzeni taklit edilmez; sayfa ustunde basili "CROSSWORD" ve tarih; kareye etiket yok.
Fontlar SIL OFL (karun-hazinesi-bros/fonts): Source Serif 4.
"""
from __future__ import annotations
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "episodes" / "gobeklitepe-mezar-tasi"))
import kupur as K  # noqa: E402

K.RNG = np.random.default_rng(1944)
RNG = K.RNG
OUT = HERE / "img" / "kanit_2_kupur.jpg"
SS = 2
PW, PH = 1080, 800

COLS, ROWS, CELL = 7, 8, 68
GX, GY = 44, 92
# 1 = kara kare. UTAH 4. satirda (indeks 3), sutun 1-4; solu ve sagi kara.
BLACK = [
    "0001000",
    "0101010",
    "0100010",
    "1000010",
    "0101000",
    "0001010",
    "1100010",
    "0000100",
]


def serif(boy, agirlik=420, opsz=12):
    return K.font("SourceSerif4-opsz-wght.ttf", boy, agirlik, opsz)


def okunmaz(w, h, satir=23, boy=17, bulanik=2.4, yogunluk=0.8):
    """Bulanik, okunmaz satirlar (rastgele Ingilizce harfler; gercek metin degil)."""
    f = ImageFont.truetype(str(K.FONTS / "SourceSerif4-opsz-wght.ttf"), boy * SS)
    f.set_variation_by_axes([420, 10])
    m = Image.new("L", (w * SS, h * SS), 0)
    d = ImageDraw.Draw(m)
    harf = "eeeeeetttaaaooiinnsshhrrdllcuummwfggypbvk"
    y = 0
    while y + satir < h:
        x = 0
        while x < w - 10:
            kel = "".join(RNG.choice(list(harf), int(RNG.integers(2, 9))))
            tw = d.textlength(kel, font=f) / SS
            if x + tw > w:
                break
            d.text((x * SS, y * SS), kel, font=f, fill=255)
            x += tw + boy * 0.33
        y += satir
    m = m.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(bulanik))
    return m.point(lambda v: int(min(255, v * 1.6) * yogunluk))


def sayfa():
    p = K.kagit(PW, PH)
    pa = np.asarray(p).astype(np.float32) * np.array([0.97, 0.95, 0.88])
    p = Image.fromarray(np.clip(pa, 0, 255).astype(np.uint8))
    m = Image.new("L", (PW * SS, PH * SS), 0)
    d = ImageDraw.Draw(m)
    k = lambda v: int(v * SS)
    fh = K.font("SourceSerif4-opsz-wght.ttf", 20, 700, 14)
    d.text((k(40), k(46)), "CROSSWORD", font=fh, fill=255, anchor="ls")
    d.text((k(PW - 40), k(46)), "2 MAY 1944", font=fh, fill=255, anchor="rs")
    d.rectangle([k(40), k(56), k(PW - 40), k(58)], fill=255)
    d.rectangle([k(40), k(62), k(PW - 40), k(63)], fill=255)
    num = serif(17, 600, 10)
    harf = K.font("SourceSerif4-opsz-wght.ttf", 44, 700, 40)
    for r in range(ROWS + 1):
        d.line([k(GX), k(GY + r * CELL), k(GX + COLS * CELL), k(GY + r * CELL)], fill=255, width=k(2))
    for c in range(COLS + 1):
        d.line([k(GX + c * CELL), k(GY), k(GX + c * CELL), k(GY + ROWS * CELL)], fill=255, width=k(2))
    # Izgara buyuk bir bulmacanin parcasi: UTAH sozcugu 17 numarali, oncekiler 11-16, sonrakiler 18...
    nums = {}
    n = 11
    for r in range(ROWS):
        for c in range(COLS):
            if BLACK[r][c] == "1":
                continue
            if (r, c) == (3, 1):
                nums[(r, c)] = "17"
                n = 18
                continue
            ac = (c == 0 or BLACK[r][c - 1] == "1") and c + 1 < COLS and BLACK[r][c + 1] == "0"
            ya = (r == 0 or BLACK[r - 1][c] == "1") and r + 1 < ROWS and BLACK[r + 1][c] == "0"
            if ac or ya:
                nums[(r, c)] = str(n)
                n += 1
    for (r, c), s in nums.items():
        d.text((k(GX + c * CELL + 4), k(GY + r * CELL + 2)), s, font=serif(14, 600, 10), fill=255)
    for i, ch in enumerate("UTAH"):
        c = 1 + i
        d.text((k(GX + c * CELL + CELL * 0.56), k(GY + 3 * CELL + CELL * 0.84)), ch, font=harf, fill=255, anchor="ms")
    x0 = GX + COLS * CELL + 48
    fb = K.font("SourceSerif4-opsz-wght.ttf", 30, 800, 30)
    d.text((k(x0), k(116)), "ACROSS", font=fb, fill=255, anchor="ls")
    clue = K.font("SourceSerif4-opsz-wght.ttf", 40, 700, 36)
    d.text((k(x0), k(340)), "17  One of the U.S. (4)", font=clue, fill=255, anchor="ls")
    m = m.resize((PW, PH), Image.LANCZOS)
    sag_w = PW - 40 - x0
    big = Image.new("L", (PW, PH), 0)
    big.paste(okunmaz(sag_w, 165), (int(x0), 132))
    big.paste(okunmaz(sag_w, 330), (int(x0), 380))
    m = ImageChops.lighter(m, big).filter(ImageFilter.GaussianBlur(0.55))
    ink = K.murekkep(m)
    lay = Image.new("RGB", (PW, PH), (32, 31, 29))
    out = Image.composite(lay, p, ink)
    dd = ImageDraw.Draw(out)
    for r in range(ROWS):
        for c in range(COLS):
            if BLACK[r][c] == "1":
                x_, y_ = GX + c * CELL, GY + r * CELL
                dd.rectangle([x_, y_, x_ + CELL, y_ + CELL], fill=(30, 29, 27))
    return out


def main():
    p = sayfa()
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
    kivrim = 1.04 - 0.04 * (xx / PW) - 0.05 * (yy / PH)
    pa = np.asarray(p).astype(np.float32) * kivrim[..., None]
    pa += RNG.normal(0, 3.0, pa.shape[:2])[..., None]
    pa = (pa - 128) * 1.08 + 128
    z = Image.fromarray(np.clip(pa, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.45))
    z.save(OUT, quality=92)
    print("->", OUT.relative_to(ROOT), z.size)


if __name__ == "__main__":
    main()
