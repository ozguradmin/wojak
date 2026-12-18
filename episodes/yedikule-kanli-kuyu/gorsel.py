"""Yedikule Kanlı Kuyu görselleri (kaynaklar img/kaynak_*.jpg; lisanslar episode.yaml sources'ta).

arka.jpg   : 'Yedikule Fortress, September 2025 19' (Richard Nevell, CC BY-SA 4.0). Sağdaki müze logolu demir kapı
             kırpımla atılır (kare x 0-1210); renk ve parlaklık STIL hedefine (parlaklık ~120, doygunluk <= 0,27).
kanit_1.jpg: 'La Porte Dorée du Château des Sept Tours' (Hermann Barth 1913, kamu malı). Alttaki el yazısı başlık,
             Sébah & Joaillier imzası ve kitap alt yazısı kırpılır; 1080 genişlik.
kanit_2.jpg: C. B. Elliott, Travels in the Three Great Empires..., cilt I, Londra 1838, s. 376 (Internet Archive
             travelsinthreegr01elliiala, kamu malı). Son üç satırın sıkı kırpımı (ayrıntı kanit_2() içinde).
Çalıştır: python episodes/yedikule-kanli-kuyu/gorsel.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageOps

I = Path(__file__).parent / "img"


def olc(im):
    a = np.asarray(im.convert("RGB").resize((720, 720))).astype(float)
    hsv = np.asarray(im.convert("RGB").resize((720, 720)).convert("HSV")).astype(float)
    g = np.asarray(im.convert("L").resize((720, 720))).astype(float)
    lap = (g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]).var()
    return round(a.mean(), 1), round(hsv[..., 1].mean() / 255, 3), round(lap, 1)


def arka():
    im = Image.open(I / "kaynak_zindan.jpg").convert("RGB")
    im = im.crop((0, 0, 1210, 1210)).resize((1080, 1080), Image.LANCZOS)
    # tur 1 görsel SHOULD: 1,22 parlaklık taşları mavimsi-beyaza patlatıyordu (%6,9); gama ile orta tonlar açılır,
    # parlak bölgeler bastırılır
    a = np.asarray(im).astype(float) / 255.0
    a = a ** 0.85
    a = np.where(a > 0.82, 0.82 + (a - 0.82) * 0.5, a)
    im = Image.fromarray((a * 255).clip(0, 255).astype(np.uint8))
    im = ImageEnhance.Color(im).enhance(0.9)
    im.save(I / "arka.jpg", quality=92)
    print("arka", im.size, "parlaklık, doygunluk, laplace:", olc(im))


def kanit_1():
    im = Image.open(I / "kaynak_porte_doree.jpg").convert("RGB")
    im = im.crop((38, 100, 1243, 880))
    im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
    im.save(I / "kanit_1.jpg", quality=92)
    print("kanit_1", im.size)


def kanit_2():
    # Tur 1 MUST: 9 satır/36 kelime telefonda okunmuyordu. Tur 2 MUST: kısmi satır kırpımı belge düzenlenmiş gibi
    # duruyordu. Şimdi paragrafın İKİ TAM son satırı: "cent, perhaps as often as the guilty, were / cast alive to
    # meet a lingering death." (14 kelime, ikisi de sol kenardan). Yalnız son satırın sağındaki boş alana arka
    # sayfadan sızan silik yazı kâğıtla kapatılır; üst ve alt boşluk kâğıtla uzatılır (nesnesiz kenar, el kitabı §9).
    # Kâğıt = sayfanın kendi zemin tonu (mürekkep dışı piksellerden kestirilen yerel zemin + aynı gren).
    # Metin piksellerine dokunulmaz; yalnız autocontrast.
    from scipy import ndimage
    page = np.asarray(Image.open(I / "kaynak_elliott_s376.jpg").convert("RGB")).astype(float)
    x0, x1, y0, y1 = 255, 1645, 1843, 2016
    a = page[y0:y1, x0:x1].copy()
    kaba = np.stack([ndimage.gaussian_filter(ndimage.grey_closing(a[..., k], size=(31, 31)), 12) for k in range(3)], -1)
    temiz = (a.mean(-1) > kaba.mean(-1) - 25).astype(float)      # mürekkep dışı pikseller
    temiz = ndimage.binary_erosion(temiz, iterations=3).astype(float)
    zemin = np.stack([ndimage.gaussian_filter(a[..., k] * temiz, 10) / np.maximum(ndimage.gaussian_filter(temiz, 10), 1e-3)
                      for k in range(3)], -1)                    # yerel ortalama kâğıt tonu
    fark = (a - zemin)[temiz > 0]
    gren = float(np.std(fark))
    rng = np.random.default_rng(7)

    def kagit(shape_src):
        n = ndimage.gaussian_filter(rng.normal(0, 1, shape_src.shape[:2]), 1.2)
        n = n / n.std() * gren
        return shape_src + n[..., None]

    for ya, yb, xa, xb in [(1935, 2016, 1310, 1625)]:   # yalnız son satırın sağındaki boş alana sızan silik yazı
        sl = (slice(ya - y0, yb - y0), slice(xa - x0, xb - x0))
        a[sl] = kagit(zemin[sl])
    k = 10                                              # kırpım sınırını yumuşat (ilk/son 10 satır, mürekkepsiz)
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
    im.save(I / "kanit_2.jpg", quality=92)
    print("kanit_2", im.size, "ölçek", round(olcek, 3), "gren", round(gren, 1))


if __name__ == "__main__":
    arka()
    kanit_1()
    kanit_2()
