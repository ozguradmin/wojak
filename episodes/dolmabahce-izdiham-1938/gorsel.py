"""dolmabahce-izdiham-1938: arka plan ve kanıt 1 hazırlığı.

    python episodes/dolmabahce-izdiham-1938/gorsel.py

img/arka.jpg (1080x1080): 'Treasury Gate, Dolmabahçe Palace, Istanbul, Turkey 001.jpg' (Moonik, 2012, CC BY-SA 3.0),
  1920 px Commons küçük resmi (img/kaynak_hazine_1920.jpg). Kare kırpım x 420-1360, y 270-1210 (sağ alttaki el arabası kadraj dışında); ağaçların arkasındaki
  modern bina (x 1100-1262, y 380-470) satırın gökyüzü rengiyle, yoldaki yaya silueti (x 683-751, y 925-1038)
  cv2.inpaint (Navier-Stokes) ile silindi, çakıl dokusu aşağıdaki çakıldan eklendi, bordür bandı bordürün eğimi boyunca kaydırılmış kopyayla; çimdeki ince beyaz direk silindi; renk doygunluğu 1,15, parlaklık 0,80, gökyüzünün
  doygunluğu ayrıca 0,62 ile çarpıldı.
img/kanit_1.jpg (1080x684): 'Atatürk'ün cenazesinde ağlayan insanlar.jpg' (fotoğrafçı bilinmiyor, Kasım 1938,
  {{PD-Turkey}}), 720x456 özgün 1,5 kat LANCZOS büyütüldü, yalnız autocontrast (kesme %0,5).
img/kanit_2.jpg (1080x775, son kare): Kurun, 19 İkinciteşrin 1938, s.2 taraması (İÜ "Gazeteden Tarih Bakış":
  https://nek.istanbul.edu.tr/ekos/GAZETE/kurun/kurun_1938/kurun_1938_tesrinisani_/kurun_1938_tesrinisani_19_.pdf,
  sayfa 2, 2316x3323 (JPEG q94) -> img/kaynak_kurun_19kasim1938_s2.jpg). "Resmî tebliğ" bloğu kırpıldı (525,1201,1400,1829):
  iki sütunun tam genişliği, gazete adı ve sayfa başlığı kadraj dışında; renk ve kontrasta dokunulmadı, 1,23 kat büyütme.
  Kamu malı: 1938'de yayımlanmış tüzel kişi (gazete) eseri, Türkiye'de yayından 70 yıl (FSEK m.27) -> 2008'den beri;
  aynı gazetenin 22 İkinciteşrin 1938 sayısı Commons'ta {{PD-old}} ile duruyor.
"""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageOps
from scipy import ndimage

HERE = Path(__file__).resolve().parent
IMG = HERE / "img"


def yama(a, kutu, dx, dy, yumusak=3.0):
    """kutu (x0, y0, x1, y1) bölgesini (dx, dy) kaydırılmış kaynaktan kopyalar; kenarı yumuşak maskeyle karışır."""
    x0, y0, x1, y1 = kutu
    m = np.zeros(a.shape[:2], np.float32)
    m[y0:y1, x0:x1] = 1
    m = ndimage.gaussian_filter(m, yumusak)[..., None]
    kay = np.roll(a, shift=(-dy, -dx), axis=(0, 1)).astype(np.float32)
    return (a * (1 - m) + kay * m).astype(np.uint8)


def ayna_yama(a, kutu, eksen, yumusak=3.0):
    """kutuyu, kapının simetri ekseni (x = eksen) etrafında aynalanmış karşı taraftan doldurur (bordür eğimi de aynalanır)."""
    x0, y0, x1, y1 = kutu
    s0, s1 = 2 * eksen - x1, 2 * eksen - x0
    kay = a.copy()
    kay[y0:y1, x0:x1] = a[y0:y1, s0:s1][:, ::-1]
    m = np.zeros(a.shape[:2], np.float32)
    m[y0:y1, x0:x1] = 1
    m = ndimage.gaussian_filter(m, yumusak)[..., None]
    return (a * (1 - m) + kay.astype(np.float32) * m).astype(np.uint8)


