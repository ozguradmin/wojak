"""assos-et-yiyen-tas: arka plan ve kanıt görselleri (kaynaklar img/kaynak_*.jpg, Wikimedia Commons).

    python episodes/assos-et-yiyen-tas/gorsel.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageOps

IMG = Path(__file__).resolve().parent / "img"


def olc(im, ad):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255
    mx, mn = a.max(-1), a.min(-1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    print(f"{ad}: {im.size} parlaklık {a.mean() * 255:.0f} doygunluk {sat.mean():.2f} üst200 {sat[:200].mean():.2f}")


def arka():
    # 'Assos 6.jpg' (Leon petrosyan, CC BY-SA 4.0): nekropol yolu ve sur; sağdaki yüksek kule (tepesinde modern tel çit) kırpımla dışarıda
    im = Image.open(IMG / "kaynak_arka_1_nekropol_yolu.jpg").convert("RGB")
    print("kaynak arka", im.size)
    x0, y0, s = KARE
    im = im.crop((x0, y0, x0 + s, y0 + s)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.1)
    im = ImageEnhance.Brightness(im).enhance(1.08)
    im.save(IMG / "arka.jpg", quality=92)
    olc(im, "arka")


def kanit_1():
    # 'Assos Nekropolis 2026-09-14 11.15.32 1789477232.jpeg' (Emirhan Sağdır, CC BY-SA 4.0): kapaklı lahit (kanıt 1;
    # tur 1'de son kareydi, takipçi MUST 2 ile Plinius sayfası son kare oldu, Athena Tapınağı karesi çıktı)
    im = Image.open(IMG / "kaynak_kanit1_lahit.jpg").convert("RGB")
    print("kaynak kanit_1", im.size)
    im = im.crop(LAHIT).resize((1080, int(round(1080 * (LAHIT[3] - LAHIT[1]) / (LAHIT[2] - LAHIT[0])))), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.85)
    im.save(IMG / "kanit_1.jpg", quality=92)
    olc(im, "kanit_1")


KARE = (0, 200, 1120)
LAHIT = (330, 330, 1650, 1130)


def kanit_2():
    # Tur 1 takipçi MUST: son kare sorunun cevabını vermeli. Bostock-Riley 1857, cilt VI, s. 357 (Kitap 36, bölüm 27),
    # Internet Archive naturalhistoryof06plin (NOT_IN_COPYRIGHT). Yalnız iki TAM satır: "dead bodies, when buried in this
    # stone, are consumed in the / course of forty days, with the sole exception of the teeth." Üst/alt boşluk sayfanın
    # kendi kâğıt tonuyla uzatılır (yedikule-kanli-kuyu/gorsel.py yöntemi); metin piksellerine dokunulmaz.
    from scipy import ndimage
    page = np.asarray(Image.open(IMG / "kaynak_plinius_bostock_s357.jpg").convert("RGB")).astype(float)
    x0, x1, y0, y1 = SAYFA
    a = page[y0:y1, x0:x1].copy()
    kaba = np.stack([ndimage.gaussian_filter(ndimage.grey_closing(a[..., k], size=(31, 31)), 12) for k in range(3)], -1)
    temiz = (a.mean(-1) > kaba.mean(-1) - 25).astype(float)
    temiz = ndimage.binary_erosion(temiz, iterations=3).astype(float)
    zemin = np.stack([ndimage.gaussian_filter(a[..., k] * temiz, 10) / np.maximum(ndimage.gaussian_filter(temiz, 10), 1e-3)
                      for k in range(3)], -1)
    gren = float(np.std((a - zemin)[temiz > 0]))
    rng = np.random.default_rng(7)

    def kagit(src):
        n = ndimage.gaussian_filter(rng.normal(0, 1, src.shape[:2]), 1.2)
        return src + (n / n.std() * gren)[..., None]

    k = 6
    w = np.linspace(0, 1, k)[:, None, None]
    a[:k] = a[:k] * w + kagit(zemin[:1].repeat(k, 0)) * (1 - w)
    a[-k:] = a[-k:] * w[::-1] + kagit(zemin[-1:].repeat(k, 0)) * (1 - w[::-1])
    olcek = 1080 / (x1 - x0)
    H = 540
    pad = round(((H / olcek) - a.shape[0]) / 2) + 4
    ust = kagit(np.repeat(zemin[:1], pad, axis=0))
    alt = kagit(np.repeat(zemin[-1:], pad, axis=0))
    tam = np.clip(np.concatenate([ust, a, alt], axis=0), 0, 255).astype(np.uint8)
    im = Image.fromarray(tam).resize((1080, round(tam.shape[0] * olcek)), Image.LANCZOS)
    im = im.crop((0, (im.height - H) // 2, 1080, (im.height - H) // 2 + H))
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im.save(IMG / "kanit_2.jpg", quality=92)
    print("kanit_2 (son kare)", im.size, "ölçek", round(olcek, 3), "gren", round(gren, 1))


SAYFA = (8, 1728, 1034, 1166)

if __name__ == "__main__":
    arka()
    kanit_1()
    kanit_2()
