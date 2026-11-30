"""manisa-aglayan-kaya: arka plan ve iki kanıt (kaynaklar img/kaynak_*.jpg, Wikimedia Commons).

    python episodes/manisa-aglayan-kaya/gorsel.py

arka.jpg     'Ağlayan Kaya - 08.jpg' (Ğ harfi, CC0): Ağlayan Kaya çevresinde Spil Dağı yamacı. Kare kırpım (1920'lik küçük resimden; sol üstteki patlak gökyüzü çoğunlukla, alttaki yol,
             duvar ve arabalar, sağ üstteki daldaki poşet dışarıda), Color 1,25, Contrast 1,18, Brightness 0,93 (kaynak puslu ve soluk).
kanit_1.jpg  'Penny Magazine 1833 041 Statue of Niobe.jpg' (kamu malı): Niobe heykelinin 1833 gravürü, üst kısım
             1080x816'ya kırpıldı ve büyütüldü; yalnız autocontrast.
kanit_2.jpg  'The Weeping Rock in Mount Sipylus ... (18982976930).jpg' (Carole Raddato, CC BY-SA 2.0): Ağlayan Kaya,
             sol alttaki bina köşesi ve tel dışarıda kalacak biçimde kırpıldı.
"""
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

IMG = Path(__file__).resolve().parent / "img"


def arka():
    im = Image.open(IMG / "kaynak_arka_a08_1920.jpg").convert("RGB")   # 1920x1440 küçük resim (1280'lik kırpımın 1,5 katı)
    im = im.crop((500, 240, 1500, 1240)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.25)
    im = ImageEnhance.Contrast(im).enhance(1.18)
    im = ImageEnhance.Brightness(im).enhance(0.93)
    im.save(IMG / "arka.jpg", quality=92)


def kanit_1():
    im = Image.open(IMG / "kaynak_kanitB_penny.jpg").convert("RGB")
    w = im.width
    h = round(w * 816 / 1080)
    im = im.crop((0, 0, w, h)).resize((1080, 816), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im.save(IMG / "kanit_1.jpg", quality=92)


def kanit_2():
    im = Image.open(IMG / "kaynak_kanitA_1898.jpg").convert("RGB")
    im = im.crop((190, 30, 1280, 760))
    h = round(1080 * im.height / im.width)
    im = im.resize((1080, h), Image.LANCZOS)
    im.save(IMG / "kanit_2.jpg", quality=92)


if __name__ == "__main__":
    arka()
    kanit_1()
    kanit_2()
    for f in ("arka.jpg", "kanit_1.jpg", "kanit_2.jpg"):
        print(f, Image.open(IMG / f).size)
