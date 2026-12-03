"""konya-mevlana-sanduka: son kare için telifsiz, gerçekçi 2003 gazete kupürü (kendi tasarımımız).

    python episodes/konya-mevlana-sanduka/kupur.py      # -> img/kanit_2.jpg (1080x800)

Kaynak (birincil): Hürriyet, 9 Mayıs 2003, DHA haberi (https://www.hurriyet.com.tr/gundem/mevlana-muzesinde-sanduka-tartismasi-145502):
  başlık "Mevlana Müzesi'nde sanduka tartışması"; spot (ilk iki cümle, birebir) "Mevlana Müzesi Müdürü Dr. Erdoğan Erol’un
  yazdığı ‘Mevlana gelince babası ayağa kalktı mı?’ adlı kitap tartışma yarattı."; künye "KONYA, (DHA)".
  Aynı DHA haberi Milliyet ve Radikal'de 8 Mayıs 2003 (araştırma: /tmp/arastirma/olgular.md).
- Hürriyet'in logosu, adı taşıyan başlığı, yazı karakteri ve sayfa düzeni taklit edilmedi; yayının adı yalnız alttaki
  "Kaynak:" satırında. Haberin özgün fotoğrafı kullanılmadı: kupürdeki renkli fotoğraf Commons'tan
  'Konya Mevlana Museum 078.jpg' (Dosseman, 2018, CC BY-SA 4.0), CMYK raster ile basılmış gibi.
- Komşu sütunlar rastgele harflerden, telefonda okunamayacak kadar küçük ve yumuşak; okunabilir uydurma metin yok.
- Görünüm (ankara-ulus-ucak-1963'ün fotoğrafsız kurşun dizgi kupüründen farklı): 2000'ler ofset gazete kâğıdı
  (beyaza yakın, 23 yılda hafif sararmış), sola yaslı geniş grotesk manşet, renkli raster fotoğraf, serif spot,
  tek dikey katlama, makas kesimi kenar, 0,9 derece eğik.
- Yardımcı işlevler episodes/ankara-ulus-ucak-1963/kupur.py'den içe aktarılır (fontlar: karun-hazinesi-bros/fonts,
  SIL OFL: Libre Franklin, Source Serif 4).
"""
from __future__ import annotations

import importlib.util
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
_spec = importlib.util.spec_from_file_location("k63", ROOT / "episodes" / "ankara-ulus-ucak-1963" / "kupur.py")
k63 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(k63)

FONTS = ROOT / "episodes" / "karun-hazinesi-bros" / "fonts"
OUT = HERE / "img" / "kanit_2.jpg"
FOTO = HERE / "img" / "kanit_sanduka.jpg"          # Konya Mevlana Museum 078 (1920x1221)
RNG = np.random.default_rng(2003)
k63.RNG = RNG

W, H = 1080, 800
PW, PH = 1010, 706
SS = 2
MANSET = ["Mevlana Müzesi’nde", "sanduka tartışması"]
SPOT = ("Mevlana Müzesi Müdürü Dr. Erdoğan Erol’un yazdığı ‘Mevlana gelince babası ayağa kalktı mı?’ "
        "adlı kitap tartışma yarattı. Erol, dik duran sandukanın saygıdan değil yer darlığından böyle "
        "konulduğunu savunuyor.")
KUNYE = "KONYA, (DHA)"
KAYNAK = "Kaynak: Hürriyet, 9 Mayıs 2003"
TARIH = "9 MAYIS 2003 CUMA"
HEROS_CN = ROOT / "episodes" / "dumlupinar-denizaltisi-1953" / "fonts" / "texgyreheroscn-bold.otf"


def font(ad, boy, agirlik, opsz=None):
    f = ImageFont.truetype(str(FONTS / ad), int(boy * SS))
    if ad.startswith("SourceSerif"):
        f.set_variation_by_axes([agirlik, opsz or 20])
    else:
        f.set_variation_by_axes([agirlik])
    return f


