"""silifke-goksu-imparator-1190 görselleri (kaynaklar img/kaynak/ altında; lisanslar episode.yaml sources'ta).

arka.jpg    : 'KilGöksu04.jpg' (Ziegler175, 2004, CC BY-SA 3.0) — Göksu vadisi, Toroslar. Soldaki toprak yollar atılsın
              diye sağ kısımdan kare kırpım; renk Color 0.95, Brightness 1.20 (tur 2 SHOULD: sol kenardaki toprak yol izi dışarıda, doygunluk biraz yukarı) (kaynak koyu: parlaklık ~96 -> ~115).
kanit_1.jpg : 'Gedenkstein Barbarossa Göksu02.jpg' (Ingeborg Simon, 2012, CC BY-SA 3.0), özgün 3456x4404 —
              levhanın Türkçe 8 satırı, Almanca bloğa girmeden tam satırda;
              904x485 kırpım -> 1080x579 (tur 1, iki hakem MUST: okunurluk; büyük harf ~32 px) -> 1080x816.
kanit_2.jpg : 'Sächsische Weltchronik- Barbaross ertrinkt im Fluss Saleph-Crop-WUS04509.jpg' (Sächsische Weltchronik,
              Kuzey Almanya, 14. yy ilk çeyreği; Staatsbibliothek zu Berlin, Ms. germ. fol. 129; fotoğraf Wuselig, CC0;
              eser PD-old-100-expired) — metin satırı + altın çerçeveli minyatür; 1080x720.
"""
from pathlib import Path

from PIL import Image, ImageEnhance

D = Path(__file__).parent / "img"
K = D / "kaynak"


def arka():
    im = Image.open(K / "kilgoksu04.jpg").convert("RGB")
    w, h = im.size
    x0 = 800
    s = min(w - x0, h)
    im = im.crop((x0, h - s, x0 + s, h)).resize((1280, 1280), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.95)
    im = ImageEnhance.Brightness(im).enhance(1.20)
    im.save(D / "arka.jpg", quality=92)


def kanit_1():
    im = Image.open(K / "anit_yakin_orj.jpg").convert("RGB")
    im = im.crop((1288, 1215, 2192, 1700)).resize((1080, 579), Image.LANCZOS)
    im.save(D / "kanit_1.jpg", quality=92)


def kanit_2():
    im = Image.open(K / "swc_crop.jpg").convert("RGB")
    w, h = im.size
    # minyatür + kıyıdaki insanlar
    # üstte metin satırı tam; sağ üst köşede bir üst satırın harf uçları kalır (sayfa eğik; kesmek minyatürü keser)
    x0, y0, x1, y1 = 120, 0, 1800, 1120
    im = im.crop((x0, y0, x1, y1)).resize((1080, 720), Image.LANCZOS)
    im.save(D / "kanit_2.jpg", quality=92)


if __name__ == "__main__":
    arka()
    kanit_1()
    kanit_2()
    print("tamam")
