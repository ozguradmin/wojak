"""Karadeniz deli bal karakterleri (episodes/karadeniz-deli-bal/chars/uret.py).

Kaynaklar (kaynak/ altında, wojakland, kanal standardı; filigran yok, tam boyda bakıldı; ikisi de düz renkli çizim):
  wl_no_helm_roman_soldier_wojak.png  wojakland "No Helm Roman Soldier Wojak" (951x1254): miğfersiz, sakallı Romalı
                                      asker, turuncu tunik -> A (solda, balı bulan asker). Dosya sola bakar.
  lib_5_Craig_10531.png               HF clayshoaf/Wojaks "Roman Soldier Craig" (5_Craig/10531, 680x696): kırmızı sorguçlu
                                      miğfer, düz beyaz yüz -> B (sağda, uyaran yüzbaşı). Dosya sağa bakar.
Çıktılar: asker_sakin.png, asker_sok.png (ters köşe: aynı kutu, yüz varyantı; el kitabı §10 tarifi), yuzbasi_sakin.png.
Görsel hakem tur 1 (MUST): yüzler küçüktü (~140 px), iki çizim ailesi karışıktı -> miğfersiz düz asker, çeneden kesim.
"""
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).parent
K = HERE / "kaynak"
AX, AY = 40, 0          # asker kırpımının sol üst köşesi (özgün koordinat)
TEN = None              # ten rengi kaynaktan örneklenir (alın ortası)


def asker():
    im = Image.open(K / "wl_no_helm_roman_soldier_wojak.png").convert("RGBA")
    return im.crop((AX, AY, 700, 770))   # baş + sakal + tunik yakası; yüz büyük kalsın


def sok(im):
    """Sakin yüz -> şok: iri yuvarlak göz + küçük bebek, iç ucu kalkık kalın kaş, alında mavi çizgiler,
    sakalın içinde 'O' ağız, yüzün önünde (solda) 3 ter damlası."""
    P = lambda x, y: (x - AX, y - AY)
    d = ImageDraw.Draw(im)
    S = (0, 0, 0, 255)
    B = (255, 255, 255, 255)
    TEN = im.getpixel(P(300, 222))
    # kaş + göz bandını ten rengiyle kapat (yüz konturu x~120, saç x~450 dışarıda kalır)
    d.rectangle((*P(146, 236), *P(446, 376)), fill=TEN)
    # iri yuvarlak gözler, küçük bebek (dosya sola bakar: bebek hafif solda)
    for cx, cy, r in [(194, 334, 31), (372, 332, 31)]:
        d.ellipse((*P(cx - r, cy - r), *P(cx + r, cy + r)), fill=B, outline=S, width=8)
        d.ellipse((*P(cx - 11 - 8, cy - 8), *P(cx - 11 + 8, cy + 8)), fill=S)
    # iç ucu kalkık kalın kaşlar
    d.line([P(156, 290), P(196, 276), P(238, 258)], fill=S, width=14, joint="curve")
    d.line([P(330, 258), P(380, 276), P(436, 290)], fill=S, width=14, joint="curve")
    # alında 5 düzensiz mavi çizgi
    for i, x in enumerate([232, 256, 282, 306, 330]):
        y0 = 204 + (i % 2) * 6
        d.line([P(x, y0), P(x + 5, y0 + 9), P(x - 3, y0 + 19), P(x + 4, y0 + 29)], fill=(60, 120, 225, 255), width=5)
    # sakalın içinde 'O' ağız (bıyık altı)
    d.ellipse((*P(268, 506), *P(332, 586)), fill=(70, 30, 30, 255), outline=S, width=8)
    # ter damlaları: yüzün önünde (sol), konturun ~25 px dışında
    for cx, cy in [(84, 268), (70, 314), (84, 360)]:
        x0, y0 = P(cx, cy)
        r = 11
        d.ellipse((x0 - r, y0 - r * 0.4, x0 + r, y0 + r * 1.6), fill=(120, 180, 235, 255), outline=S, width=3)
        d.polygon([(x0 - r * 0.85, y0 + r * 0.2), (x0, y0 - r * 1.5), (x0 + r * 0.85, y0 + r * 0.2)], fill=(120, 180, 235, 255))
    return im


def yuzbasi():
    """Craig yüzbaşı: askerle aynı düz aileye getir (görsel hakem tur 2 SHOULD): miğfer/zırh grisi ve sorguç kırmızısı
    tek tona indirilir (gradyan yok), kontur ~2x kalınlaşır, yüzdeki uzun burun-yanak kıvrımları silinir."""
    import numpy as np
    from PIL import ImageFilter
    im = Image.open(K / "lib_5_Craig_10531.png").convert("RGBA").crop((0, 0, 680, 672))
    a = np.array(im).astype(np.int16)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    gri = (abs(r - g) < 14) & (abs(g - b) < 14) & (r > 110) & (r < 225) & (al > 0)
    a[gri, 0], a[gri, 1], a[gri, 2] = 178, 180, 184
    kirmizi = (r > 140) & (g < 90) & (b < 90) & (al > 0)
    a[kirmizi, 0], a[kirmizi, 1], a[kirmizi, 2] = 200, 40, 34
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    # yüzün içindeki uzun kıvrımlar (burun kökünden yanağa, ağız çevresi): beyazla; göz, burun ucu, ağız kalır
    d = ImageDraw.Draw(im)
    for kutu in [(398, 392, 432, 470), (300, 440, 338, 520), (436, 482, 470, 540), (382, 356, 420, 372)]:
        d.rectangle(kutu, fill=(255, 255, 255, 255))
    # kontur kalınlaştır: koyu pikselleri 1 px genişlet
    koyu = Image.fromarray((((np.array(im)[..., :3].max(-1) < 70) & (np.array(im)[..., 3] > 0)) * 255).astype(np.uint8))
    koyu = koyu.filter(ImageFilter.MaxFilter(3))
    siyah = Image.new("RGBA", im.size, (0, 0, 0, 255))
    im.paste(siyah, (0, 0), koyu)
    return im


if __name__ == "__main__":
    a = asker()
    a.save(HERE / "asker_sakin.png")
    sok(a.copy()).save(HERE / "asker_sok.png")
    yuzbasi().save(HERE / "yuzbasi_sakin.png")
    print("tamam")
