"""ankara-ulus-ucak-1963: son kare için telifsiz, gerçekçi 1963 gazete kupürü (kendi tasarımımız).

    python episodes/ankara-ulus-ucak-1963/kupur.py      # -> img/kanit_2.jpg (1080x810)

Kaynak (birincil): Milliyet, 2 Şubat 1963, s.1 (Milliyet Gazete Arşivi, sayfa görüntüsü okundu):
  rozet "BÜYÜK BİR FACİA"; manşet "ANKARAda ÇARPIŞAN İKİ UÇAK ŞEHRİN MERKEZİNE DÜŞTÜ"; "91 YARALI, 68 ÖLÜ VAR";
  alt başlık "Durumu ağır olanlar yüzünden ölü sayısının artması muhtemel". Yazım gazetedeki gibidir ("ANKARAda").
  İkinci kaynak (aynı başlık): AA/İktibas aktarımı "Büyük bir facia – Ankara'da çarpışan iki uçak şehrin merkezine düştü".
- Milliyet'in logosu, adı taşıyan başlığı, yazı karakteri ve sayfa düzeni taklit edilmedi; yayının adı yalnız alttaki
  "Kaynak:" satırında. Gerçek sayfadaki fotoğraflar (kurban fotoğrafları) kullanılmadı.
- Komşu sütunlar rastgele harflerden, telefonda okunamayacak kadar küçük ve yumuşak; okunabilir uydurma metin yok.
- Görünüm (dumlupinar-denizaltisi-1953 kupüründen farklı): 1960'lar beyaza yakın kirli gri kâğıt, çift çizgili rozet
  kutusu, iki satır dev dar grotesk manşet + ikinci güverte, kurşun baskı dokusu (mürekkep yayılması, tırtıklı kenar,
  mürekkep açlığı), arka yüzden geçen soluk baskı, iki katlama, hafif kâğıt dalgası, alt kenar elle yırtık, 1,1 derece eğik.
- Kupür fotoğrafsızdır (tur 2: temsilî C-47 fotoğrafı "sağlam uçak" çelişkisi yüzünden çıkarıldı). Gerçek sayfadaki
  enkaz ve kurban fotoğrafları kullanılmadı.
- Yardımcı işlevler dumlupinar-denizaltisi-1953/kupur.py'den kopyalandı. Fontlar o bölümün fonts/ klasöründen (GUST
  Font License: TeX Gyre Heros Cn, TeX Gyre Schola) ve karun-hazinesi-bros/fonts (SIL OFL: Libre Franklin, Source Serif 4).
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FONTS = ROOT / "episodes" / "karun-hazinesi-bros" / "fonts"
F53 = ROOT / "episodes" / "dumlupinar-denizaltisi-1953" / "fonts"
HEROS_CN = F53 / "texgyreheroscn-bold.otf"
SCHOLA_B = F53 / "texgyreschola-bold.otf"
SCHOLA_R = F53 / "texgyreschola-regular.otf"
OUT = HERE / "img" / "kanit_2.jpg"
RNG = np.random.default_rng(1963)

W, H = 1080, 810
PW, PH = 1010, 700
SS = 2
ROZET = "BÜYÜK BİR FACİA"
MANSET = ["ANKARAda ÇARPIŞAN İKİ UÇAK", "ŞEHRİN MERKEZİNE DÜŞTÜ"]
GUVERTE = "91 YARALI, 68 ÖLÜ VAR"
ALT = "Durumu ağır olanlar yüzünden ölü sayısının artması muhtemel"
KAYNAK = "Kaynak: Milliyet, 2 Şubat 1963"


def font(ad, boy, agirlik, opsz=None):
    f = ImageFont.truetype(str(FONTS / ad), boy * SS)
    if ad.startswith("SourceSerif"):
        f.set_variation_by_axes([agirlik, opsz or 20])
    else:
        f.set_variation_by_axes([agirlik])
    return f


def gurultu(h, w, olcek, sigma=1.0):
    k = RNG.normal(0, 1, (max(2, h // olcek), max(2, w // olcek))).astype(np.float32)
    im = Image.fromarray(((k - k.min()) / (np.ptp(k) + 1e-6) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    a = np.asarray(im).astype(np.float32) / 255 - 0.5
    return a / (a.std() + 1e-6) * sigma


def kagit(w, h):
    """1953 gazete kâğıdı: sararmış, kahverengiye çalan; iri gren, lif, kenarda koyu sararma, küf lekeleri."""
    a = np.zeros((h, w, 3), np.float32)
    a[...] = (214, 196, 156)
    a += gurultu(h, w, 140, 4)[..., None] * np.array([1.0, 1.0, 1.25])
    a += gurultu(h, w, 22, 2.5)[..., None]
    a += RNG.normal(0, 4.0, (h, w, 1))
    yy, xx = np.mgrid[0:h, 0:w]
    kenar = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(np.float32)
    a -= np.clip(1 - kenar / 46, 0, 1)[..., None] * np.array([26, 30, 38])
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(800):
        x, y = RNG.uniform(0, w), RNG.uniform(0, h)
        L, t = RNG.uniform(3, 14), RNG.uniform(0, math.pi)
        c = (255, 255, 248, int(RNG.uniform(15, 40))) if RNG.random() < 0.5 else (110, 105, 95, int(RNG.uniform(8, 24)))
        d.line([(x, y), (x + L * math.cos(t), y + L * math.sin(t))], fill=c, width=1)
    # dikey katlanma izi (sayfa ortadan katlanmış)
    kat = Image.new("L", (w, h), 0)
    x0 = w * 0.63
    ImageDraw.Draw(kat).line([(x0, 0), (x0 + 6, h)], fill=55, width=3)
    im = Image.composite(Image.new("RGB", (w, h), (160, 152, 136)), im, kat.filter(ImageFilter.GaussianBlur(2.0)))
    acik = Image.new("L", (w, h), 0)
    ImageDraw.Draw(acik).line([(x0 + 3, 0), (x0 + 9, h)], fill=40, width=3)
    im = Image.composite(Image.new("RGB", (w, h), (250, 248, 240)), im, acik.filter(ImageFilter.GaussianBlur(2.4)))
    return im


def okunmaz_satirlar(w, h, satir=15, boy=12, bulanik=2.2, paragraf=True, yogunluk=0.78):
    f = ImageFont.truetype(str(FONTS / "SourceSerif4-opsz-wght.ttf"), boy * SS)
    f.set_variation_by_axes([420, 10])
    m = Image.new("L", (w * SS, h * SS), 0)
    d = ImageDraw.Draw(m)
    harf = "aaabcdeeefghiiıklmmnnoörssştuüvyz"
    y = 0
    while y + satir < h:
        x = 0
        son = paragraf and RNG.random() < 0.12
        sinir = w * (RNG.uniform(0.35, 0.8) if son else 1.0)
        while x < sinir - 10:
            n = int(RNG.integers(2, 9))
            kel = "".join(RNG.choice(list(harf), n))
            tw = d.textlength(kel, font=f) / SS
            if x + tw > sinir:
                break
            d.text((x * SS, y * SS), kel, font=f, fill=255)
            x += tw + boy * 0.33
        y += satir + (satir * 0.6 if son else 0)
    m = m.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(bulanik))
    return m.point(lambda v: int(min(255, v * 1.6) * yogunluk))


def nokta_maskesi(yogun: np.ndarray, hucre: float, aci: float) -> np.ndarray:
    """yogun 0..1 (mürekkep miktarı) -> yuvarlak raster noktaları (0..1, hafif yumuşak)."""
    h, w = yogun.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = math.radians(aci)
    u = (xx * math.cos(t) + yy * math.sin(t)) / hucre
    v = (-xx * math.sin(t) + yy * math.cos(t)) / hucre
    r = np.sqrt((u - np.round(u)) ** 2 + (v - np.round(v)) ** 2)
    rr = np.sqrt(np.clip(yogun, 0, 1) / math.pi) * 0.98
    return np.clip((rr - r) * hucre * 0.9 + 0.5, 0, 1)


def renkli_raster(foto: Image.Image, w, h, hucre=3.6) -> tuple[np.ndarray, np.ndarray]:
    """CMYK raster: C 15°, M 75°, Y 0°, K 45°. Döndürür: (çarpan RGB 0..1, mürekkep alanı maskesi)."""
    c = np.asarray(foto.convert("RGB").resize((w, h), Image.LANCZOS)).astype(np.float32) / 255
    lo, hi = np.percentile(c, 1), np.percentile(c, 99.5)
    c = np.clip((c - lo) / (hi - lo), 0, 1) ** 0.95                     # soluk kaynağı ger (taşlar seçilsin)
    g = c.mean(-1, keepdims=True)
    c = np.clip(g + (c - g) * 1.35, 0, 1)                               # renk biraz doygun (kâğıt emer)
    k = 1 - c.max(-1)
    cmy = (1 - c - k[..., None]) / np.maximum(1 - k[..., None], 1e-3)
    k = k * 0.85
    kanal = [(cmy[..., 0], 15, (0.10, 0.62, 0.86)), (cmy[..., 1], 75, (0.86, 0.18, 0.55)),
             (cmy[..., 2] * 0.9, 0, (0.98, 0.92, 0.18)), (k, 45, (0.12, 0.11, 0.11))]
    carp = np.ones((h, w, 3), np.float32)
    for yog, aci, renk in kanal:
        m = nokta_maskesi(yog, hucre, aci)[..., None]
        carp *= 1 - m * (1 - np.array(renk, np.float32))
    return carp, np.ones((h, w), np.float32)


def murekkep(maske: Image.Image) -> Image.Image:
    m = maske.filter(ImageFilter.GaussianBlur(0.65))
    a = np.asarray(m).astype(np.float32) / 255
    a = np.clip((a - 0.12) * 1.25, 0, 1)
    a *= np.clip(0.88 + gurultu(*a.shape, 18, 0.05) + RNG.normal(0, 0.045, a.shape), 0, 1)
    return Image.fromarray((a * 255).astype(np.uint8))


def yazi_maskesi(size, isler):
    w, h = size
    m = Image.new("L", (w * SS, h * SS), 0)
    d = ImageDraw.Draw(m)
    for t, f, (x, y), anc in isler:
        d.text((x * SS, y * SS), t, font=f, fill=255, anchor=anc)
    return m.resize((w, h), Image.LANCZOS)


def _yerlestir(m: Image.Image, xy, size):
    out = Image.new("L", size, 0)
    out.paste(m, xy)
    return out


def kagit(w, h):
    """Soluk gri-bej 1950'ler gazete kâğıdı (R≈G+8, B≈G−22), lif, gren, kenarda hafif kirlenme, yatay katlama izi."""
    a = np.zeros((h, w, 3), np.float32)
    a[...] = (205, 197, 175)
    a += gurultu(h, w, 160, 5)[..., None] * np.array([1.0, 1.0, 1.15])
    a += gurultu(h, w, 18, 2.6)[..., None]
    a += RNG.normal(0, 4.2, (h, w, 1))
    yy, xx = np.mgrid[0:h, 0:w]
    kenar = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(np.float32)
    a -= np.clip(1 - kenar / 26, 0, 1)[..., None] * np.array([16, 17, 20])
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(1100):
        x, y = RNG.uniform(0, w), RNG.uniform(0, h)
        L, t = RNG.uniform(3, 12), RNG.uniform(0, math.pi)
        c = (240, 236, 222, int(RNG.uniform(15, 40))) if RNG.random() < 0.5 else (100, 96, 86, int(RNG.uniform(8, 22)))
        d.line([(x, y), (x + L * math.cos(t), y + L * math.sin(t))], fill=c, width=1)
    return im


