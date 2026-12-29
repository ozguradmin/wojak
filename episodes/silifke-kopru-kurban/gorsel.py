"""silifke-kopru-kurban: arka plan ve kanıt fotoğraflarını hazırlar.

    python episodes/silifke-kopru-kurban/gorsel.py <ham klasörü>

Ham dosyalar Wikimedia Commons'tan (tools/commons.py indir --genislik 3840); lisans ve atıf episode.yaml'da.
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

IMG = Path(__file__).resolve().parent / "img"
IMG.mkdir(exist_ok=True)
HAM = Path(sys.argv[1])


def kaydet(ham, ad, kutu, boy, renk=1.0, parlak=1.0, kontrast=1.0):
    im = ImageOps.exif_transpose(Image.open(HAM / ham)).convert("RGB").crop(kutu)
    im = im.resize((round(im.width * boy / im.height), boy), Image.LANCZOS)
    for f, v in ((ImageEnhance.Color, renk), (ImageEnhance.Brightness, parlak), (ImageEnhance.Contrast, kontrast)):
        im = f(im).enhance(v)
    im.save(IMG / ad, quality=90)
    print(ad, im.size)


kaydet("h12.jpg", "arka.jpg", (900, 610, 2560, 2300), 1920, renk=0.95, parlak=1.2)     # korkuluk ve yayalar kırpıldı
kaydet("h1.jpg", "kanit_1.jpg", (560, 250, 1320, 1600), 1920, parlak=1.05)
kaydet("h7.jpg", "kanit_2.jpg", (1720, 835, 2664, 2513), 1920, parlak=1.35)           # boru ve korkuluk kırpıldı
kaydet("h6.jpg", "kanit_3.jpg", (1350, 480, 2090, 1795), 1920, parlak=1.05)            # korkuluk ve araçlar kırpıldı
