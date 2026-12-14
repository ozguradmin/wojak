"""nemrut-kral-mezari: arka plan ve kanıtlar (kaynak_*.jpg -> arka.jpg, kanit_1.jpg, kanit_2.jpg).

    python episodes/nemrut-kral-mezari/gorsel.py

kaynak_arka_gagnon12.jpg   'Nemrut Dağı 12.jpg', Bernard Gagnon, 2014, CC BY-SA 3.0; 1920 px kopya (özgün 4953x3302).
                           Doğu terası: yere düşmüş dev taş başlar, arkada kırma taş tümülüs. Turist, korkuluk, tabela yok.
kaynak_nomos_yazit.jpg     'NemrudInschriftDetail.jpg', Klaus-Peter Simon, 2011, CC BY-SA 3.0; 1920 px kopya (özgün 5184x3456).
                           Nomos yazıtından ayrıntı, batı terası, heykellerin arkası.
kaynak_tumulus_simon.jpg   'NemrudWestDexiosissockel.jpg', Klaus-Peter Simon, 2011, CC BY-SA 3.0; 1920 px kopya
                           (özgün 5106x3192). Batı terasından tümülüsün tamamı.
(kaynak_yedek_gagnon13/14.jpg kullanılmadı: arka planla aynı fotoğrafçı, gün ve açı.)
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent / "img"


def olc(im, ad, blur=0.0):
    a = np.asarray(im.convert("RGB")).astype(float)
    hsv = np.asarray(im.convert("HSV")).astype(float)
    k = im.convert("L").resize((720, int(720 * im.height / im.width)))
    if blur:
        k = k.filter(ImageFilter.GaussianBlur(blur * 720 / 1080))
    lap = np.asarray(k.filter(ImageFilter.FIND_EDGES)).astype(float)
    print(f"{ad}: {im.size} parlaklık {a.mean():.0f} doygunluk {hsv[..., 1].mean() / 255:.2f} kenar-var {lap.var():.0f}"
          + (f" (blur {blur})" if blur else ""))


# Arka plan: kare kırpım; sağda sakallı dev baş, solda küçük baş ve bloklar, arkada tümülüs (gök kadraj dışında).
im = Image.open(HERE / "kaynak_arka_gagnon12.jpg").convert("RGB")
X0, Y0, S = 660, 0, 1240     # görsel hakem SHOULD: sol üst gök üçgeni dışarıda
im = im.crop((X0, Y0, X0 + S, Y0 + S)).resize((1080, 1080), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(RENK := 0.88)
im = ImageEnhance.Brightness(im).enhance(PARLAK := 0.92)
im.save(HERE / "arka.jpg", quality=92)
olc(im, "arka")
for b in (2.2,):
    olc(im, "arka", b)

# Kanıt 1 (nerede): tümülüsün tamamı; alttaki yeni beyaz plaka sırası kadraj dışında, gök biraz yumuşatıldı.
# (Tur 1: Kapoutsis'in taş başı çıkarıldı; Commons açıklaması Apollo, kategorisi Antiochos diyordu.)
im = Image.open(HERE / "kaynak_tumulus_simon.jpg").convert("RGB")
im = im.crop((200, 20, 1720, 800)).resize((1080, 554), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(0.85)
im.save(HERE / "kanit_1.jpg", quality=92)
olc(im, "kanit_1")

# Kanıt 2 (son kare): Nomos yazıtından ayrıntı (batı terası, heykellerin arkası), tam kare.
im = Image.open(HERE / "kaynak_nomos_yazit.jpg").convert("RGB")
im = ImageOps.autocontrast(im, cutoff=0.3).resize((1080, 720), Image.LANCZOS)
im.save(HERE / "kanit_2.jpg", quality=92)
olc(im, "kanit_2")