def katlama(p: Image.Image, y0: float) -> Image.Image:
    """Yatay katlama: koyu çizgi + altında açık sırt + hafif ton farkı."""
    w, h = p.size
    a = np.asarray(p).astype(np.float32)
    yy = np.arange(h, dtype=np.float32)[:, None]
    xs = np.arange(w, dtype=np.float32)[None, :]
    yc = y0 + 3.0 * np.sin(xs / w * 2.2)
    dy = yy - yc
    a -= (np.exp(-(dy ** 2) / (2 * 1.6 ** 2)) * 42)[..., None]
    a += (np.exp(-((dy - 4.5) ** 2) / (2 * 2.2 ** 2)) * 14)[..., None]
    a -= ((dy > 0) * 5.0)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def minik_sutun(w, h, boy=10, satir=12.5, kalin=False):
    """Hafif yumuşak, telefonda okunmayacak kadar küçük sütun dizgisi (rastgele harf), iki yana yaslı, paragraf girintili."""
    f = ImageFont.truetype(str(SCHOLA_B if kalin else SCHOLA_R), boy * SS)
    m = Image.new("L", (w * SS, h * SS), 0)
    d = ImageDraw.Draw(m)
    harf = "aaaabcdeeeefghiiıklmmnnnoörrsştuüvyz"
    y = boy
    girinti = True
    while y + 2 < h:
        kel = []
        x = 14 if girinti else 0
        son = RNG.random() < 0.10
        sinir = w * (RNG.uniform(0.3, 0.75) if son else 1.0)
        while True:
            n = int(RNG.integers(2, 10))
            k = "".join(RNG.choice(list(harf), n))
            tw = d.textlength(k, font=f) / SS
            if x + tw > sinir:
                break
            kel.append((k, tw))
            x += tw + boy * 0.3
        if kel:
            toplam = sum(t for _, t in kel)
            x0 = 14 if girinti else 0
            bos = boy * 0.3 if son or len(kel) < 2 else (w - x0 - toplam) / (len(kel) - 1)
            x = x0
            for k, tw in kel:
                d.text((x * SS, (y + RNG.uniform(-0.3, 0.3)) * SS), k, font=f, fill=255, anchor="ls")
                x += tw + bos
        girinti = son
        y += satir + (satir * 0.4 if son else 0)
    return m.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.9))   # minik harf seçilmesin