def yaya_sil(a):
    """Yayanın siluetini (elle çizilmiş çokgen + 4 px pay) cv2.inpaint (Navier-Stokes) ile siler: bordür ve duvar
    çizgileri boşluğun içine uzar. Çakıl bölgesinde (y > 962) dokuyu geri getirmek için 86 px aşağıdaki çakılın
    yüksek frekansı eklenir."""
    from PIL import ImageDraw
    sil = Image.new("L", (a.shape[1], a.shape[0]), 0)
    ImageDraw.Draw(sil).polygon([(709, 925), (731, 925), (735, 944), (744, 952), (746, 985), (748, 1020),
                                 (751, 1036), (735, 1046), (690, 1046), (683, 1027), (697, 1014), (706, 985), (707, 950)], fill=255)
    m = ndimage.binary_dilation(np.array(sil) > 0, iterations=4)
    bgr = cv2.cvtColor(a, cv2.COLOR_RGB2BGR)
    bgr = cv2.inpaint(bgr, m.astype(np.uint8) * 255, 6, cv2.INPAINT_NS)
    out = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(np.float32)
    kay = np.roll(a, shift=-86, axis=0).astype(np.float32)
    hf = kay - ndimage.gaussian_filter(kay, (3, 3, 0))
    cakil = m.copy()
    cakil[:962] = False
    w = ndimage.gaussian_filter(cakil.astype(np.float32), 1.5)[..., None]
    out = out + hf * w
    # bordür ve duvar bandı (y < 966): bordürün eğimi boyunca (-0,2) 60 px sağdan kaydırılmış kopya
    bant = m.copy()
    bant[966:] = False
    bant = ndimage.binary_dilation(bant, iterations=3)
    bant[966:] = False
    wb = ndimage.gaussian_filter(bant.astype(np.float32), 2.0)[..., None]
    kay2 = np.roll(a, shift=(12, -60), axis=(0, 1)).astype(np.float32)
    out = out * (1 - wb) + kay2 * wb
    return out.clip(0, 255).astype(np.uint8)


def direk_sil(a, kutu):
    """Çimdeki ince beyaz direk: kutuda çevresinden belirgin açık pikseller (1 px genişletilmiş) cv2.inpaint (NS)."""
    x0, y0, x1, y1 = kutu
    L = a.astype(np.float32).mean(-1)
    yerel = ndimage.median_filter(L, size=(1, 25))
    m = np.zeros(L.shape, bool)
    m[y0:y1, x0:x1] = (L - yerel)[y0:y1, x0:x1] > 22
    m = ndimage.binary_dilation(m, iterations=2)
    bgr = cv2.inpaint(cv2.cvtColor(a, cv2.COLOR_RGB2BGR), m.astype(np.uint8) * 255, 3, cv2.INPAINT_NS)
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)


def gok_doldur(a, kutu):
    """kutudaki yeşil olmayan (bina) pikselleri, aynı satırın soldaki açık gökyüzü medyanıyla doldurur."""
    x0, y0, x1, y1 = kutu
    rgb = a.astype(np.int32)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    yesil = (g > r + 14) & (g > b + 4)
    agac = ndimage.binary_dilation(ndimage.binary_opening(yesil, iterations=1), iterations=1)
    for y in range(y0, y1):
        ref = a[y, x0 - 70:x0 - 10]
        gok = ref[(ref[:, 2].astype(int) > ref[:, 0].astype(int) + 25)]
        if len(gok) < 10:
            continue
        renk = np.median(gok, axis=0)
        for x in range(x0, x1):
            if not agac[y, x]:
                a[y, x] = np.clip(renk + np.random.default_rng(y * 7 + x).normal(0, 1.5, 3), 0, 255)
    return a


def gok_soldur(im, k):
    """Mavi gökyüzü piksellerinin (B > R + 25) doygunluğunu k ile çarpar; yumuşak geçiş."""
    hsv = np.array(im.convert("HSV")).astype(np.float32)
    rgb = np.array(im).astype(np.float32)
    gok = np.clip((rgb[..., 2] - rgb[..., 0] - 25) / 20, 0, 1)
    gok = ndimage.gaussian_filter(gok, 2)
    hsv[..., 1] *= 1 - gok * (1 - k)
    return Image.fromarray(hsv.clip(0, 255).astype(np.uint8), "HSV").convert("RGB")


def arka():
    im = Image.open(IMG / "kaynak_hazine_1920.jpg").convert("RGB")
    a = np.array(im)
    a = gok_doldur(a, (1100, 380, 1262, 470))
    a = yaya_sil(a)
    a = direk_sil(a, (1322, 938, 1342, 996))
    im = Image.fromarray(a)
    im = im.crop((420, 270, 1360, 1210)).resize((1080, 1080), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.15)
    im = ImageEnhance.Brightness(im).enhance(0.80)
    im = gok_soldur(im, 0.62)
    im.save(IMG / "arka.jpg", quality=93)
    print("-> img/arka.jpg", im.size)


def kanit_1():
    im = Image.open(IMG / "kanit1_kalabalik_1938.jpg").convert("RGB")
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS)
    im.save(IMG / "kanit_1.jpg", quality=93)
    print("-> img/kanit_1.jpg", im.size)


def kanit_2():
    im = Image.open(IMG / "kaynak_kurun_19kasim1938_s2.jpg").convert("RGB")
    im = im.crop((525, 1201, 1400, 1829))
    im = im.resize((1080, round(im.height * 1080 / im.width)), Image.LANCZOS)
    im.save(IMG / "kanit_2.jpg", quality=93)
    print("-> img/kanit_2.jpg", im.size)


if __name__ == "__main__":
    arka()
    kanit_1()
    kanit_2()
