"""oludeniz-kaptan-efsanesi karakterleri (episodes/oludeniz-kaptan-efsanesi/chars/uret.py).

    python episodes/oludeniz-kaptan-efsanesi/chars/uret.py

Kaynaklar (kaynak/ altında; kanal standardı, filigran/imza yok, tam boyda bakıldı; ikisi de düz renkli çizim):
  wl_breton_fisherman_wojak.png   wojakland "Breton Fisherman Wojak" (442x494): kırmızı yün bere, sarı gömlek -> A (solda):
                                  genç oğul. Gri saç ve kırçıl sakal koyu kahveye boyanır (genç görünsün); telaşlı yüz:
                                  iç ucu kalkık kaşlar + açık ağız (tur 1 SHOULD: kanca yüzü üzgün/nötrdü; Peasant Wojak
                                  üçüncü kez kullanılıyordu). 3x LANCZOS.
  wl_medieval_peasant_2_wojak.png wojakland "Medieval Peasant 2 Wojak" (658x708): deri başlık, kır sakal, kırmızı yelek
                                  -> B (sağda): yaşlı kaptan, baba. Ters köşe: aynı kutu, yüz varyantı (el kitabı §10).
İkisi de dosyada sağa bakar (burun ve göz bebekleri sağda). LANCZOS + UnsharpMask(2,60,2), koyu çizgiler tam siyah.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
K = HERE / "kaynak"
S = 2
SIYAH = (0, 0, 0, 255)
BEYAZ = (255, 255, 255, 255)
MAVI = (70, 150, 235, 255)
MAVI_KOYU = (25, 80, 170, 255)
PAD = 70   # kaptanın yüzünün önüne (sağa) ter damlaları için tuval genişletmesi (kaynak px)


def p(*xy):
    return tuple(int(round(v * S)) for v in xy)


def buyut(im, s=S):
    im = im.resize((im.width * s, im.height * s), Image.LANCZOS)
    rgb = im.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    a = np.array(rgb).astype(int)
    al = np.array(im)[..., 3]
    lum = a.mean(axis=2)
    a[(lum < 70) & (np.ptp(a, axis=2) < 25) & (al > 0)] = 0   # yalnız gri-siyah çizgiler (kahverengi gömlek kalsın)
    return Image.fromarray(np.dstack([a, al]).clip(0, 255).astype(np.uint8), "RGBA")


def kaptan_kaynak():
    im = Image.open(K / "wl_medieval_peasant_2_wojak.png").convert("RGBA")
    t = Image.new("RGBA", (im.width + PAD, im.height), (0, 0, 0, 0))
    t.paste(im, (0, 0))
    return t


def sok(im):
    """Sakin -> şok: iri yuvarlak göz + küçük bebek (sağa), iç ucu kalkık kalın kaş, alında mavi çizgiler,
    sakalın içinde 'O' ağız, yüzün önünde (sağda) konturun ~25 px dışında 3 damla."""
    d = ImageDraw.Draw(im)
    W = int(4.5 * S)
    # eski kaşlar/gözler: ten (beyaz) ile kapat
    d.rectangle(p(298, 214, 586, 338), fill=BEYAZ)
    # eski ağız çizgisi: koyu pikselleri 24 px aşağıdaki sakal dokusuyla değiştir (düz gri yama görünmesin)
    a = np.array(im)
    acik = a[540 * S, 450 * S].copy()          # sakalın açık grisi (düz renk)
    for x in range(378 * S, 528 * S):
        for y in range(486 * S, 518 * S):
            if not 115 <= a[y, x, :3].mean() <= 160:   # koyu gri sakal lekeleri kalır, çizgi ve hale açık griye
                a[y, x] = acik
    im.paste(Image.fromarray(a), (0, 0))
    d = ImageDraw.Draw(im)
    # iç ucu kalkık kalın kaşlar (iç uçlar ortada, yukarıda)
    d.line([p(306, 262), p(350, 248), p(398, 224)], fill=SIYAH, width=int(7 * S), joint="curve")
    d.line([p(494, 224), p(538, 240), p(580, 254)], fill=SIYAH, width=int(7 * S), joint="curve")
    # iri yuvarlak gözler, küçük bebekler sağa (dosyanın baktığı yön)
    for cx, cy, r in [(356, 300, 34), (538, 302, 31)]:
        d.ellipse(p(cx - r, cy - r, cx + r, cy + r), fill=BEYAZ, outline=SIYAH, width=W)
        d.ellipse(p(cx + 10 - 8, cy - 8, cx + 10 + 8, cy + 8), fill=SIYAH)
    # sakalın içinde 'O' ağız
    d.ellipse(p(432, 466, 488, 536), fill=(70, 30, 30, 255), outline=SIYAH, width=W)
    d.ellipse(p(442, 506, 478, 530), fill=(190, 80, 90, 255))
    # alında 5 düzensiz mavi çizgi
    for i, x in enumerate([372, 404, 436, 468, 500]):
        y0 = 160 + (i % 2) * 8
        d.line([p(x, y0), p(x + 5, y0 + 10), p(x - 4, y0 + 21), p(x + 4, y0 + 34)], fill=MAVI, width=int(4 * S))
    # ter damlaları: yüzün önünde (sağ), konturun dışında
    for cx, cy, s in [(640, 236, 10), (652, 284, 9), (640, 330, 8)]:
        cx, cy, s = cx * S, cy * S, s * S
        d.polygon([(cx, cy - 2.2 * s), (cx - s, cy), (cx + s, cy)], fill=MAVI)
        d.ellipse((cx - s, cy - s, cx + s, cy + s), fill=MAVI, outline=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx - s, cy - 2)], fill=MAVI_KOYU, width=4)
        d.line([(cx, cy - 2.2 * s), (cx + s, cy - 2)], fill=MAVI_KOYU, width=4)
    return im


def ogul(agiz_acik=True):
    """Breton balıkçı -> genç oğul, telaşlı yüz (koordinatlar 442 px kaynakta). agiz_acik=False: S3 için kapalı ağız
    (tur 2 SHOULD). Bere kırmızısı ve gömlek sarısı matlaştırılır (tur 2 SHOULD: kaptanın paletinden kopuyordu)."""
    im = Image.open(K / "wl_breton_fisherman_wojak.png").convert("RGBA")
    a = np.array(im).astype(int)
    rgb, al = a[..., :3], a[..., 3]
    renkli = (np.ptp(rgb, axis=-1) > 60) & (al > 0)          # bere ve gömlek (doygun bölgeler)
    gri_ton = rgb.mean(-1, keepdims=True)
    rgb[renkli] = (rgb * 0.62 + gri_ton * 0.38)[renkli]
    if agiz_acik:
        # eski ağız çizgisi ve kenar yumuşatması -> beyaz (boyamadan önce; şerit dar, sakal noktası az)
        blok = rgb[266:283, 238:314]
        blok[(blok.mean(-1) < 225) & (np.ptp(blok, axis=-1) < 30)] = 255
    lum = rgb.mean(-1)
    gri = (np.ptp(rgb, axis=-1) < 18) & (lum > 85) & (lum < 222) & (al > 0)
    t = ((lum - 85) / (222 - 85))[..., None]          # koyu gri -> koyu kahve, açık gri (kırçıl) -> orta kahve
    kahve = (np.array([62, 40, 24]) * (1 - t) + np.array([128, 92, 62]) * t)
    rgb[gri] = kahve[gri]
    im = Image.fromarray(np.dstack([rgb, al]).clip(0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    if agiz_acik:
        d.ellipse((260, 260, 296, 294), fill=(70, 30, 30, 255), outline=SIYAH, width=3)
        d.ellipse((267, 279, 289, 292), fill=(190, 80, 90, 255))
    # iç ucu kalkık kaşlar (iç uçlar ortada, yukarıda)
    d.line([(206, 172), (228, 166), (252, 158)], fill=SIYAH, width=5, joint="curve")
    d.line([(288, 158), (306, 163), (322, 170)], fill=SIYAH, width=5, joint="curve")
    return buyut(im, 3)


if __name__ == "__main__":
    ogul().save(HERE / "ogul_telasli.png")
    ogul(agiz_acik=False).save(HERE / "ogul_yalvaran.png")
    k = buyut(kaptan_kaynak())
    k.save(HERE / "kaptan_sakin.png")
    sok(k.copy()).save(HERE / "kaptan_sok.png")
    for f in ("ogul_telasli.png", "ogul_yalvaran.png", "kaptan_sakin.png", "kaptan_sok.png"):
        print(f, Image.open(HERE / f).size)