def kagit03(w, h):
    """2000'ler ofset gazete kâğıdı: beyaza yakın, hafif sararmış; ince gren ve lif, kenarda hafif kirlenme."""
    g = k63.gurultu
    a = np.zeros((h, w, 3), np.float32)
    a[...] = (230, 225, 208)
    a += g(h, w, 170, 4)[..., None] * np.array([1.0, 1.0, 1.3])
    a += g(h, w, 14, 1.8)[..., None]
    a += RNG.normal(0, 3.2, (h, w, 1))
    yy, xx = np.mgrid[0:h, 0:w]
    kenar = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(np.float32)
    a -= np.clip(1 - kenar / 22, 0, 1)[..., None] * np.array([12, 13, 20])
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(900):
        x, y = RNG.uniform(0, w), RNG.uniform(0, h)
        L, t = RNG.uniform(3, 10), RNG.uniform(0, math.pi)
        c = (250, 248, 240, int(RNG.uniform(12, 30))) if RNG.random() < 0.5 else (110, 105, 95, int(RNG.uniform(6, 16)))
        d.line([(x, y), (x + L * math.cos(t), y + L * math.sin(t))], fill=c, width=1)
    for _ in range(3):                                                   # tur 3: soluk sarı lekeler
        x, y, r = RNG.uniform(0, w), RNG.uniform(0, h), RNG.uniform(40, 90)
        d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=(200, 170, 100, 10))
    a = np.asarray(im).astype(np.float32)
    a -= np.clip(1 - kenar / 40, 0, 1)[..., None] * np.array([8, 10, 18])   # kenarda hafif kararma
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def govde(w, h):
    """Okunmaz gövde: keskin ama 7 px'lik rastgele harf (manşetle aynı tarama keskinliği; telefonda seçilmez).
    Tur 3: bloklar düzensiz yükseklikte, aralarına yarı kalın kısa ara başlık satırı (yine rastgele harf)."""
    m = Image.new("L", (w, h), 0)
    y = 0
    while y < h - 12:
        bh = int(RNG.uniform(60, 150))
        blok = k63.minik_sutun(w, min(bh, h - y), boy=7, satir=float(RNG.uniform(8.8, 9.6)))
        m.paste(blok, (0, y))
        y += bh
        if y < h - 30 and RNG.random() < 0.6:
            ab = k63.minik_sutun(int(w * RNG.uniform(0.35, 0.6)), 14, boy=8, satir=11, kalin=True)
            m.paste(ab, (0, y + 2))
            y += 18
    return m.point(lambda v: int(min(255, v * 1.5)))


def ofset(maske: Image.Image, yayilma=0.45) -> Image.Image:
    """Ofset baskı: temiz ama vektör kadar keskin olmayan kenar, hafif mürekkep dalgalanması (kurşun dizgi aşınması yok)."""
    m = maske.filter(ImageFilter.GaussianBlur(yayilma))
    a = np.asarray(m).astype(np.float32) / 255
    h, w = a.shape
    a = np.clip((a - 0.18) * 1.45, 0, 1)
    a *= np.clip(0.95 + k63.gurultu(h, w, 10, 0.03) + RNG.normal(0, 0.025, (h, w)), 0.85, 1)
    return Image.fromarray((a * 255).astype(np.uint8))


def kabarik(m: Image.Image) -> Image.Image:
    """Ofset kabarması: kenarda 1 px düzensiz mürekkep taşması, büyük harf içinde hafif doku."""
    a = np.asarray(m).astype(np.float32) / 255
    h, w = a.shape
    yay = np.asarray(m.filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32) / 255
    kenar = np.clip(yay * 1.6 - 0.25 + k63.gurultu(h, w, 2, 0.22), 0, 1) * (yay > 0.08)
    a = np.maximum(a, kenar * 0.6)
    a *= np.clip(0.93 + k63.gurultu(h, w, 5, 0.05), 0.8, 1)
    return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))


