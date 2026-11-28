from __future__ import annotations
"""en-titan-novel-1898 gorselleri:  python episodes/en-titan-novel-1898/gorsel.py

Kaynaklar (hepsi kamu mali, Commons ham sayfasi / bilgi ile dogrulandi):
  arka.jpg  <- kaynak/arka_campania_1920.jpg ("RMS Campania.jpg", LOC fotokrom {{LOC-pchrom}}, 1890-1905, PD; 1920 px; 1890'lar liner, 1898 sahneleri icin donem uyumlu):
               x=360'tan 1425 px'lik kare kirpim 1080'e kucultulur; renk 0,75, parlaklik 0,74.
  ev_1.jpg  <- kaynak/kanit1_survivors_carpathia_1920.jpg ("Survivors of TITANIC on CARPATHIA.png", Bain News Service / LOC ggbain.11211, Nisan 1912, {{PD-1923}}; 1920 px):
               plaka cercevesi disari kirpildi (50,45,1870,1328; alt serit ve gri plaka kenari atildi) -> 1080 genislik; autocontrast.
  ev_2.jpg  <- kaynak/son_futility_1898_cover.png ("Futility by Morgan Robertson - cover.png", 1898, PD; Google Books taramasi, 960 px):
               cerceveli resim + yazar adi: (115,95,955,730) 840x635 -> 1080x816. Yalniz kirpim ve hafif otomatik kontrast.
"""
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"
K = IMG / "kaynak"

a = Image.open(K / "arka_campania_1920.jpg").convert("RGB")
a = a.crop((360, 0, 360 + a.height, a.height)).resize((1080, 1080), Image.LANCZOS)
a = ImageEnhance.Brightness(ImageEnhance.Color(a).enhance(0.75)).enhance(0.74)
a.save(IMG / "arka.jpg", quality=93)

e1 = Image.open(K / "kanit1_survivors_carpathia_1920.jpg").convert("RGB").crop((50, 45, 1870, 1328))
e1 = e1.resize((1080, round(1080 * e1.height / e1.width)), Image.LANCZOS)
e1 = ImageOps.autocontrast(e1, cutoff=0.5)
e1.save(IMG / "ev_1.jpg", quality=95)

e2 = Image.open(K / "son_futility_1898_cover.png").convert("RGB").crop((115, 95, 955, 730)).resize((1080, 816), Image.LANCZOS)
e2 = ImageEnhance.Brightness(ImageEnhance.Contrast(e2).enhance(1.05)).enhance(1.5)
e2.save(IMG / "ev_2.jpg", quality=95)