def kursun_yazi(size, isler):
    """Sıcak kurşun dizgi izi: harf harf yaz, her harfe ±0,7 px kayma."""
    w, h = size
    m = Image.new("L", (w * SS, h * SS), 0)
    d = ImageDraw.Draw(m)
    for metin, f, (x, y), bosluk in isler:
        cx = x * SS
        for ch in metin:
            d.text((cx + RNG.uniform(-0.7, 0.7) * SS, (y + RNG.uniform(-0.7, 0.7)) * SS), ch, font=f, fill=255,
                   anchor="ls")
            cx += d.textlength(ch, font=f) + (bosluk * SS if ch == " " else 0)
    return m.resize((w, h), Image.LANCZOS)


UNLU = set("aeıioöuüâîûAEIİOÖUÜÂÎÛ")


def heceler(kelime):
    """Türkçe hece sınırları: ünsüzden önce, ardından ünlü geliyorsa (ka-lmış değil, kal-mış)."""
    harf = [i for i, c in enumerate(kelime) if c.isalpha()]
    sinir = []
    for j in range(1, len(harf) - 1):
        i = harf[j]
        if kelime[i] not in UNLU and kelime[harf[j + 1]] in UNLU and any(c in UNLU for c in kelime[:i]):
            sinir.append(i)
    return sinir


