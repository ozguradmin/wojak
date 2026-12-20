"""assos-et-yiyen-tas: karakterler hazır PNG'lerden.

    python episodes/assos-et-yiyen-tas/chars/uret.py

  kiz_sakin.png  <- assets/kit/prenses_genc/sakin.png  (A, solda; dosya sola bakar, motor aynalar). Tur 1 görsel hakem
                    SHOULD: yanaktaki gradyanlı (airbrush) allık silindi (şok varyantında da yok, ikisi tutarlı), dudak tek
                    düz renge çekildi; kontur ve göz dokunulmadı.
  kiz_sok.png    <- assets/kit/prenses_genc/korku.png  (A, aynı kutu, ters köşe yüzü; birebir kopya)
  usta_terli.png <- episodes/hipodrom-nika-532/chars/uyaran_terli.png  (B, sağda; wojakland "Medieval 2 Wojak", koyu
                    kahve takke, zeytin tunik, endişeli ağız + 2 ter damlası). Tur 1 SHOULD: yumuşak kenarlar için
                    UnsharpMask(2,60,2).
"""
import shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
KIT = ROOT / "assets/kit/prenses_genc"
USTA = ROOT / "episodes/hipodrom-nika-532/chars/uyaran_terli.png"

YUZ = (380, 520, 1240, 1180)   # yüz kutusu (tam boy koordinat): allık ve dudak yalnız burada aranır
DUDAK = (150, 62, 72)


def kiz_sakin():
    im = Image.open(KIT / "sakin.png").convert("RGBA")
    a = np.array(im).astype(np.int32)
    x0, y0, x1, y1 = YUZ
    r = a[y0:y1, x0:x1]
    R, G, B, A = r[..., 0], r[..., 1], r[..., 2], r[..., 3]
    parlak = (R + G + B) / 3
    pembe = (R - G > 6) & (R - B > 0) & (A > 0)
    allik = (pembe & (parlak > 150)) | ((r[..., :3].min(-1) > 185) & (A > 0))  # allık gradyanı ve gri kalıntısı
    dudak = pembe & (parlak <= 150) & (R > 90)  # koyu kırmızı-pembe: dudak
    r[allik, :3] = 255
    r[dudak, :3] = DUDAK
    a[y0:y1, x0:x1] = r
    Image.fromarray(a.astype(np.uint8)).save(HERE / "kiz_sakin.png")
    print("kiz_sakin: allık", int(allik.sum()), "px beyaz, dudak", int(dudak.sum()), "px düz")


def usta():
    im = Image.open(USTA).convert("RGBA")
    im.filter(ImageFilter.UnsharpMask(2, 60, 2)).save(HERE / "usta_terli.png")


if __name__ == "__main__":
    kiz_sakin()
    shutil.copyfile(KIT / "korku.png", HERE / "kiz_sok.png")
    usta()
