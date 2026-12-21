"""bursa-karagoz-hacivat: arka plan ve kanıt kırpımları (kaynaklar img/kaynak_*.jpg, tools/commons.py ile indirildi).

    python episodes/bursa-karagoz-hacivat/gorsel.py

  arka.jpg     Gazi Orhan Camii son cemaat yeri revakı (Dosseman, CC BY-SA 4.0): kare kırpım x 250-1200, y 0-950
               (alttaki ziyaretçi, korkuluk, bayrak, tabela dışarıda), 1080'e büyütme, kemer altındaki 3 küçük lamba
               yerel bulanık yamayla örtüldü, Color/Brightness düzeltmesi.
  kanit_1.jpg  Bursa Çekirge'deki Karagöz ve Hacivat Anıtı (Dosseman, CC BY-SA 4.0): 1080x816, alttaki lamba dışarıda,
               açık gökyüzü ~%10 karartıldı.
  kanit_2.jpg  British Museum'daki deri Karagöz ve Hacivat tasvirleri (Daderot, CC0): baştan dize 1080x816, envanter
               yazısı dışarıda.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

D = Path(__file__).resolve().parent / "img"


def olc(im, ad):
    a = np.asarray(im.convert("RGB")).astype(float) / 255
    mx, mn = a.max(-1), a.min(-1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0).mean()
    g = np.asarray(im.convert("L").resize((720, round(720 * im.height / im.width)))).astype(float)
    lap = (g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]).var()
    print(f"{ad}: {im.size}  parlaklık {np.asarray(im.convert('L')).mean():.0f}  doygunluk {sat:.2f}  Laplace(720) {lap:.0f}")


def arka():
    im = Image.open(D / "kaynak_arka_1.jpg").convert("RGB").crop((250, 0, 1200, 950)).resize((1080, 1080), Image.LANCZOS)
    # tur 1 görsel SHOULD 3: Osmanlı gergi demirlerine sonradan takılmış küçük lambalar (kemer altında) yerel
    # bulanık yamayla örtülür; gergi demirleri tarihî yapının parçası, kalır.
    for kutu in [(462, 812, 578, 866), (228, 896, 306, 940), (88, 936, 166, 982)]:
        x0, y0, x1, y1 = kutu
        bolge = im.crop((x0 - 20, y0 - 20, x1 + 20, y1 + 20)).filter(ImageFilter.GaussianBlur(12))
        im.paste(bolge.crop((20, 20, 20 + x1 - x0, 20 + y1 - y0)), (x0, y0))
    im = ImageEnhance.Color(im).enhance(0.72)
    im = ImageEnhance.Brightness(im).enhance(1.0)
    im.save(D / "arka.jpg", quality=92)
    olc(im, "arka")
    olc(im.filter(ImageFilter.GaussianBlur(1.7)), "arka (blur 1.7)")


def kanit_1():
    im = Image.open(D / "kaynak_kanit1_1.jpg").convert("RGB").crop((200, 0, 1640, 1088)).resize((1080, 816), Image.LANCZOS)
    # tur 1 görsel SHOULD 2: patlak beyaz gökyüzü ~%10 karartılır (yalnız açık pikseller; figürlere dokunulmaz)
    a = np.asarray(im).astype(float)
    lum = a.mean(-1, keepdims=True)
    k = np.clip((lum - 185) / 50, 0, 1)
    im = Image.fromarray(np.clip(a * (1 - 0.10 * k), 0, 255).astype(np.uint8))
    im.save(D / "kanit_1.jpg", quality=92)
    olc(im, "kanit_1")


def kanit_2():
    im = Image.open(D / "kaynak_kanit2_1.jpg").convert("RGB").crop((0, 110, 1920, 1561)).resize((1080, 816), Image.LANCZOS)
    im.save(D / "kanit_2.jpg", quality=92)
    olc(im, "kanit_2")


if __name__ == "__main__":
    arka()
    kanit_1()
    kanit_2()
