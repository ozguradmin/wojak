"""oludeniz-kaptan-efsanesi: arka planlar ve kanıtlar (img/*.jpg kaynaklarından).

    python episodes/oludeniz-kaptan-efsanesi/gorsel.py

dalga_1.jpg  'Sea wave at Mediterranean Sea, Mersin 2016-11-20 01-2.jpg', Zeynel Cebeci, 2016, CC BY-SA 4.0; 1920 px kopya
             (özgün 4250x3035). S1-S3 fırtına anı (tur 1 MUST: sakin deniz fırtına repliğiyle çelişiyordu). Yer Mersin
             kıyısı: aynı türden yer (Akdeniz kayalık kıyısı), metinde Ölüdeniz denmez.
arka_1.jpg   'Arkada Babadağ... - panoramio.jpg', Sinan Şahin, 2015, CC BY 3.0; 1920 px kopya (özgün 4608x3456). S5,
             karttan sonra (ikinci arka plan): durgun deniz, Babadağ.
kanit_2b.jpg 'Oludeniz Lagoon in Fethiye.jpg', Tolga Kanik, 2022, CC BY-SA 4.0; 1920 px kopya (özgün 3936x2624)
kanit_2_lagun_ozgun_kirpim.jpg  'Overlooing Ölüdeniz Beach - 2014.10 - panoramio.jpg', rheins, 2014, CC BY 3.0; ÖZGÜN
             dosyadan (4576x3432) kırpım (2800,1200,4300,1960) — büyütme yok (tur 1 SHOULD).
Çıktılar: arka_dalga.jpg, arka.jpg (1080x1080), kanit_a.jpg (kanıt 1), kanit_b.jpg (son kare).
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


# S1-S3: kayalık çıkıntıya vuran köpüklü dalga (sağ kare kırpım: kaya + sıçrayan su).
im = Image.open(HERE / "dalga_1.jpg").convert("RGB")
im = im.crop((1920 - 1371, 0, 1920, 1371)).resize((1080, 1080), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(1.15)
im = ImageEnhance.Brightness(im).enhance(0.9)
im.save(HERE / "arka_dalga.jpg", quality=92)
olc(im, "arka_dalga")

# S5 (karttan sonra): denizden çam ormanlı kayalık burun ve arkada Babadağ; durgun deniz. Modern öğe yok.
im = Image.open(HERE / "arka_1.jpg").convert("RGB")
im = im.crop((0, 0, 1440, 1440)).resize((1080, 1080), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(0.33)
im = ImageEnhance.Brightness(im).enhance(1.12)
im.save(HERE / "arka.jpg", quality=92)
olc(im, "arka")

# Kanıt 1: Ölüdeniz'in kum dili; solda açık deniz, sağda dalgasız lagün. Doygunluk düşürüldü (tur 1 SHOULD).
im = Image.open(HERE / "kanit_2b.jpg").convert("RGB")
w = round(1280 * 1080 / 816)
im = im.crop((1920 - w, 0, 1920, 1280)).resize((1080, 816), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(0.58)
im = ImageEnhance.Brightness(im).enhance(1.12)
im.save(HERE / "kanit_a.jpg", quality=92)
olc(im, "kanit_a")

# Kanıt 2 (son kare): yukarıdan Ölüdeniz lagünü; kumsal ve ormanlı yamaçlar arasında dalgasız, kapalı koy.
im = Image.open(HERE / "kanit_2_lagun_ozgun_kirpim.jpg").convert("RGB")
im = im.crop((180, 60, 1500, 720))        # tur 2 SHOULD: sıkı kırpım; sol alttaki kalabalık kumsal ve yolun çoğu dışarıda
im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
im = ImageOps.autocontrast(im, cutoff=0.5)
im = ImageEnhance.Brightness(im).enhance(1.08)
im = ImageEnhance.Color(im).enhance(0.82)
im.save(HERE / "kanit_b.jpg", quality=92)
olc(im, "kanit_b")