def kupur() -> Image.Image:
    p = kagit03(PW, PH)
    olc = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = lambda t, f: olc.textlength(t, font=f) / SS  # noqa: E731
    x0, x1 = 34, PW - 34
    gen = x1 - x0

    ink = Image.new("L", (PW, PH), 0)
    cizgi = Image.new("L", (PW, PH), 0)
    d = ImageDraw.Draw(cizgi)
    # üstte komşu haberin son satırları (okunmaz) ve ayırıcı çift çizgi
    tf = font("LibreFranklin-wght.ttf", 15, 600)
    tm = Image.new("L", (PW * SS, PH * SS), 0)
    ImageDraw.Draw(tm).text((x1 * SS, 28 * SS), TARIH, font=tf, fill=255, anchor="rs")
    ink = ImageChops.lighter(ink, tm.resize((PW, PH), Image.LANCZOS))
    d.rectangle((x0, 36, x1, 38), fill=255)
    d.rectangle((x0, 42, x1, 42), fill=255)

    man = ImageFont.truetype(str(HEROS_CN), 104 * SS)
    while max(tw(s, man) for s in MANSET) > gen * 0.86:
        man = ImageFont.truetype(str(HEROS_CN), int(man.size) - 2)
    mh = man.size / SS
    yazi = Image.new("L", (PW * SS, PH * SS), 0)
    dy = ImageDraw.Draw(yazi)
    y = 52 + mh * 0.86
    for s_ in MANSET:
        cx = x0 * SS
        for ch in s_:
            dy.text((cx, y * SS), ch, font=man, fill=255, anchor="ls")
            cx += dy.textlength(ch, font=man) - 2.2 * SS                 # sıkışık manşet aralığı
        y += mh * 0.98
    y -= mh * 0.98
    y += 24

    # alt blok: solda renkli raster fotoğraf, sağda spot + künye + okunmaz gövde
    fw = int(gen * 0.54)
    fh = int(fw * 0.66)
    fy = int(y)
    foto = Image.open(FOTO).convert("RGB")
    fx0 = int(foto.width * 0.04)
    kutu = (fx0, int(foto.height * 0.30), fx0 + int(foto.width * 0.70), int(foto.height * 0.30) + int(foto.width * 0.70 * fh / fw))
    foto = foto.crop(kutu)
    from PIL import ImageEnhance
    foto = ImageEnhance.Color(foto).enhance(0.72)                    # tur 3: 2003 baskısı, daha az doygun
    fa_ = np.asarray(foto).astype(np.float32)
    fa_ = fa_ * np.array([1.04, 1.0, 0.90]) + 6                       # hafif sarı kayma, kâğıt emer
    foto = Image.fromarray(fa_.clip(0, 255).astype(np.uint8))
    carp, _ = k63.renkli_raster(foto, fw, fh, hucre=2.6)
    sx0 = x0 + fw + 22
    sgen = x1 - sx0
    spot = font("SourceSerif4-opsz-wght.ttf", 24, 700, 24)
    satirlar = k63.satirla(SPOT, spot, sgen, hecele=False)
    sh = spot.size / SS * 1.22
    sy = fy + spot.size / SS * 0.82
    for i, s_ in enumerate(satirlar):
        pay = 0   # tur 2: sola yaslı (iki yana yaslamada boşluk nehirleri oluşuyordu)
        if pay:
            xx = sx0
            for kel in s_.split(" "):
                dy.text((xx * SS, sy * SS), kel, font=spot, fill=255, anchor="ls")
                xx += tw(kel, spot) + tw(" ", spot) + pay
        else:
            dy.text((sx0 * SS, sy * SS), s_, font=spot, fill=255, anchor="ls")
        sy += sh
    sy += 6
    kf = font("LibreFranklin-wght.ttf", 15, 700)
    dy.text((sx0 * SS, (sy + 6) * SS), KUNYE, font=kf, fill=255, anchor="ls")
    kw = tw(KUNYE, kf)
    yazi = yazi.resize((PW, PH), Image.LANCZOS)
    ink = ImageChops.lighter(ink, kabarik(ofset(yazi)))
    govde_y = int(sy - 6)
    ink = ImageChops.lighter(ink, k63._yerlestir(govde(int(sgen - kw - 8), 14),
                                                 (int(sx0 + kw + 8), govde_y - 4), (PW, PH)))
    ink = ImageChops.lighter(ink, k63._yerlestir(govde(sgen, PH - govde_y - 30),
                                                 (sx0, govde_y + 12), (PW, PH)))
    # tur 3: fotoğraf altı yazı satırı (okunmaz, 6 px italik görünümlü rastgele harf) + gövde
    alt_m = k63.minik_sutun(int(fw * 0.8), 12, boy=6, satir=9).transform(
        (int(fw * 0.8), 12), Image.AFFINE, (1, 0.18, -1, 0, 1, 0), Image.BILINEAR)
    ink = ImageChops.lighter(ink, k63._yerlestir(alt_m, (x0, fy + fh + 3), (PW, PH)))
    alt_y = fy + fh + 20
    kol = (fw - 18) // 2
    for k in range(2):
        kx = x0 + k * (kol + 18)
        ink = ImageChops.lighter(ink, k63._yerlestir(govde(kol, PH - alt_y - 30),
                                                     (kx, alt_y), (PW, PH)))
    d.line((sx0 - 11, fy, sx0 - 11, PH - 34), fill=255, width=1)
    d.line((x0 + kol + 9, alt_y + 2, x0 + kol + 9, PH - 34), fill=255, width=1)
    ink = ImageChops.lighter(ink, ofset(cizgi, 0.4))

    carp = 0.12 + carp * 0.88                                           # gazete kâğıdında düşük kontrast
    carp = np.stack([np.roll(carp[..., 0], 1, axis=1), carp[..., 1], np.roll(carp[..., 2], 1, axis=0)], -1)  # baskı kayması
    carp = np.clip(carp + RNG.normal(0, 0.05, carp.shape[:2])[..., None] + k63.gurultu(fh, fw, 30, 0.03)[..., None], 0, 1)
    pa = np.asarray(p).astype(np.float32)
    # fotoğraf: raster çarpanı kâğıtla çarpılır
    fa = pa[fy:fy + fh, x0:x0 + fw] * carp
    pa[fy:fy + fh, x0:x0 + fw] = fa
    ia = np.asarray(ink).astype(np.float32)[..., None] / 255
    renk = np.array([24, 23, 24], np.float32) + k63.gurultu(PH, PW, 6, 4)[..., None]
    out = pa * (1 - ia) + (renk * (pa / 225.0)) * ia
    p = Image.fromarray(out.clip(0, 255).astype(np.uint8))
    p = k63.dikey_katlama(p, PW * 0.71)
    p = k63.katlama(p, PH * 0.47)
    print("manşet boyu:", round(mh), "spot satır:", len(satirlar))
    return p