def satirla(metin, f, genislik, hecele=False):
    """Açgözlü satır doldurma; hecele=True ise sığmayan kelime hece sınırından tireyle bölünür (gazete dizgisi)."""
    olc = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = lambda t: olc.textlength(t, font=f) / SS  # noqa: E731
    satirlar, s = [], ""
    kelimeler = metin.split()
    while kelimeler:
        k = kelimeler.pop(0)
        t = (s + " " + k).strip()
        if tw(t) <= genislik or not s:
            s = t
            continue
        if hecele:
            for i in reversed(heceler(k)):
                if len(k[:i]) >= 2 and len(k[i:]) >= 2 and tw(s + " " + k[:i] + "-") <= genislik:
                    satirlar.append(s + " " + k[:i] + "-")
                    s = ""
                    kelimeler.insert(0, k[i:])
                    break
            else:
                satirlar.append(s)
                s = k
            continue
        satirlar.append(s)
        s = k
    if s:
        satirlar.append(s)
    return satirlar


def iki_yana_pay(satir, f, genislik):
    """İki yana yaslamak için kelime arası ek boşluk (px)."""
    olc = ImageDraw.Draw(Image.new("L", (1, 1)))
    n = satir.count(" ")
    return max(0.0, (genislik - olc.textlength(satir, font=f) / SS) / n) if n else 0.0


