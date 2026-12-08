"""en-slotin-demon-core: son iki kare icin kendi cizdigimiz, telifsiz teknik cizimler (1962 LANL fotograflari lisans supheli oldugu icin kullanilmadi).

    python episodes/en-slotin-demon-core/kanit.py   # -> img/ev_1.jpg (kurulum semasi), img/ev_2.jpg (oda yerlesim plani); 1080x760

ev_1: iki berilyum yarimkure + plutonyum cekirdek + tornavida; cizim bize ait (olgu: tornavida araligi, iki yari kabuk).
ev_2: 26 Mayis 1948 tarihli Los Alamos raporu LA-687 kapak sayfasinin YENIDEN CIZIMI (daktilo, buyuk baslik). Kurum adi, tarih, rapor no ve baslik
  gercek kapaktan birebir ("Radiation Doses in the Pajarito Accident of May 21, 1946"); gozlemci/yazar adlari yok. Gercek kapak (yuklenici
  raporu) kullanilmadi; gercek, federal belge (DOE memosu, 31.7.1981) okunaksiz oldugu icin elendi.
Font: Inter (SIL OFL). Kagit dokusu/tarama gurultusu hafif.
"""
from __future__ import annotations
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

HERE = Path(__file__).resolve().parent
OUT = HERE / "img"
SS = 2
W, H = 1080, 760
INK = (28, 30, 36)
PAPER = (243, 239, 226)
FONT_DIR = Path("/usr/share/fonts/opentype/inter")
RNG = np.random.default_rng(1946)


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size * SS)


def S(p):
    return tuple(int(round(v * SS)) for v in p)


