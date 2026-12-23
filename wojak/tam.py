"""Tam ekran düzeni (`layout: full`): 1080x1920'nin tamamı dolu, siyah bant yok. 24.12.2026'dan beri yeni kısa reel'ler böyle
(docs/STIL.md §T); eski bölümler `square` kalır ve aynı görüntüyü verir.

Yerleşim (px, 1080x1920). YouTube Shorts altta başlığı (~1560'tan aşağısı), sağda düğmeleri (x > ~930, y ~900-1800) çizer:
  yazı        hep aynı yerde: altı 690, iki satır 80 punto (518-690); Google'ın 288 px'lik üst payının altında
  baş         tepesi hep 750'de, omza kadar ~700 px; çene ~1450-1530, yani başlığın üstünde
  gövde       büst dosyası tuvalden kısa kalırsa son satırları aşağı uzatılır, alttaki karartma bunu örter
  arka plan   geniş kaynak fotoğraf; soldaki ve sağdaki konuşan aynı fotoğrafın iki ayrı kırpımını görür (açı-karşı açı)
  kanıt       dikey fotoğraf ekranı doldurur, yatay fotoğraf kareye yakın kırpılıp kendi bulanık hâlinin üstüne oturur
Hareket, sarsıntı, flaş, etiket yok: hesap sahibinin 9.10 kararı burada da geçerli.
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

from . import config, facing, text
from .episode import Character, Episode, Scene

W, H = config.CANVAS_W, config.CANVAS_H
BAS_TEPE = 750              # başın tepesi (şapka dahil)
BAS_BOY = 700               # başın tepesinden omza hedef yükseklik
BUST_ARALIK = (950, 1250)   # büstün ekrandaki yüksekliği: baş ölçümü yanılsa da bu aralıkta kalır
BAS_X = {"left": 0.42, "right": 0.57, "center": 0.5}   # başın ortası; sağdaki yüz düğmelerin altına girmez
SON_YAKIN = 1.10            # son replikte aynı kişi biraz daha yakından (kesmeyle, hareketsiz)
YAZI_BOSLUK = 60            # yazının altı ile başın tepesi arası
YAZI_UST = 300              # yazı bundan yukarı çıkmaz
YAZI_BOY = 80 if config.HAS_AVENIR else 76
YAZI_EN_AZ = 68
YAZI_EN = 930
YAZI_KONTUR = 0.085
FON_KAYMA = 0.16            # soldaki konuşan için odak sola, sağdaki için sağa kayar (focus verilmediyse)
FON_KARART = 0.10
KANIT_ORTA = 850            # yatay kanıtın dikey merkezi (alttaki başlığın dışında)
KANIT_DOLDUR = 1.30         # yükseklik/genişlik bundan büyükse fotoğraf ekranı doldurur
KART_ORTA = 860
FILIGRAN = (905, 1500)      # sağ kenar, alt kenar: düğmelerin solunda, başlığın üstünde
FILIGRAN_SOL = 50           # konuşan sağdaysa filigran sol kenara geçer; yoksa çenesine biniyor (24.12 provası)


def kafa_olc(im: Image.Image) -> tuple[float, float]:
    """Kenarı kırpılmış büstte (omuz çizgisinin yüksekliğe oranı, başın ortasının genişliğe oranı).
    Omuz: üst %42'deki en geniş yerden %12 daha genişleyen ilk satır; omuzsuz çizimde (yalnız baş) 1,0."""
    a = np.asarray(im.getchannel("A")) > 40
    h, w = a.shape
    dolu = a.any(1)
    sol = np.where(dolu, a.argmax(1), 0)
    sag = np.where(dolu, w - a[:, ::-1].argmax(1), 0)
    k = max(3, h // 60)
    g = np.convolve(np.pad((sag - sol).astype(float), k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), "valid")
    sinir = g[:max(1, int(h * 0.42))].max() * 1.12
    omuz = next((y for y in range(int(h * 0.38), h) if g[y] > sinir), h)
    alt = max(int(h * 0.12) + 5, min(omuz, int(h * 0.6)))
    satir = slice(int(h * 0.12), alt)
    return omuz / h, float(np.median((sol[satir] + sag[satir]) / 2)) / w


def _uzat(im: Image.Image, boy: int) -> Image.Image:
    """Büst `boy` pikselden kısaysa giysisini aşağı uzatır: alt %3 atılır (bazı çizimlerin altında yatay kontur var), kalan
    en alt satır aşağı tekrarlanır. Karartmanın altında kalır, seçilmez."""
    if im.height >= boy:
        return im
    y = im.height - max(8, round(im.height * 0.03))
    out = Image.new("RGBA", (im.width, boy), (0, 0, 0, 0))
    out.paste(im.crop((0, 0, im.width, y)), (0, 0))
    out.paste(im.crop((0, y - 1, im.width, y)).resize((im.width, boy - y)), (0, y))
    return out


def kisi(c: Character, yakin: bool = False):
    """Konuşanın katmanı: başı her sahnede aynı yükseklikte ve aynı boyda."""
    from . import compose
    im = compose.trim_alpha(compose.load_rgba(c.img))
    faces, known = facing.resolve(c.img, c.faces, kayit_once=True)
    taraf = c.x if c.x is not None else {"left": 0.2, "right": 0.8}.get(c.side, 0.5)
    if facing.needs_flip(faces, taraf) if known and faces != "front" else c.flip:
        im = ImageOps.mirror(im)
    omuz, orta = kafa_olc(im)
    boy = round(min(BUST_ARALIK[1], max(BUST_ARALIK[0], BAS_BOY / omuz)) * c.olcek * (SON_YAKIN if yakin else 1.0))
    im = im.resize((max(1, round(im.width * boy / im.height)), boy), Image.LANCZOS)
    y = BAS_TEPE + round(c.y_offset * config.BOX)
    im = _uzat(im, H - y)
    x = round((c.x if c.x is not None else BAS_X.get(c.side, 0.5)) * W - orta * im.width)
    return compose.CharLayer(im, x, y, c.pop)


def odak(scene: Scene) -> tuple[float, float]:
    """Arka planın kırpma odağı: yazılmadıysa konuşanın tarafına kayar."""
    if tuple(scene.focus) != (0.5, 0.5) or not scene.chars:
        return tuple(scene.focus)
    return (0.5 + {"left": -FON_KAYMA, "right": FON_KAYMA}.get(scene.chars[0].side, 0.0), 0.5)


def fon(im: Image.Image, scene: Scene) -> Image.Image:
    bg = ImageOps.fit(im.convert("RGB"), (W, H), Image.LANCZOS, centering=odak(scene))
    if scene.grayscale:
        bg = ImageOps.grayscale(bg).convert("RGB")
    if scene.blur:
        bg = bg.filter(ImageFilter.GaussianBlur(scene.blur))
    return ImageEnhance.Brightness(bg).enhance(1 - max(FON_KARART, scene.darken))


def ust_parlaklik(scene: Scene) -> float:
    """Diyalog karesinde fotoğrafın görünen parçasının (yazının arkası, başın üstü) ortalama parlaklığı, 0-255."""
    from . import compose
    g = fon(compose.load_rgba(scene.bg), scene).convert("L").resize((W // 4, H // 4))
    return float(np.asarray(g, dtype=float)[160 // 4:690 // 4].mean())


@lru_cache(maxsize=4)
def _karartma(y0: int, alt: float, ust: float = 0.0) -> Image.Image:
    """Siyah geçiş: y0'dan aşağı `alt`, 0-520 px arası yukarı doğru `ust` saydamlığına çıkar."""
    y = np.arange(H, dtype=float)
    a = np.where(y > y0, alt * (np.clip(y - y0, 0, None) / (H - y0)) ** 0.9, 0.0)
    a = np.maximum(a, np.where(y < 520, ust * (1 - y / 520), 0.0))
    maske = Image.fromarray((a * 255).astype("uint8").reshape(H, 1)).resize((W, H))
    k = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    k.putalpha(maske)
    return k


def _kanit_kutu(w: int, h: int, kirp: bool) -> tuple[int, int]:
    """Kanıtın ekrandaki ölçüsü: dikey fotoğraf ekranı doldurur; yatayın en çok üçte biri kırpılır (3:2 ve 4:3 kareye,
    16:9 ~911 px'e çıkar); kirp: false (belge, gazete, harita) olduğu gibi sığdırılır."""
    r = h / w
    if not kirp:
        k = min(W / w, 1350 / h)
        return round(w * k), round(h * k)
    if r >= KANIT_DOLDUR:
        return W, H
    return W, round(W * max(r, min(1.0, r * 1.5)))


def kanit_olcu(scene: Scene) -> tuple[int, int, float]:
    """(genişlik, yükseklik, kaynağın kaç kat büyütüldüğü); denetim.py kullanır, dosyayı çözmez."""
    with Image.open(scene.images[0]) as im:
        w, h = im.size
        if im.getexif().get(0x0112) in (5, 6, 7, 8):
            w, h = h, w
    kw, kh = _kanit_kutu(w, h, scene.kirp)
    return kw, kh, max(kw / w, kh / h)


def kanit(scene: Scene) -> Image.Image:
    from . import compose
    ph = compose.load_rgba(scene.images[0]).convert("RGB")
    if scene.grayscale:
        ph = ImageOps.grayscale(ph).convert("RGB")
    kw, kh = _kanit_kutu(ph.width, ph.height, scene.kirp)
    if kh == H:
        im = ImageOps.fit(ph, (W, H), Image.LANCZOS, centering=scene.focus).convert("RGBA")
        im.alpha_composite(_karartma(1400, 0.6, 0.25))
        return im
    zemin = ImageOps.fit(ph, (W // 6, H // 6)).filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BICUBIC)
    im = ImageEnhance.Brightness(zemin).enhance(0.42)
    parca = ImageOps.fit(ph, (kw, kh), Image.LANCZOS, centering=scene.focus)
    im.paste(parca, ((W - parca.width) // 2, max(140, KANIT_ORTA - parca.height // 2)))
    return im.convert("RGBA")


def satirlar(msg: str, boy: int = config.DIALOG_SIZE) -> tuple[list[str], int]:
    """Repliğin satırları ve puntosu: 80 punto, en çok iki dengeli satır. Elle kırım ('\\n') sığmıyorsa yok sayılır."""
    boy = YAZI_BOY if boy == config.DIALOG_SIZE else boy   # sahnede text_size yazılmadıysa tam ekranın varsayılanı
    for m in dict.fromkeys((msg, " ".join(msg.split()))):
        f, lines, kontur = text.fit_text(m, config.FONT_DIALOG, boy, YAZI_EN, 2, YAZI_KONTUR, YAZI_EN_AZ, "balanced")
        if len(lines) <= 2 and all(text._width(ln, f, kontur) <= YAZI_EN for ln in lines):
            break
    return lines, f.size


def yazi(msg: str, boy: int = config.DIALOG_SIZE) -> Image.Image:
    lines, punto = satirlar(msg, boy)
    return text.text_block("\n".join(lines), font_path=config.FONT_DIALOG, size=punto, max_w=W - 60,
                           max_lines=len(lines), stroke_ratio=YAZI_KONTUR, pitch=1.08, shadow=False,
                           shear=config.DIALOG_SHEAR, wrap="balanced", min_size=punto, soft=2.0)


def _ust(ep: Episode, scene: Scene, bas: int | None) -> Image.Image:
    from . import compose
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if scene.type == "card":
        if scene.text:
            blk = text.card_block(compose.ekran_yazisi(ep, scene.text))
            ov.alpha_composite(blk, ((W - blk.width) // 2, KART_ORTA - blk.height // 2))
    elif scene.text and scene.text_style != "none":
        blk = yazi(compose.ekran_yazisi(ep, scene.text), scene.text_size)
        _, ust, _, alt = blk.getchannel("A").getbbox() or (0, 0, 0, blk.height)
        if scene.text_y is not None:
            y = round(scene.text_y * H) - (ust + alt) // 2
        else:
            y = (bas if bas is not None else BAS_TEPE) - YAZI_BOSLUK - alt
        ov.alpha_composite(blk, ((W - blk.width) // 2, max(YAZI_UST - ust, y)))
    if ep.watermark:
        wm = compose.watermark_layer(ep.watermark)
        sagda = any((c.x if c.x is not None else BAS_X.get(c.side, 0.5)) > 0.5 for c in scene.chars)
        ov.alpha_composite(wm, (FILIGRAN_SOL if sagda else FILIGRAN[0] - wm.width, FILIGRAN[1] - wm.height))
    return ov


def build_layers(ep: Episode, scene: Scene):
    from . import compose
    chars = []
    if scene.type == "card":
        bg = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    elif scene.type == "evidence":
        bg = kanit(scene)
    else:
        bg = fon(compose.load_rgba(scene.bg), scene).convert("RGBA")
        bg.alpha_composite(_karartma(1330, 0.82, 0.35))
        son = [s for s in ep.scenes if s.type == "dialog"][-1:]
        chars = [kisi(c, yakin=bool(son) and scene is son[0]) for c in scene.chars]
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if chars:   # gövdenin altı da karartmaya girsin (uzatılan giysi ve platformun başlığı burada)
        ov.alpha_composite(_karartma(1500, 0.8))
    ov.alpha_composite(_ust(ep, scene, min((c.y for c in chars), default=None)))
    return compose.Layers(bg=bg, chars=chars, overlay=ov)


def telefon(im: Image.Image) -> Image.Image:
    """Karenin üstüne Shorts arayüzünün yaklaşık yerini çizer (yalnız ön izleme: yüz ve yazı örtülüyor mu diye).
    Yerler tahmindir; platform zaman zaman değiştirir."""
    im = im.convert("RGBA").resize((W, H))
    k = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(k)
    for i in range(5):
        d.ellipse((948, 905 + i * 172, 1042, 999 + i * 172), fill=(255, 255, 255, 150))
    d.ellipse((40, 1610, 124, 1694), fill=(255, 255, 255, 170))
    d.rounded_rectangle((148, 1630, 520, 1674), 12, fill=(255, 255, 255, 150))
    d.rounded_rectangle((560, 1616, 760, 1690), 37, fill=(255, 255, 255, 190))
    for i, w in enumerate((830, 560)):
        d.rounded_rectangle((40, 1724 + i * 58, 40 + w, 1764 + i * 58), 12, fill=(255, 255, 255, 150))
    for x in (40, 860, 970):
        d.ellipse((x, 90, x + 66, 156), fill=(255, 255, 255, 130))
    im.alpha_composite(k)
    return im.convert("RGB")