def murekkep2(maske: Image.Image) -> Image.Image:
    """Mürekkep taşması + kırıklar: hafif yayılma, kenarda erozyon gürültüsü, yer yer açık harf."""
    m = maske.filter(ImageFilter.GaussianBlur(0.7))
    a = np.asarray(m).astype(np.float32) / 255
    a = np.clip((a - 0.10) * 1.3, 0, 1)
    a *= np.clip(0.86 + gurultu(*a.shape, 14, 0.06) + gurultu(*a.shape, 34, 0.07) + RNG.normal(0, 0.07, a.shape), 0, 1)
    m = Image.fromarray((a * 255).astype(np.uint8))
    d = ImageDraw.Draw(m)                                      # birkaç küçük mürekkep lekesi
    for _ in range(14):
        x, y, r = RNG.uniform(0, m.width), RNG.uniform(0, m.height), RNG.uniform(0.6, 1.6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=int(RNG.uniform(120, 220)))
    return m


def kenar_alfa(w, h):
    """Dört kenarda makas kesimi, yer yer yıpranmış (küçük lif çentikleri)."""
    pts = []
    n = 90
    def tit():
        return RNG.uniform(-1.0, 1.0) - (RNG.uniform(1.5, 3.2) if RNG.random() < 0.06 else 0)
    for i in range(n + 1):
        pts.append((w * i / n, 6 - tit() + 2.5 * math.sin(i / n * 2.6 + 0.3)))
    for i in range(1, n + 1):
        pts.append((w - 6 + tit() + 2.5 * math.sin(i / n * 3.1), h * i / n))
    for i in range(n, -1, -1):
        pts.append((w * i / n, h - 6 + tit() + 2.5 * math.sin(i / n * 2.4 + 0.8)))
    for i in range(n - 1, 0, -1):
        pts.append((6 - tit() + 2.5 * math.sin(i / n * 2.2 + 1.3), h * i / n))
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in pts], fill=255)
    return m.resize((w, h), Image.LANCZOS)




def kagit63(w, h):
    """1960'lar gazete kâğıdı: beyaza yakın kirli gri, hafif sarı; lif, gren, kenarda kirlenme, dikey katlama."""
    a = np.zeros((h, w, 3), np.float32)
    a[...] = (222, 218, 204)
    a += gurultu(h, w, 150, 5)[..., None] * np.array([1.0, 1.0, 1.2])
    a += gurultu(h, w, 16, 2.4)[..., None]
    a += RNG.normal(0, 4.0, (h, w, 1))
    yy, xx = np.mgrid[0:h, 0:w]
    kenar = np.minimum.reduce([xx, w - 1 - xx, yy, h - 1 - yy]).astype(np.float32)
    a -= np.clip(1 - kenar / 30, 0, 1)[..., None] * np.array([18, 19, 24])
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(1200):
        x, y = RNG.uniform(0, w), RNG.uniform(0, h)
        L, t = RNG.uniform(3, 12), RNG.uniform(0, math.pi)
        c = (248, 246, 236, int(RNG.uniform(15, 40))) if RNG.random() < 0.5 else (105, 100, 92, int(RNG.uniform(8, 22)))
        d.line([(x, y), (x + L * math.cos(t), y + L * math.sin(t))], fill=c, width=1)
    for _ in range(3):   # birkaç soluk sarı leke
        x, y, r = RNG.uniform(0, w), RNG.uniform(0, h), RNG.uniform(30, 70)
        d.ellipse([x - r, y - r * 0.7, x + r, y + r * 0.7], fill=(190, 160, 90, 10))
    return im