def paper(color=PAPER):
    base = np.zeros((H * SS, W * SS, 3), np.float32)
    base[:] = color
    noise = RNG.normal(0, 3.2, (H * SS, W * SS, 1))
    fib = Image.fromarray(np.uint8(np.clip(RNG.normal(128, 40, (H * SS // 6, W * SS // 6)), 0, 255)))
    fib = np.asarray(fib.resize((W * SS, H * SS), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2)), np.float32)
    base += noise + (fib[..., None] - 128) * 0.12
    yy, xx = np.mgrid[0:H * SS, 0:W * SS]
    v = ((xx / (W * SS) - 0.5) ** 2 + (yy / (H * SS) - 0.5) ** 2) * 28
    base -= v[..., None]
    return Image.fromarray(np.uint8(np.clip(base, 0, 255)))


def finish(im, name, rot, edge=(120, 118, 112)):
    im = im.rotate(rot, resample=Image.BICUBIC, expand=False, fillcolor=edge)
    im = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.5))
    a = np.asarray(im, np.float32) + RNG.normal(0, 2.2, (H, W, 1))
    Image.fromarray(np.uint8(np.clip(a, 0, 255))).save(OUT / name, quality=93)
    print(name, im.size)


def text(d, xy, s, f, fill=INK, anchor="la"):
    d.text(S(xy), s, font=f, fill=fill, anchor=anchor)


def leader(d, a, b, w=2):
    d.line([S(a), S(b)], fill=INK, width=w * SS)
    x, y = b
    d.ellipse([S((x - 4, y - 4)), S((x + 4, y + 4))], fill=INK)


def hatch(im, mask, spacing=9, angle=45, width=1, color=(70, 72, 80)):
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    big = im.width + im.height
    t = math.tan(math.radians(angle))
    k = -im.height
    while k < big:
        d.line([(k, im.height), (k + im.height / t, 0)], fill=color + (255,), width=width * SS)
        k += spacing * SS
    layer.putalpha(ImageChops.multiply(layer.getchannel("A"), mask))
    im.paste(layer, (0, 0), layer)


def ring_mask(c, r_out, r_in, upper):
    m = Image.new("L", (W * SS, H * SS), 0)
    d = ImageDraw.Draw(m)
    cx, cy = c
    d.ellipse([S((cx - r_out, cy - r_out)), S((cx + r_out, cy + r_out))], fill=255)
    d.ellipse([S((cx - r_in, cy - r_in)), S((cx + r_in, cy + r_in))], fill=0)
    h = Image.new("L", m.size, 0)
    dh = ImageDraw.Draw(h)
    if upper:
        dh.rectangle([0, 0, W * SS, S((0, cy))[1]], fill=255)
    else:
        dh.rectangle([0, S((0, cy))[1], W * SS, H * SS], fill=255)
    return ImageChops.multiply(m, h)


def schematic():
    im = paper((247, 248, 250))
    d = ImageDraw.Draw(im)
    for gx_ in range(0, W, 30):
        d.line([S((gx_, 0)), S((gx_, H))], fill=(222, 229, 238), width=SS)
    for gy_ in range(0, H, 30):
        d.line([S((0, gy_)), S((W, gy_))], fill=(222, 229, 238), width=SS)
    fT = font("Inter-SemiBold.otf", 40)
    fL = font("Inter-SemiBold.otf", 38)
    fS = font("Inter-Regular.otf", 24)
    text(d, (60, 36), "FIG. 1  The experiment", fT)
    text(d, (60, 90), "Simplified schematic, not to scale", fS, fill=(80, 82, 88))
    d.line([S((60, 128)), S((1020, 128))], fill=INK, width=2 * SS)

    C = (580, 450)          # alt yarimkure ve cekirdek merkezi
    gap = 20
    C2 = (C[0], C[1] - gap) # ust kabuk merkezi (kaldirilmis)
    R_out, R_in, R_core = 205, 100, 94

    # alt kabuk
    lm = ring_mask(C, R_out, R_in, upper=False)
    layer = Image.new("RGBA", im.size, (206, 208, 212, 255)); layer.putalpha(lm); im.paste(layer, (0, 0), layer)
    hatch(im, lm, spacing=10, angle=45)
    # ust kabuk
    um = ring_mask(C2, R_out, R_in, upper=True)
    layer = Image.new("RGBA", im.size, (214, 216, 220, 255)); layer.putalpha(um); im.paste(layer, (0, 0), layer)
    hatch(im, um, spacing=10, angle=135)
    d = ImageDraw.Draw(im)
    # konturlar
    for (c, upper) in [(C, False), (C2, True)]:
        for r in (R_out, R_in):
            box = [S((c[0] - r, c[1] - r)), S((c[0] + r, c[1] + r))]
            d.arc(box, 180 if upper else 0, 360 if upper else 180, fill=INK, width=3 * SS)
    # kabuk kenarlari (halka yan duvarlari)
    for (c, sgn) in [(C, 1), (C2, -1)]:
        for sx in (-1, 1):
            x0 = c[0] + sx * R_in; x1 = c[0] + sx * R_out
            d.line([S((x0, c[1])), S((x1, c[1]))], fill=INK, width=3 * SS)
    # cekirdek (kesit icinde gorunur)
    d.ellipse([S((C[0] - R_core, C[1] - R_core)), S((C[0] + R_core, C[1] + R_core))], fill=(120, 124, 134), outline=INK, width=3 * SS)
    cm = Image.new("L", im.size, 0); ImageDraw.Draw(cm).ellipse([S((C[0] - R_core, C[1] - R_core)), S((C[0] + R_core, C[1] + R_core))], fill=255)
    hatch(im, cm, spacing=7, angle=60, color=(40, 42, 50))
    d = ImageDraw.Draw(im)
    d.ellipse([S((C[0] - R_core, C[1] - R_core)), S((C[0] + R_core, C[1] + R_core))], outline=INK, width=3 * SS)
    # ust kabugun alt kenari cekirdek ustunde kalir: cekirdegin ustundeki bosluk
    # destek
    d.polygon([S((C[0] - 70, C[1] + R_out - 2)), S((C[0] + 70, C[1] + R_out - 2)), S((C[0] + 95, C[1] + R_out + 46)), S((C[0] - 95, C[1] + R_out + 46))], fill=(224, 222, 212), outline=INK)
    d.line([S((C[0] - 70, C[1] + R_out - 2)), S((C[0] - 95, C[1] + R_out + 46)), S((C[0] + 95, C[1] + R_out + 46)), S((C[0] + 70, C[1] + R_out - 2))], fill=INK, width=3 * SS)
    d.line([S((C[0] - 120, C[1] + R_out + 46)), S((C[0] + 120, C[1] + R_out + 46))], fill=INK, width=4 * SS)

    # tornavida: bicak aralikta, sapi solda yukarida
    tip = (C[0] - R_out + 70, C[1] - gap / 2)             # bicak ucu aralikta (kabuk icine 70 px girer)
    ux, uy = -math.cos(math.radians(16)), -math.sin(math.radians(16))   # uctan sapa dogru
    L_blade, L_handle = 175, 135
    base_blade = (tip[0] + ux * L_blade, tip[1] + uy * L_blade)
    nx, ny = -uy, ux
    def off(p, k): return (p[0] + nx * k, p[1] + ny * k)
    end_handle = (base_blade[0] + ux * L_handle, base_blade[1] + uy * L_handle)
    d.polygon([S(off(tip, -4)), S(off(tip, 4)), S(off(base_blade, 4)), S(off(base_blade, -4))], fill=(160, 164, 172), outline=INK)
    d.polygon([S(off(base_blade, -15)), S(off(base_blade, 15)), S(off(end_handle, 21)), S(off(end_handle, -21))], fill=(196, 74, 60))
    d.line([S(off(base_blade, -15)), S(off(end_handle, -21)), S(off(end_handle, 21)), S(off(base_blade, 15)), S(off(base_blade, -15))], fill=INK, width=3 * SS)
    d.line([S(off(tip, -4)), S(off(base_blade, -4))], fill=INK, width=2 * SS)
    d.line([S(off(tip, 4)), S(off(base_blade, 4))], fill=INK, width=2 * SS)

    # olcu isareti: aralik
    gx = C[0] - R_out - 36
    d.line([S((gx, C[1] - gap)), S((gx, C[1]))], fill=INK, width=2 * SS)
    d.line([S((gx - 8, C[1] - gap)), S((gx + 8, C[1] - gap))], fill=INK, width=2 * SS)
    d.line([S((gx - 8, C[1])), S((gx + 8, C[1]))], fill=INK, width=2 * SS)

    # etiketler (3 adet, buyuk)
    text(d, (60, 160), "Beryllium shells", fL)
    leader(d, (180, 212), (C[0] - 150, C[1] - gap - 120))
    text(d, (700, 160), "Plutonium core", fL)
    leader(d, (820, 212), (C[0] + 40, C[1] - 38))
    text(d, (60, 640), "Screwdriver", fL)
    leader(d, (150, 628), (end_handle[0] + 28, end_handle[1] + 26))
    return im


def titlepage():
    """ev_2: LA-687 kapak sayfasinin daktilo yeniden cizimi (metin gercek kapaktan), tarama gorunumu."""
    im = paper((240, 238, 232))
    d = ImageDraw.Draw(im)
    mono = "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"
    monob = "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"
    f1 = ImageFont.truetype(mono, 34 * SS)
    f2 = ImageFont.truetype(mono, 30 * SS)
    ft = ImageFont.truetype(monob, 64 * SS)

    def typed(x, y, txt, f, anchor="l", jitter=1.3):
        line_ink = int(RNG.integers(30, 52))   # satir basina murekkep yogunlugu
        """daktilo: harf harf, hafif taban cizgisi ve murekkep farki"""
        adv = f.getlength("M")
        total = adv * len(txt)
        x0 = x * SS - (total / 2 if anchor == "m" else (total if anchor == "r" else 0))
        for i, ch in enumerate(txt):
            if ch == " ":
                continue
            dy = RNG.normal(0, jitter) * SS * 0.5
            dx = RNG.normal(0, 0.6) * SS * 0.5
            g = int(np.clip(line_ink + RNG.integers(-10, 11) + (40 if RNG.random() < 0.02 else 0), 14, 120))
            d.text((x0 + i * adv + dx, y * SS + dy), ch, font=f, fill=(g, g - 2, g + 2))

    typed(W // 2, 50, "LOS ALAMOS SCIENTIFIC LABORATORY", f1, "m")
    typed(W // 2, 96, "of the", f2, "m")
    typed(W // 2, 136, "UNIVERSITY OF CALIFORNIA", f1, "m")
    typed(70, 212, "May 26, 1948", f1)
    typed(W - 70, 212, "LA-687", f1, "r")
    typed(W // 2, 262, "This document consists of 55 pages", f2, "m")
    for i, line in enumerate(["RADIATION DOSES IN THE", "PAJARITO ACCIDENT", "OF MAY 21, 1946"]):
        typed(W // 2, 322 + i * 90, line, ft, "m", jitter=1.8)
    # lastik damgalar (gercek kapaktaki ifadeler)
    st = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    fs = ImageFont.truetype(monob, 44 * SS)
    ink2 = (40, 44, 64, 215)
    sd.rectangle([S((60, 628)), S((440, 690))], outline=ink2, width=5 * SS)
    sd.text(S((250, 637)), "UNCLASSIFIED", font=fs, fill=ink2, anchor="ma")
    sd.rectangle([S((560, 612)), S((1020, 674))], outline=(40, 40, 50, 215), width=5 * SS)
    sd.text(S((790, 621)), "PUBLICLY RELEASABLE", font=ImageFont.truetype(monob, 36 * SS), fill=(40, 40, 50, 215), anchor="ma")
    st1 = st.crop((0, 0, S((500, 0))[0], im.size[1])).rotate(-4, resample=Image.BICUBIC, center=S((250, 660)))
    st2 = st.crop((S((500, 0))[0], 0, im.size[0], im.size[1])).rotate(3, resample=Image.BICUBIC, center=S((290, 640)))
    st = Image.new("RGBA", im.size, (0, 0, 0, 0))
    st.alpha_composite(st1, (0, 0)); st.alpha_composite(st2, (S((500, 0))[0], 0))
    na = np.array(st).astype(np.float32)
    na[..., 3] *= (RNG.random(na.shape[:2]) > 0.22)   # eksik murekkep benekleri
    st = Image.fromarray(np.uint8(na))
    im = im.convert("RGBA"); im.alpha_composite(st); im = im.convert("RGB")
    # katlanma izi + toz benekleri + kenar golgesi (tarama)
    a_ = np.asarray(im, np.float32)
    yy = np.arange(H * SS)[:, None, None]
    fold = np.exp(-((yy - 395 * SS) / (3.0 * SS)) ** 2) * 30 - np.exp(-((yy - 404 * SS) / (3.5 * SS)) ** 2) * 10
    a_ = a_ - fold
    for _ in range(140):
        px, py = int(RNG.integers(0, W * SS)), int(RNG.integers(0, H * SS))
        r = int(RNG.integers(1, 3)) * SS
        a_[max(0, py - r):py + r, max(0, px - r):px + r] -= RNG.integers(25, 70)
    xx = np.arange(W * SS)[None, :, None]
    edge = np.exp(-(xx / (30.0 * SS))) * 34 + np.exp(-((W * SS - xx) / (30.0 * SS))) * 26
    yy2 = np.arange(H * SS)[:, None, None]
    edge = edge + np.exp(-(yy2 / (24.0 * SS))) * 22 + np.exp(-((H * SS - yy2) / (24.0 * SS))) * 22
    a_ = a_ - edge
    a_ = a_ * np.array([1.0, 0.985, 0.94], np.float32)   # kenarlarda hafif sararma
    im = Image.fromarray(np.uint8(np.clip(a_, 0, 255)))
    return im.filter(ImageFilter.GaussianBlur(0.7 * SS / 2))


if __name__ == "__main__":
    finish(schematic(), "ev_1.jpg", 0.6)
    finish(titlepage(), "ev_2.jpg", -1.3, edge=(34, 34, 36))
