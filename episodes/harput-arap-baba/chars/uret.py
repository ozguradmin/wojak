# harput-arap-baba karakterleri: kaynaklar kazdagi-sarikiz/chars/baba_sakin.png (ihtiyar) ve antakya-kharonion-veba/chars/koylu_*.png
# İhtiyar: sarık tepesindeki altın topuz silinir (390 px'te leke gibi okunuyordu), kubbe konturu eğriyle kapatılır;
# yarı saydam kenar pikselleri temizlenir (kırpma halesi).
from PIL import Image
import numpy as np
from pathlib import Path
D = Path(__file__).parent
src = D.parent.parent / "kazdagi-sarikiz" / "chars" / "baba_sakin.png"
a = np.asarray(Image.open(src).convert("RGBA")).copy()
al = a[..., 3]
def top(x):
    ys = np.where(al[:, x] > 128)[0]
    return ys.min()
xs = [x for x in list(range(150, 236, 4)) + list(range(372, 470, 4))]
ys = [top(x) for x in xs]
p = np.polyfit(xs, ys, 2)
X0, X1 = 232, 376
for x in range(X0, X1):
    yc = int(round(np.polyval(p, x)))
    a[:yc, x] = 0                                   # topuzun dome üstündeki kısmı
    a[yc:yc + 7, x] = (0, 0, 0, 255)               # kubbe konturu
    if 248 <= x <= 352:
        a[yc + 7:yc + 22, x] = (128, 128, 128, 255)   # topuz ağının dome üstündeki çizgileri
    col = a[yc + 7:yc + 40, x]
    sar = (col[:, 0] > 110) & (col[:, 0] - col[:, 2] > 40)    # altın renkli ağ
    col[sar] = (128, 128, 128, 255)
    a[yc + 7:yc + 40, x] = col
# kenar halesi: yarı saydamı ya tam ya sıfır yap, açık renkli kenar pikselini koyulaştır
edge = (a[..., 3] > 0) & (a[..., 3] < 255)
a[edge & (a[..., 3] < 128), 3] = 0
e2 = edge & (a[..., 3] >= 128)
a[e2, :3] = 0
a[e2, 3] = 255
Image.fromarray(a).save(D / "ihtiyar_sakin.png")
print("ok")
