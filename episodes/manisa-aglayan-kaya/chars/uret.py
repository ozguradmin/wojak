"""manisa-aglayan-kaya: hazır kıyafetli iki karakter ve ters köşe yüz varyantı.

    python episodes/manisa-aglayan-kaya/chars/uret.py

Kaynaklar (kaynak/ altında, önceki bölümlerden kopyalandı):
  koylu_kaynak.png   wojakland "Peasant Wojak" (https://wojakland.com/gmedia/peasant_wojak-png/); kara takke, kahverengi
                     tunik. Videoda adsız bir Spil çobanı (A, solda). Temizleme antakya-kharonion-veba/chars/uret.py'deki
                     koylu_sakin() ile aynen yapılır (o işlev çağrılır).
  gezgin2_kaynak.png wojakland "Roman Crying Wojak"; saç bandı, kırmızı pelerin. Videoda adsız bir gezgin (B, sağda).
                     Sakin yüz hierapolis-cehennem-kapisi/chars/uret.py'deki gezgin2_sakin() ile çizilir.
Yeni olan yalnız gezgin_sok: el kitabı §10 tarifi (iri yuvarlak göz + küçük göz bebeği, iç ucu kalkık kaş, "O" ağız,
alında mavi çizgiler, başın önünde 3 damla). Kıyafete dokunulmaz.
Bakış yönü dosyanın kendisine göre kaydedilir (python -m wojak yon ...); episode.yaml'da faces: yok.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def _modul(bolum):
    spec = importlib.util.spec_from_file_location(f"uret_{bolum.replace('-', '_')}", ROOT / "episodes" / bolum / "chars" / "uret.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


H = _modul("hierapolis-cehennem-kapisi")
A = _modul("antakya-kharonion-veba")
# kendi kaynak/ kopyalarımız ve geçici dosya bu klasörde kalsın
H.HERE = A.HERE = HERE
H.KAYNAK = A.KAYNAK = HERE / "kaynak"
BLACK, WHITE, MAVI = H.BLACK, H.WHITE, H.MAVI


def kaydet(im, ad):
    out = HERE / f"{ad}.png"
    im.save(out, optimize=True)
    print(f"-> {out.relative_to(ROOT)}  {im.width}x{im.height}")


def beyazla(im, kutular):
    """Kutulardaki siyah çizgileri beyaza çevirir (yüz içi düz beyaz olduğu için güvenli)."""
    a = np.array(im)
    for x0, y0, x1, y1 in kutular:
        blok = a[y0:y1, x0:x1]
        m = blok[..., 3] > 0
        blok[m, :3] = 255
        blok[m, 3] = 255
    return Image.fromarray(a)


def gezgin_sok(im):
    """Gezgin uzaktan kayaya bakınca: 1x hatlar (gezgin2_sakin üzerinde): gözler x 686-942, y 362-414; kaşlar y 322-338;
    ağız x 758-884, y 586-598; burun 790-848 x 400-516 (dokunulmaz); yüzün ön konturu x ~985."""
    im = beyazla(im, [(668, 316, 786, 424), (852, 316, 962, 398), (870, 398, 962, 424), (748, 574, 896, 610)])
    c = H.Cizim(im, seed=31)
    w = 9
    # iç ucu kalkık kaşlar (dosyanın sağı = yüzün önü)
    c.cizgi([(682, 342), (712, 334), (748, 322), (774, 312)], 13)
    c.cizgi([(852, 312), (880, 322), (914, 334), (944, 342)], 13)
    # iri yuvarlak gözler + küçük göz bebeği, bebek sağa (içeri)
    for cx in (728, 902):
        c.elips(cx, 384, 36, 34, dolgu=WHITE, w=9)
        c.elips(cx + 12, 386, 7.5, 7.5, dolgu=BLACK)
    # "O" ağız
    c.elips(818, 604, 21, 27, dolgu=(70, 18, 22, 255), w=9)
    # alında mavi çizgiler (saç ile kaş arası)
    for x0, y0, x1 in [(726, 300, 770), (790, 296, 838), (858, 300, 902), (760, 308, 806), (826, 307, 870)]:
        c.cizgi([(x0, y0), ((x0 + x1) / 2, y0 - 2), (x1, y0 + 1)], 5, renk=MAVI)
    # başın önünde (sağda), konturdan ~25 px uzakta 3 damla
    return H.ter(c.im, [(1028, 350, 15), (1046, 412, 14), (1032, 474, 12)])


if __name__ == "__main__":
    s = A.koylu_sakin()
    kaydet(s.crop((0, 0, s.width, A.KES)), "koylu_sakin")
    g = H.gezgin2_sakin()
    kaydet(g, "gezgin_sakin")
    kaydet(gezgin_sok(g.copy()), "gezgin_sok")
