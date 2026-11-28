"""ankara-ulus-ucak-1963: arka plan ve kanıt 1.

    python episodes/ankara-ulus-ucak-1963/gorsel.py     # -> img/arka.jpg (1080x1080), img/kanit_1.jpg (1080x~636)

arka.jpg   : 'Ankara Victory Monument Ulus side in 1996 1' (Dosseman, CC BY-SA 4.0), Ulus Meydanı, Zafer Anıtı (1927),
             solda Sümerbank (1938), sağda Ulus İşhanı (1950'ler): 1963'te de meydanda olan yapılar. Kare kırpım
             (insanlar, tabela, bayrak direği ve "Gençlik ve Spor" yazısı kadraj dışında), gama 2,4 (soluk gök), kontrast 1,08, renk 1,75 (soluk tarama), parlaklık 0,76, hafif yumuşatma; İşhanı cephesindeki iki klima
             ünitesi aynı kattaki pencere bandından kopyayla kapatıldı.
kanit_1.jpg: Cumhuriyet Senatosu Tutanak Dergisi, Cilt 9, 37. Birleşim, 2.2.1963, s.3 (resmî belge, TBMM) —
             İçişleri Bakanı'nın konuşmasından yalnız "Hacı Bayram-ı Velî caddesinin ... yaralanmasına sebebolmuştur."
             paragrafı (6 tam satır), sayfanın payıyla 1080x560, fon açık kâğıt tonu. PDF'teki özgün 401 dpi taramadan gri tonlu küçültme, tam satırlarda.
"""
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

D = Path(__file__).parent / "img"


def arka():
    im = Image.open(D / "kaynak_ulus_1996.jpg").convert("RGB")   # 1920x1237
    im = im.crop((330, 10, 1180, 860)).resize((1080, 1080), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255
    a = a ** 2.4                                   # soluk 1996 diyapozitifi: açık tonları (gök) koyulaştır
    im = Image.fromarray((a * 255).clip(0, 255).astype(np.uint8))
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im = ImageEnhance.Color(im).enhance(1.75)      # taramanın soluk rengi (doygunluk 0,03) geri getirilir
    im = ImageEnhance.Brightness(im).enhance(0.76)  # tur 1 MUST: parlaklık 159-168 -> ~125
    # İşhanı cephesindeki iki 1990'lar klima ünitesi: aynı kattaki pencere bandından kopyalanan parçayla kapatılır
    for kaynak, hedef in [((942, 430, 1008, 462), (1009, 430)), ((955, 758, 995, 792), (905, 758))]:
        im.paste(im.crop(kaynak), hedef)
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    im.save(D / "arka.jpg", quality=92)
    a = np.asarray(im.convert("HSV")).astype(float)
    g = np.asarray(im.convert("L").resize((720, 720))).astype(float)
    lap = np.abs(g[1:-1, 1:-1] * 4 - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]).var()
    print("arka: parlaklık", round(a[..., 2].mean(), 1), "doygunluk", round(a[..., 1].mean() / 255, 3),
          "laplace(720, blur öncesi render değil)", round(lap, 1))


def kanit1():
    """PDF'teki özgün 1 bit, 401 dpi CCITT taramasından (eşikli rasterleştirme yerine) gri tonlu küçültme:
    özgün görüntü 1,1 px yumuşatılıp 1080 genişliğe LANCZOS ile indirilir (kırık harf kenarları kapanır),
    sonra mürekkep koyulaştırılır. Satırlar üst/alt boşluğun ortasından kesilir (≥ 10 px pay)."""
    png = Path("/tmp/tbnat-000.png")
    pdf = D / "kaynak_tbmm.pdf"     # 11 MB, depoya konmadı; TBMM sitesinden indirilir
    if not pdf.exists():
        subprocess.run(["curl", "-sL", "-A", "Mozilla/5.0", "-o", str(pdf),
                        "https://www5.tbmm.gov.tr/tutanaklar/TUTANAK/CS__/t02/c009/cs__02009037.pdf"], check=True)
    if not png.exists():
        subprocess.run(["pdfimages", "-f", "3", "-l", "3", "-png", str(D / "kaynak_tbmm.pdf"), "/tmp/tbnat"], check=True)
    im = Image.open(png).convert("L")
    # tur 1 MUST (takipçi): yalnız "Hacı Bayram-ı Velî caddesinin ... sebebolmuştur." paragrafı (6 tam satır);
    # "46 ölü" satırı ve "binlerce" koşul cümlesi kareden çıkar. Yükseklik 537'ye sayfanın kendi beyaz payıyla tamamlanır.
    c = im.crop((405, 1995, 1680, 2430)).filter(ImageFilter.GaussianBlur(1.4))
    c = c.resize((1080, round(c.height * 1080 / c.width)), Image.LANCZOS)
    c = c.point(lambda v: int(255 * (v / 255) ** 2.0))
    hedef = 560
    tuval = Image.new("L", (1080, hedef), 255)
    tuval.paste(c, (0, (hedef - c.height) // 2))
    # tur 2 SHOULD: saf beyaz fon yerine tutanak kâğıdının açık tonu (mürekkebe dokunmadan: çarpma ile)
    t = np.asarray(tuval).astype(np.float32)[..., None] / 255
    kagit = np.array([236, 231, 218], np.float32)
    rgb = t * kagit + (1 - t) * np.array([28, 26, 24], np.float32)
    Image.fromarray(rgb.clip(0, 255).astype(np.uint8)).save(D / "kanit_1.jpg", quality=94)
    c = tuval
    print("kanit_1:", c.size)


if __name__ == "__main__":
    arka()
    kanit1()
