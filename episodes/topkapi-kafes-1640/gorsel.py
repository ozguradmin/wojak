"""topkapi-kafes-1640 görselleri: arka plan ve iki kanıt (kaynaklar img/ içinde)."""
from pathlib import Path
from PIL import Image, ImageEnhance

IMG = Path(__file__).parent / "img"


def arka():
    im = Image.open(IMG / "arka_1.jpg").convert("RGB")      # 1280x852, Dosseman CC BY-SA 4.0
    im = im.crop((0, 0, 852, 852))                          # sağdaki patlak pencereler dışarıda
    im = im.point(lambda v: round(255 * (v / 255) ** 0.68))   # gama: koyu oda aydınlanır
    im = ImageEnhance.Color(im).enhance(1.6)
    im.resize((1080, 1080), Image.LANCZOS).save(IMG / "arka.jpg", quality=92)


def kanit_1():
    """Kapıdağlı serisi Sultan İbrahim portresi (PD-art): sarıktan ellere, 1080x816."""
    im = Image.open(IMG / "aday_ibrahim1.jpg").convert("RGB")  # 960x1393
    im = im.crop((0, 120, 960, 847))
    im.resize((1080, 816), Image.LANCZOS).save(IMG / "kanit_1.jpg", quality=92)


def kanit_2():
    """de Jode gravürü (CC0), 1920 px kopya: alt yarı + Latince alt yazı, yazı satırları tam; 1080x816."""
    im = Image.open(IMG / "kanit_portre_1920.jpg").convert("RGB")  # 1920x2622
    x0, x1 = 335, 1575
    olcek = 1080 / (x1 - x0)
    alt_bosluk = 28                                # yazının altına kâğıt payı (çıkış pikseli)
    y1 = 2434                                      # 2. alt yazı satırının altı, 'excudit' satırından önce
    y0 = y1 - round((816 - alt_bosluk) / olcek)
    govde = im.crop((x0, y0, x1, y1)).resize((1080, 816 - alt_bosluk), Image.LANCZOS)
    # kâğıt payı: iki alt yazı satırı arasındaki boş kâğıt şeridi (y 2370-2382) tekrar edilir, düz bant değil
    serit = im.crop((x0, 2370, x1, 2382)).resize((1080, round(12 * olcek)), Image.LANCZOS)
    tuval = Image.new("RGB", (1080, 816))
    tuval.paste(govde, (0, 0))
    y = 816 - alt_bosluk
    while y < 816:
        tuval.paste(serit, (0, y)); y += serit.height
    tuval.save(IMG / "kanit_2.jpg", quality=92)
    return (x0, y0, x1, y1), round(olcek, 3)


if __name__ == "__main__":
    arka(); kanit_1(); print(kanit_2())
