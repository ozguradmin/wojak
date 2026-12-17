"""Arka plan ve kanıtlar (kaynaklar img/ altında, Commons; lisanslar episode.yaml sources'ta)."""
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
D = '/workspace/wojak/episodes/bergama-kizil-avlu/img/'

def olc(im, ad):
    a = np.asarray(im.convert('RGB').resize((720, int(720 * im.height / im.width)))).astype(float)
    hsv = np.asarray(im.convert('RGB').convert('HSV')).astype(float)
    g = np.asarray(im.convert('L').resize((720, int(720 * im.height / im.width)))).astype(float)
    lap = np.abs(g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]).var()
    print(f'{ad}: {im.size} parlaklik {g.mean():.0f} doygunluk {hsv[..., 1].mean() / 255:.2f} laplace {lap:.0f}')

# arka plan: Antoloji 2020, iki tuğla kule; kare kırpım, renk 0,45, parlaklık 0,95
bg = Image.open(D + 'antoloji1.jpg').convert('RGB').crop((240, 0, 1680, 1440)).resize((1080, 1080), Image.LANCZOS)
bg = ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(0.45)).enhance(0.95)
bg.save(D + 'arka.jpg', quality=92); olc(bg, 'arka')

# kanıt 1: Mark Landon 1991, ana salondaki kült heykeli kaidesi ve ortasındaki boşluk; sıkı kırpım, üstteki ziyaretçiler dışarıda
k1 = Image.open(D + 'kaide_1991.jpg').convert('RGB')
k1 = k1.crop((380, 1280, 1700, 1280 + int(1320 * 816 / 1080))).resize((1080, 816), Image.LANCZOS)
k1 = ImageEnhance.Color(k1).enhance(0.9)
k1.save(D + 'kanit_1.jpg', quality=92); olc(k1, 'kanit_1')

# kanıt 2 (son kare): Kızıl Avlu planı (Klaus-Peter Simon 2011, Wild 1981 ve Hoffmann 2005'e göre), özgün 1618 px.
# Kaide çevresi sıkı kırpıldı (170x128 px): taralı kare kaide, içinde boşluk, soldan merdivenle (kısa dik çizgiler) kaideye
# giren kahverengi çift çizgi = yer altı geçidi ("Unterirdische Anlage"). Telefonda okunsun diye 6,35 kat LANCZOS büyütüldü
# ve her piksel planın kendi renk paletine oturtuldu (çizgiler keskin kalır); Bizans duvarları (kırmızı) ve su havuzu
# (mavi kesikli) soluklaştırıldı, geçit koyulaştırıldı. Geometriye dokunulmadı.
pl = Image.open(D + 'plan_grundriss.png').convert('RGB').crop((676, 177, 846, 305))
up = np.asarray(pl.resize((1080, 815), Image.LANCZOS)).astype(float)
pal = np.array([(255, 255, 255), (0, 0, 0), (128, 0, 0), (153, 102, 51), (0, 71, 255), (64, 64, 64), (96, 96, 96), (128, 128, 128), (160, 160, 160), (190, 190, 190), (220, 220, 220)], float)
yeni = np.array([(250, 248, 242), (25, 25, 25), (226, 196, 192), (120, 66, 20), (176, 196, 238), (70, 70, 70), (95, 95, 95), (130, 130, 130), (170, 170, 170), (215, 215, 212), (250, 248, 242)], float)
d = ((up[:, :, None, :] - pal[None, None]) ** 2).sum(-1)
k = d.argmin(-1)
from scipy import ndimage as ndi
kah = ndi.binary_dilation(k == 3, iterations=3)
k[kah & (k == 0)] = 3
out = yeni[k].astype(np.uint8)
k2 = Image.fromarray(out).filter(ImageFilter.MedianFilter(3))
k2 = k2.resize((1080, 816), Image.LANCZOS)
k2.save(D + 'kanit_2.jpg', quality=93); olc(k2, 'kanit_2')