def dikey_katlama(p: Image.Image, x0: float) -> Image.Image:
    w, h = p.size
    a = np.asarray(p).astype(np.float32)
    xs = np.arange(w, dtype=np.float32)[None, :]
    yy = np.arange(h, dtype=np.float32)[:, None]
    xc = x0 + 2.5 * np.sin(yy / h * 2.0)
    dx = xs - xc
    a -= (np.exp(-(dx ** 2) / (2 * 1.5 ** 2)) * 38)[..., None]
    a += (np.exp(-((dx - 4.0) ** 2) / (2 * 2.0 ** 2)) * 12)[..., None]
    a -= ((dx > 0) * 4.0)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def baski(maske: Image.Image, yayilma=0.9, kirik=0.10) -> Image.Image:
    """Kurşun dizgi baskısı: mürekkep kenarda yayılır (1-1,5 px), kenar gürültüyle tırtıklanır, dolu alanlarda
    mürekkep açlığı (benekli açık lekeler) olur. Temiz vektör kenarı kalmaz."""
    m = maske.filter(ImageFilter.GaussianBlur(yayilma))
    a = np.asarray(m).astype(np.float32) / 255
    h, w = a.shape
    a = a + gurultu(h, w, 3, 0.16) * (a > 0.05) * (a < 0.95)          # tırtıklı kenar
    a = np.clip((a - 0.30) * 2.2, 0, 1)
    ac = np.clip(gurultu(h, w, 9, 1.0), 0, None) * 0.22 + np.clip(gurultu(h, w, 40, 1.0), 0, None) * 0.10
    a *= np.clip(1 - ac - (RNG.random((h, w)) < kirik * 0.08) * 0.6, 0.35, 1)
    return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))


def yarim_ton_foto(yol, kutu, w, h, hucre=4.2):
    """Gri tonlu gazete fotoğrafı: 45 derece yuvarlak raster, düşük kontrast (1963 baskısı)."""
    f = Image.open(yol).convert("L").crop(kutu)
    f = f.resize((w, h), Image.LANCZOS)
    g = np.asarray(f).astype(np.float32) / 255
    g = np.clip((g - np.percentile(g, 2)) / (np.percentile(g, 98) - np.percentile(g, 2)), 0, 1)
    yog = 0.12 + (1 - g) * 0.78
    m = nokta_maskesi(yog, hucre, 45)
    return Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))


def bulanik_sutun(w, h, boy=10, satir=12.5):
    """Okunmaz gövde metni: rastgele harf, 1:1'de bile seçilmeyecek kadar yumuşak (Gauss 1,5) ve soluk."""
    m = minik_sutun(w, h, boy=boy, satir=satir).filter(ImageFilter.GaussianBlur(1.5))
    return m.point(lambda v: int(min(255, v * 1.35)))


