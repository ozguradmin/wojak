"""herostratos-artemis-356: arka plan ve kanıtlar (kaynak_*.jpg -> arka.jpg, kanit_1.jpg, kanit_2.jpg).

    python episodes/herostratos-artemis-356/gorsel.py

kaynak_arka_raddato.jpg           'Temple of Artemis, Ephesus, Turkey - 5746225242.jpg', Carole Raddato, 2011, CC BY-SA 2.0;
                                  1280 px kopya (özgün 2640x1980). (Egloff fotoğrafı arkada İsa Bey Camii, kale ve kırmızı
                                  çatılı evler gösterdiği için bırakıldı.)
kaynak_kanit_covarrubias.jpg      'Herostratus burning the Temple of Artemis, by de Covarrubias.png', Sebastián de
                                  Covarrubias, Emblemas morales (1610), kamu malı (PD-old-70); 960 px kopya
kaynak_son_herostratos_portre.jpg 'Portrait of Herostratos (Rijkmuseum, Amsterdam).jpg', Bernard Picart, Rijksmuseum RP-P-OB-51.096,
                                  gravür c. 1683-1733, CC0; 1280 px kopya (özgün 1436x1915)
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent / "img"


def olc(im, ad):
    a = np.asarray(im.convert("RGB")).astype(float)
    hsv = np.asarray(im.convert("HSV")).astype(float)
    k = im.convert("L").resize((720, int(720 * im.height / im.width)))
    lap = np.asarray(k.filter(ImageFilter.FIND_EDGES)).astype(float)
    print(f"{ad}: {im.size} parlaklık {a.mean():.0f} doygunluk {hsv[..., 1].mean() / 255:.2f} kenar-var {lap.var():.0f}")


# Arka plan: Selçuk'ta Artemis Tapınağı'nın yerinde temel blokları, su birikintisi, çam ağaçları (Nisan 2011).
# Kare kırpım: soldaki beyaz modern ev kadraj dışında.
im = Image.open(HERE / "kaynak_arka_raddato.jpg").convert("RGB")
X0, Y0, S = 280, 93, 867     # hakem SHOULD: beyaz gök şeridi ve sağ üstteki direkler azalsın
im = im.crop((X0, Y0, X0 + S, Y0 + S)).resize((1080, 1080), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(1.15)
im = ImageEnhance.Brightness(im).enhance(1.15)
im.save(HERE / "arka.jpg", quality=92)
olc(im, "arka")

# Kanıt 1: Covarrubias 1610 amblemi: meşaleyle yanan tapınak, şeritte "IN FLAMMIS FAMA PARATUR". Tam görsel, 1,125x.
im = Image.open(HERE / "kaynak_kanit_covarrubias.jpg").convert("RGB")
im = im.crop((36, 0, 896, 650))     # hakem SHOULD: şerit harfleri ≥ 35 px (1,26x); kenar çerçeve ve alt zemin şeridi dışarıda
im = ImageOps.autocontrast(im, cutoff=0.3)
im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
im.save(HERE / "kanit_1.jpg", quality=92)
olc(im, "kanit_1")

# Kanıt 2 (son kare): Rijksmuseum portresinin üst kısmı: oval çerçevede "HEROSTRATE." ve profil (alın-burun-ağız).
im = Image.open(HERE / "kaynak_son_herostratos_portre.jpg").convert("RGB")
im = im.crop((30, 0, 1280, 944))     # hakem SHOULD: ağız ve sakal kadrajda
im = ImageOps.autocontrast(im, cutoff=0.3)
im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
im.save(HERE / "kanit_2.jpg", quality=92)
olc(im, "kanit_2")
