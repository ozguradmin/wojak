"""kutahya-aizanoi-fiyat-duvari: arka plan ve kanıt fotoğraflarını hazırlar.

    python episodes/kutahya-aizanoi-fiyat-duvari/gorsel.py <ham klasörü>

Ham dosyalar Wikimedia Commons'tan (tools/commons.py indir --genislik 3840); lisans ve atıf episode.yaml'da.
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

IMG = Path(__file__).resolve().parent / "img"
IMG.mkdir(exist_ok=True)
HAM = Path(sys.argv[1])


def kaydet(ham, ad, kutu, boy, renk=1.0, parlak=1.0, kontrast=1.0, oto=False, sicak=False):
    im = ImageOps.exif_transpose(Image.open(HAM / ham)).convert("RGB").crop(kutu)
    if oto:
        im = ImageOps.autocontrast(im, cutoff=0.5, preserve_tone=True)
    if sicak:                                              # 1993 dia taraması mavi; taşın kendi sıcak grisine çekildi
        r, gg, b = im.split()
        im = Image.merge("RGB", (r.point(lambda v: min(255, v * 1.05)), gg, b.point(lambda v: v * 0.88)))
    im = im.resize((round(im.width * boy / im.height), boy), Image.LANCZOS)
    for f, v in ((ImageEnhance.Color, renk), (ImageEnhance.Brightness, parlak), (ImageEnhance.Contrast, kontrast)):
        im = f(im).enhance(v)
    im.save(IMG / ad, quality=90)
    print(ad, im.size)


kaydet("ferman.jpg", "arka.jpg", (0, 60, 3700, 2430), 1920, renk=0.95, parlak=1.24, kontrast=0.82, sicak=True)
kaydet("b2342.jpg", "kanit_1.jpg", (420, 520, 1920, 3187), 1920, oto=True, kontrast=1.15)
kaydet("b2341.jpg", "kanit_2.jpg", (330, 180, 2624, 4256), 1920, parlak=1.05)
kaydet("b2340.jpg", "kanit_3.jpg", (330, 0, 1767, 2555), 1920)