def kupur() -> Image.Image:
    p = kagit63(PW, PH)
    # arka yüzden geçen baskı (show-through): ters çevrilmiş soluk sütunlar
    arka = Image.new("L", (PW, PH), 0)
    for kx in range(0, PW, 205):
        arka.paste(bulanik_sutun(190, PH - 40), (kx, 20))
    arka = arka.transpose(Image.FLIP_LEFT_RIGHT).filter(ImageFilter.GaussianBlur(2.5)).point(lambda v: int(v * 0.10))
    p = Image.composite(Image.new("RGB", (PW, PH), (120, 115, 105)), p, arka)

    ink = Image.new("L", (PW, PH), 0)
    sol1, sag0 = 92, PW - 92
    for x in (sol1 + 12, sag0 - 13):
        ink.paste(255, (x, 22, x + 1, PH - 30))
    ink = ImageChops.lighter(ink, _yerlestir(bulanik_sutun(sol1 + 18, PH - 54), (-26, 22), (PW, PH)))
    ink = ImageChops.lighter(ink, _yerlestir(bulanik_sutun(120, PH - 54), (sag0, 22), (PW, PH)))
    x0, x1 = sol1 + 26, sag0 - 26
    gen = x1 - x0
    olc = ImageDraw.Draw(Image.new("L", (1, 1)))
    tw = lambda t, f: olc.textlength(t, font=f) / SS  # noqa: E731
    roz = ImageFont.truetype(str(SCHOLA_B), 27 * SS)
    man = ImageFont.truetype(str(HEROS_CN), 100 * SS)
    while max(tw(s, man) for s in MANSET) > gen:
        man = ImageFont.truetype(str(HEROS_CN), int(man.size) - 2)
    guv = ImageFont.truetype(str(HEROS_CN), 64 * SS)
    alt = ImageFont.truetype(str(SCHOLA_B), 24 * SS)
    while tw(ALT, alt) > gen:
        alt = ImageFont.truetype(str(SCHOLA_B), int(alt.size) - 1)

    yazi = Image.new("L", (PW, PH), 0)
    cizgi = Image.new("L", (PW, PH), 0)
    # rozet: çift çizgili gazete kutusu, içinde aralıklı büyük harf (ters baskı çip değil)
    y = 26
    aralik = 5
    rw = tw(ROZET, roz) + aralik * len(ROZET) + 40
    rx = x0 + (gen - rw) / 2
    d = ImageDraw.Draw(cizgi)
    d.rectangle((rx, y, rx + rw, y + 44), outline=255, width=3)
    d.rectangle((rx + 6, y + 6, rx + rw - 6, y + 38), outline=255, width=1)
    yazi = ImageChops.lighter(yazi, kursun_yazi((PW, PH), [(ROZET, roz, (rx + 20, y + 32), aralik)]))
    y += 44 + 12
    isler = []
    mh = man.size / SS
    for s_ in MANSET:
        y += mh * 0.80
        isler.append((s_, man, (x0 + (gen - tw(s_, man)) / 2, y), 0))
        y += mh * 0.12
    y += 10
    d.rectangle((x0, y, x1, y + 3), fill=255)
    d.rectangle((x0, y + 6, x1, y + 6), fill=255)
    y += 14 + guv.size / SS * 0.80
    isler.append((GUVERTE, guv, (x0 + (gen - tw(GUVERTE, guv)) / 2, y), 0))
    y += 16
    d.rectangle((x0 + gen * 0.18, y, x1 - gen * 0.18, y + 1), fill=255)
    y += 36
    alt_isler = [(ALT, alt, (x0 + (gen - tw(ALT, alt)) / 2, y), 1.5)]
    y += 16
    yazi = ImageChops.lighter(yazi, kursun_yazi((PW, PH), isler))
    # tur 2: manşette daha belirgin aşınma; küçük alt başlıkta yayılma düşük (harfler yapışmasın), aynı aşınma
    ink = ImageChops.lighter(ink, baski(yazi, 1.0, 0.22))
    ink = ImageChops.lighter(ink, baski(kursun_yazi((PW, PH), alt_isler), 0.45, 0.22))
    ink = ImageChops.lighter(ink, baski(cizgi, 0.6, 0.02))

    # alt kısım (tur 2: fotoğraf çıkarıldı): üç sütun okunmaz gövde, aralarında sütun çizgisi
    y0 = int(y)
    kol = (gen - 2 * 22) // 3
    for k in range(3):
        kx = int(x0) + k * (kol + 22)
        ink = ImageChops.lighter(ink, _yerlestir(bulanik_sutun(kol, PH - y0 - 30), (kx, y0), (PW, PH)))
        if k:
            ink.paste(255, (kx - 11, y0 + 4, kx - 10, PH - 34))

    # mürekkep rengi kâğıtla çarpılır (kâğıt lifi mürekkebin içinden görünür)
    pa = np.asarray(p).astype(np.float32)
    ia = np.asarray(ink).astype(np.float32)[..., None] / 255
    renk = np.array([30, 28, 27], np.float32) + gurultu(PH, PW, 6, 6)[..., None]
    out = pa * (1 - ia) + (renk * (pa / 215.0)) * ia
    p = Image.fromarray(out.clip(0, 255).astype(np.uint8))
    p = dikey_katlama(p, PW * 0.74)
    p = katlama(p, PH * 0.56)
    print("manşet boyu:", man.size // SS)
    return p


def yirtik_alfa(w, h):
    """Üç kenar makas, alt kenar elle yırtık (düzensiz, lifli)."""
    m = kenar_alfa(w, h)
    a = np.asarray(m).astype(np.float32)
    x = np.arange(w)
    taban = h - 22 + 7 * np.sin(x / w * 5.3 + 0.4) + 4 * np.sin(x / 37.0)
    taban += np.cumsum(RNG.normal(0, 0.9, w)).clip(-8, 8)
    yy = np.arange(h)[:, None]
    lif = RNG.uniform(0, 1, (h, w)) < 0.35
    a[(yy > taban[None, :] + 2)] = 0
    kenar = (yy > taban[None, :] - 2) & (yy <= taban[None, :] + 2)
    a[kenar & lif] *= 0.4
    return Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.5))


