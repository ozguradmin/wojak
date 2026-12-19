"""sardes-migfer karakterleri.

A (sol, miğfersiz Lidyalı asker): hannibal-gebze-yedi-kapi/chars/hizmetkar_sakin.png ve hizmetkar_sok.png
  (wojakland 'Roman Crying Wojak' tabanı; şok yüzü o bölümde üretildi). Bu bölümde yalnız kırmızı pelerin
  laciverte boyandı (aynı çift o bölümde de konuşuyordu; ayırt edilsin diye). Yüz ve çizgiler aynen.
B (sağ, Frig tipi miğferli asker): hannibal-gebze-yedi-kapi/chars/hannibal_sakin.png (wojakland 'Ancient Helm Wojak'), aynen.
"""
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
KAYNAK = HERE.parent.parent / "hannibal-gebze-yedi-kapi" / "chars"


def pelerin_boya(src, dst):
    im = Image.open(src).convert("RGBA")
    a = np.asarray(im).astype(np.float32)
    rgb = a[..., :3] / 255
    mx, mn = rgb.max(-1), rgb.min(-1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    kirmizi = (r > g * 1.35) & (r > b * 1.35) & (sat > 0.35) & (a[..., 3] > 0)
    h = im.height
    kirmizi[: int(h * 0.56)] = False          # yalnız gövde (yüz, ağız, kaş dokunulmaz)
    # laciverte: parlaklığı koru, tonu değiştir
    l = (0.30 * r + 0.59 * g + 0.11 * b)
    yeni = np.stack([l * 0.55, l * 0.75, l * 1.45], -1).clip(0, 1) * 255
    a[..., :3][kirmizi] = yeni[kirmizi]
    Image.fromarray(a.astype(np.uint8), "RGBA").save(dst)
    print(dst.name, int(kirmizi.sum()), "piksel boyandı")


def alin_cizgi_kalin(path):
    """Tur 2 (görsel hakem SHOULD 2): şok yüzündeki alın çizgilerini kalınlaştır (damlalara dokunmadan)."""
    from PIL import ImageFilter
    im = Image.open(path).convert("RGBA")
    a = np.asarray(im).astype(np.int16)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    mavi = (b > r + 40) & (b > g + 10) & (al > 0)
    h, w = mavi.shape
    bolge = np.zeros_like(mavi)
    bolge[int(h * 0.20): int(h * 0.34), int(w * 0.50): int(w * 0.79)] = True   # alın; damlalar x > 0,80 w
    cizgi = mavi & bolge
    renk = a[cizgi][:, :3].mean(0) if cizgi.any() else np.array([90, 140, 220])
    maske = Image.fromarray((cizgi * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
    m = (np.asarray(maske) > 0) & bolge & (al > 0) & (r > 200) & (g > 200)   # yalnız beyaz tene yay
    a[m, :3] = renk.astype(np.int16)
    Image.fromarray(a.astype(np.uint8), "RGBA").save(path)
    print(path.name, int(cizgi.sum()), "->", int((cizgi | m).sum()), "alın çizgisi pikseli")


pelerin_boya(KAYNAK / "hizmetkar_sakin.png", HERE / "asker_sakin.png")
pelerin_boya(KAYNAK / "hizmetkar_sok.png", HERE / "asker_sok.png")
alin_cizgi_kalin(HERE / "asker_sok.png")
# B: tur 2 (görsel hakem SHOULD 1) — sakalın altından kesildi, yüz büyüsün (el kitabı §10)
b = Image.open(KAYNAK / "hannibal_sakin.png").convert("RGBA")
b.crop((0, 0, b.width, int(b.height * 0.92))).save(HERE / "arkadas_sakin.png")
