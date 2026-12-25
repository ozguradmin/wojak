"""hasankeyf-yuruyen-turbe: torun (kasketli köylü) ve dedenin yüz varyantları.

    python episodes/hasankeyf-yuruyen-turbe/chars/uret.py

Kaynaklar (önceki bölümlerin hazır çizimleri; kıyafete dokunulmaz):
  saricicek-meteoru-2015/chars/koylu_{sakin,sok}.png   wojakland 'worker_wojak': kasketli genç köylü. A (sol), torun.
  cennet-cehennem-obrugu/chars/dede_{sakin,sok}.png    wojakland 'grandpa_wojak': gözlük, bıyık, yelek. B (sağ), dede.
Yapılanlar:
  torun_bagiran  açılmış gözler, kalkık kaşlar, dişli ve dilli açık ağız (1. replik)
  torun_konusan  küçük açık ağız (3. replik)
  (üçünde de)    kaynak çizimin kesilmiş alt göğsü geri eklendi
  torun_sok      hazır şok yüzü + iki göz altında yaş, aşağı dönük ağlayan ağız (son replik)
Dosyaların hepsi sağa bakar.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

D = Path(__file__).parent
EP = D.parents[1]
SIYAH, BEYAZ = (0, 0, 0, 255), (255, 255, 255, 255)
S = 4  # üst örnekleme


def ciz(im, is_):
    """Çizimi 4 kat büyük katmanda yapıp küçültür (kenarlar yumuşak)."""
    k = Image.new("RGBA", (im.width * S, im.height * S), (255, 255, 255, 0))
    is_(ImageDraw.Draw(k))
    im.alpha_composite(k.resize(im.size, Image.LANCZOS))


def o(*p):
    return [(x * S, y * S) for x, y in p]


def cizgi(d, w, *p, renk=SIYAH):
    d.line(o(*p), fill=renk, width=w * S, joint="curve")
    for x, y in (p[0], p[-1]):
        d.ellipse([(x - w / 2) * S, (y - w / 2) * S, (x + w / 2) * S, (y + w / 2) * S], fill=renk)


def elips(d, x0, y0, x1, y1, dolgu, w=0):
    d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=dolgu, outline=SIYAH if w else None, width=w * S)


def torun():
    sakin = Image.open(EP / "saricicek-meteoru-2015/chars/koylu_sakin.png").convert("RGBA")

    def temizle(im, kas=False):
        d = ImageDraw.Draw(im)
        d.rectangle((640, 588, 812, 634), fill=BEYAZ)          # kapalı ağız
        if kas:
            d.rectangle((545, 290, 872, 368), fill=BEYAZ)      # alın kırışığı ve düşük kaş
            d.rectangle((560, 360, 700, 438), fill=BEYAZ)      # yarı kapalı gözler
            d.rectangle((768, 360, 872, 446), fill=BEYAZ)
        return im

    a = temizle(sakin.copy(), kas=True)

    def bagir(d):
        elips(d, 672, 580, 788, 692, (60, 22, 24, 255), 9)
        d.chord([686 * S, 588 * S, 774 * S, 640 * S], 180, 360, fill=BEYAZ)
        d.line(o((688, 614), (772, 614)), fill=SIYAH, width=4 * S)
        elips(d, 700, 648, 760, 684, (200, 88, 98, 255))
        cizgi(d, 10, (560, 336), (612, 304), (672, 312))
        cizgi(d, 10, (780, 310), (824, 300), (866, 326))
        elips(d, 572, 352, 684, 442, BEYAZ, 9)
        elips(d, 774, 356, 868, 442, BEYAZ, 9)
        elips(d, 634, 380, 672, 418, SIYAH)
        elips(d, 824, 382, 858, 416, SIYAH)
    ciz(a, bagir)
    a.save(D / "torun_bagiran.png")

    b = temizle(sakin.copy())

    def konus(d):
        elips(d, 676, 594, 782, 652, (60, 22, 24, 255), 9)
        d.chord([690 * S, 602 * S, 768 * S, 630 * S], 180, 360, fill=BEYAZ)
    ciz(b, konus)
    b.save(D / "torun_konusan.png")

    c = Image.open(EP / "saricicek-meteoru-2015/chars/koylu_sok.png").convert("RGBA")
    ImageDraw.Draw(c).rectangle((702, 350, 756, 364), fill=BEYAZ)   # kaş arasında kalan iki nokta
    MAVI, KOYU = (70, 150, 235, 255), (25, 80, 170, 255)

    ImageDraw.Draw(c).rectangle((680, 580, 768, 684), fill=BEYAZ)   # "O" ağız yerine aşağı dönük, ağlayan ağız

    def yas(d):
        dis = [(652, 672), (664, 632), (694, 604), (728, 594), (762, 602), (790, 628), (800, 666), (766, 654), (728, 650), (688, 656)]
        d.polygon(o(*dis), fill=(60, 22, 24, 255))
        d.polygon(o((672, 632), (694, 606), (728, 597), (762, 604), (782, 630), (728, 622)), fill=BEYAZ)
        cizgi(d, 9, *dis, dis[0])
        cizgi(d, 4, (672, 632), (728, 622), (782, 630))
        for x, y in ((612, 470), (822, 470)):
            for ofs, w, r in ((0, 20, KOYU), (0, 13, MAVI)):
                cizgi(d, w, (x, y), (x - 3, y + 34), (x + 1, y + 66), renk=r)
    ciz(c, yas)
    c.save(D / "torun_sok.png")


def govde_ekle():
    """Kaynak bölüm göğsü 1000 px'te kesmişti; hazır çizimin geri kalan göğsünü altına ekler (motorun uzattığı çizgiler azalsın)."""
    sys.path.insert(0, str(EP / "saricicek-meteoru-2015/chars"))
    import uret as kaynak
    tam = Image.open(kaynak.K / "kaynak_isci.png")
    kesim, kaynak.Image.Image.crop = kaynak.Image.Image.crop, lambda im, kutu=None: im   # kesmeden al
    try:
        taban = kaynak.koylu_taban()
    finally:
        kaynak.Image.Image.crop = kesim
    assert taban.height > 1000 and taban.width == tam.width * 5 // 2
    for ad in ("bagiran", "konusan", "sok"):
        im = Image.open(D / f"torun_{ad}.png")
        t = taban.copy()
        t.paste(im, (0, 0))
        t.save(D / f"torun_{ad}.png")


def dede():
    for ad in ("sakin", "sok"):
        Image.open(EP / f"cennet-cehennem-obrugu/chars/dede_{ad}.png").save(D / f"dede_{ad}.png")


if __name__ == "__main__":
    torun()
    govde_ekle()
    dede()
    print("tamam")