def egril(im: Image.Image, genlik=3.5) -> Image.Image:
    """Kâğıt düz durmaz: hafif dalgalı yer değiştirme (tek eksenli sinüs + düşük frekanslı gürültü)."""
    a = np.asarray(im)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dy = genlik * np.sin(xx / w * math.pi * 1.3 + 0.4) + gurultu(h, w, 160, 1.0) * 1.2
    dx = gurultu(h, w, 180, 1.0) * 1.0
    ys = np.clip(np.round(yy + dy).astype(int), 0, h - 1)
    xs = np.clip(np.round(xx + dx).astype(int), 0, w - 1)
    return Image.fromarray(a[ys, xs])


def main():
    p = kupur()
    alfa = yirtik_alfa(PW, PH)
    pa = np.asarray(p).astype(np.float32)
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
    isik = 1.03 - 0.07 * (xx / PW) - 0.04 * (yy / PH) - 0.05 * (((xx / PW - 0.45) ** 2 + (yy / PH - 0.4) ** 2))
    p = Image.fromarray(np.clip(pa * isik[..., None], 0, 255).astype(np.uint8))
    rgba = p.convert("RGBA")
    rgba.putalpha(alfa)
    rgba = egril(rgba)
    rgba = rgba.rotate(-1.1, resample=Image.BICUBIC, expand=True)
    z = Image.new("RGB", (W, H), (0, 0, 0))
    ox, oy = (W - rgba.width) // 2, 14
    golge = Image.new("L", (W, H), 0)
    golge.paste(rgba.getchannel("A"), (ox + 7, oy + 11))
    golge = golge.filter(ImageFilter.GaussianBlur(12)).point(lambda v: int(v * 0.85))
    z = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), z, golge)
    z.paste(rgba, (ox, oy), rgba)
    za = np.asarray(z).astype(np.float32) + RNG.normal(0, 2.2, (H, W, 1))     # fotoğraf greni
    z = Image.fromarray(za.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.45))
    fk = font("LibreFranklin-wght.ttf", 26, 500)
    kayit = Image.new("L", (W * SS, H * SS), 0)
    alt = oy + rgba.height - 18
    ImageDraw.Draw(kayit).text((W / 2 * SS, (alt + 22) * SS), KAYNAK, font=fk, fill=255, anchor="mm")
    z = Image.composite(Image.new("RGB", (W, H), (200, 200, 200)), z, kayit.resize((W, H), Image.LANCZOS))
    z.save(OUT, quality=92)
    print("->", OUT.relative_to(ROOT), z.size)


if __name__ == "__main__":
    main()
