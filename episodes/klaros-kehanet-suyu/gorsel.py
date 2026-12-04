"""Klaros kehaneti görselleri: arka plan ve iki kanıt (kaynaklar img/*_aday*.jpg, img/kanit_2_poussin.jpg; Commons).

arka.jpg    : Carole Raddato 'Column drums of the Temple of Apollo, Claros' (CC BY-SA 2.0), 1280x854. Kare kırpım
              (180-1034), 1080'e büyütme, renk 0,85, parlaklık 0,95. Bulanıklığı renderer verir (blur).
kanit_1.jpg : J. Paul Getty Museum 'Bust of Germanicus, front - Getty Museum (2021.66)' (CC0), 1920 px sürüm.
              Baş ve boyun kırpıldı (240,160)-(1680,1248), 1080x816'ya küçültme (0,75x). Tur 1'de Klaros fotoğrafı arka
              planın tekrarı, tur 2'de Tacitus 1884 kitap sayfası telefonda okunmaz bulundu; ikisi de değiştirildi.
kanit_2.jpg : Nicolas Poussin 'The Death of Germanicus' (1627, kamu malı), Google Art Project sürümü (1920 px).
              Yalnız ölüm yatağı grubu kırpıldı (800,380)-(1600,984): sağdaki çocuk figürleri kadraj dışında.
              Tablo telefonda karanlık: gama 0,8 + parlaklık 1,25.
Çalıştır: python episodes/klaros-kehanet-suyu/gorsel.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

D = Path(__file__).parent / "img"


def olc(im, ad):
    a = np.asarray(im.convert("RGB")).astype(float) / 255
    mx, mn = a.max(axis=2), a.min(axis=2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0).mean()
    g = im.convert("L").resize((720, int(720 * im.height / im.width)))
    lap = np.asarray(g.filter(ImageFilter.FIND_EDGES)).astype(float).var()
    print(f"{ad}: {im.size} parlaklık {np.asarray(im.convert('L')).mean():.0f} doygunluk {sat:.2f} kenar var {lap:.0f}")


def arka():
    im = Image.open(D / "arka_aday1.jpg").convert("RGB").crop((180, 0, 1034, 854)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(0.85)
    im = ImageEnhance.Brightness(im).enhance(0.95)
    im.save(D / "arka.jpg", quality=92)
    olc(im, "arka")


def kanit_1():
    im = Image.open(D / "germanicus_bust_getty.jpg").convert("RGB").crop((240, 160, 1680, 1248))
    im = im.resize((1080, 816), Image.LANCZOS)
    im.save(D / "kanit_1.jpg", quality=92)
    olc(im, "kanit_1")


def kanit_2():
    im = Image.open(D / "kanit_2_poussin.jpg").convert("RGB").crop((800, 380, 1600, 984))
    im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
    lut = [round(255 * (i / 255) ** 0.8) for i in range(256)] * 3
    im = im.point(lut)
    im = ImageEnhance.Brightness(im).enhance(1.25)
    im.save(D / "kanit_2.jpg", quality=92)
    olc(im, "kanit_2")


if __name__ == "__main__":
    arka()
    kanit_1()
    kanit_2()
