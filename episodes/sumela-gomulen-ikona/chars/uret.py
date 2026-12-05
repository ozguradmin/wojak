"""sumela-gomulen-ikona: hazır kıyafetli iki karakter ve ters köşe yüz varyantı.

    python episodes/sumela-gomulen-ikona/chars/uret.py

Kaynaklar (kaynak/ altında, indirildiği gibi; şeffaf kenarı kırpılmış):
  kesis_kaynak.png     HF clayshoaf/Wojaks 5_Doomer/13969 "Orthodox Doomer", 1139x1400: siyah başlık örtüsü,
                       kahverengi sakal, haç; gözler sağa bakar.
  asker_kaynak.png     wojakland "Ottoman Wwi Wojak" (ottoman_wwi_wojak.png), 788x884: haki kabalak, bıyık,
                       haki ceket; gözler sağa bakar.
Yapılanlar:
  - kesis_sakin = kaynak (kontur opak); haçın açık gri ipi (telefonda kulaklık teli gibi okunuyordu) koyu kahveye
    boyanır; 1180 px yüksekliğe indirilir.
  - asker_sakin: kabalaktaki hilal arması silinir (kabalağın kendi rengiyle); başka dokunulmaz.
  - asker_sok: aynı kutu; iri yuvarlak gözler, küçük göz bebekleri, iç uçları kalkık kaşlar, bıyığın altında
    "O" ağız, yüzün önünde üç ter damlası (tuval sağa 70 px genişletilir).
Çizim yardımcıları kasikci-elmasi/chars/uret.py'den.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
KAYNAK = HERE / "kaynak"
_spec = importlib.util.spec_from_file_location("k_uret", ROOT / "episodes/kasikci-elmasi/chars/uret.py")
K = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(K)
sil, kutu, poly_mask, Cizim, ter, kontur_sabitle = K.sil, K.kutu, K.poly_mask, K.Cizim, K.ter, K.kontur_sabitle
WHITE, BLACK = K.WHITE, K.BLACK
KABALAK = (187, 170, 135)


def kaydet(im, ad):
    out = HERE / f"{ad}.png"
    im.save(out, optimize=True)
    print(f"-> {out.relative_to(ROOT)}  {im.width}x{im.height}")


def kesis():
    im = kontur_sabitle(Image.open(KAYNAK / "kesis_kaynak.png").convert("RGBA"))
    a = np.array(im).astype(np.int32)
    rgb = a[..., :3]
    ip = poly_mask(im.size, kutu(200, 840, 720, 1300)) & (rgb.max(-1) - rgb.min(-1) < 25) & (rgb.min(-1) > 110) \
        & (rgb.max(-1) < 245) & (a[..., 3] > 0)
    a[ip, :3] = (92, 58, 34)
    im = Image.fromarray(a.astype(np.uint8))
    k = 1180 / im.height
    return im.resize((round(im.width * k), 1180), Image.LANCZOS)


def asker_temel():
    im = kontur_sabitle(Image.open(KAYNAK / "asker_kaynak.png").convert("RGBA"))
    a = np.array(im).astype(np.int32)
    m = poly_mask(im.size, kutu(480, 90, 630, 215))
    zeytin = m & (a[..., 1] - a[..., 2] > 45) & (a[..., 3] > 0)
    a[zeytin, :3] = KABALAK
    im = Image.fromarray(a.astype(np.uint8))
    tuval = Image.new("RGBA", (im.width + 70, im.height), (0, 0, 0, 0))
    tuval.paste(im, (0, 0))
    return tuval


def asker_sok(im):
    # sol göz: kabalak kenarının siyah çizgisini koruyarak altını temizle (sütun sütun)
    # kenar çizgisinin ölçülen orta yüksekliği (x -> y), asker_sakin.png
    xs = [360, 370, 380, 390, 400, 410, 420, 430, 440, 450, 460, 470, 480, 490, 500]
    ys = [395, 401, 405, 406, 407.5, 410, 411, 412, 414, 417, 420.5, 423.5, 424.5, 425, 425.5]
    a = np.array(im)
    for x in range(366, 492):
        y0 = int(np.interp(x, xs, ys)) + 5
        a[y0:479, x] = (255, 255, 255, 255)
    im = Image.fromarray(a)
    im = sil(im, kutu(592, 430, 676, 486), tol=-1)
    c = Cizim(im, seed=5)
    c.elips(433, 462, 40, 31, dolgu=WHITE, w=4.6)
    c.elips(636, 466, 34, 30, dolgu=WHITE, w=4.6)
    c.elips(441, 464, 6.5, 6.5, dolgu=BLACK)
    c.elips(643, 467, 6.0, 6.0, dolgu=BLACK)
    c.elips(546, 706, 15, 19, dolgu=(60, 20, 20, 255), w=4.6)
    return ter(c.im, [(790, 430, 15), (808, 505, 14), (796, 580, 12)])


if __name__ == "__main__":
    kaydet(kesis(), "kesis_sakin")
    t = asker_temel()
    kaydet(t, "asker_sakin")
    kaydet(asker_sok(t.copy()), "asker_sok")