def main():
    p = kupur()
    alfa = k63.kenar_alfa(PW, PH)
    pa = np.asarray(p).astype(np.float32)
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
    isik = 1.03 - 0.06 * (xx / PW) - 0.04 * (yy / PH) - 0.04 * (((xx / PW - 0.45) ** 2 + (yy / PH - 0.4) ** 2))
    p = Image.fromarray(np.clip(pa * isik[..., None], 0, 255).astype(np.uint8))
    rgba = p.convert("RGBA")
    rgba.putalpha(alfa)
    rgba = k63.egril(rgba, genlik=2.5)
    rgba = rgba.rotate(0.9, resample=Image.BICUBIC, expand=True)
    z = Image.new("RGB", (W, H), (0, 0, 0))
    ox, oy = (W - rgba.width) // 2, 10
    z.paste(rgba, (ox, oy), rgba)
    za = np.asarray(z).astype(np.float32) + RNG.normal(0, 2.0, (H, W, 1))
    z = Image.fromarray(za.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.4))
    fk = font("LibreFranklin-wght.ttf", 26, 500)
    kayit = Image.new("L", (W * SS, H * SS), 0)
    alt = oy + rgba.height - 2
    ImageDraw.Draw(kayit).text((W / 2 * SS, (alt + 22) * SS), KAYNAK, font=fk, fill=255, anchor="mm")
    z = Image.composite(Image.new("RGB", (W, H), (200, 200, 200)), z, kayit.resize((W, H), Image.LANCZOS))
    z.save(OUT, quality=92)
    print("->", OUT.relative_to(ROOT), z.size)


if __name__ == "__main__":
    main()
