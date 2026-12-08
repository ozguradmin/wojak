# Görsel hazırlığı: harput-arap-baba (kaynaklar img/*_aday*.jpg, kanit_*.jpg; Dosseman 2006, Commons, CC BY-SA 4.0)
from PIL import Image, ImageEnhance, ImageOps
from pathlib import Path
import numpy as np
D = Path(__file__).parent / "img"

# Arka plan: Harput Kalesi, sur içi (Dosseman, Harput Kalesi 1058). Sağ ufuktaki küçük beyaz yapı kırpım dışında;
# gökyüzü kadrajın ~%20'sine iner (görsel hakem tur 1 SHOULD).
a = Image.open(D / "arka_aday1.jpg").convert("RGB")
bg = a.crop((250, 250, 1275, 1275)).resize((1080, 1080), Image.LANCZOS)
bg = ImageEnhance.Color(bg).enhance(0.85)
bg = ImageEnhance.Brightness(bg).enhance(1.17)   # gökyüzü kırpılınca kare koyulaştı; hedef parlaklık ~115-130
# Parlaklık artışı üstteki pusu beyaza yaklaştırdı (görsel hakem tur 2 SHOULD): 175 üstünü sıkıştır.
bg = bg.point([v if v < 175 else round(175 + (v - 175) * 0.55) for v in range(256)] * 3)
bg.save(D / "arka.jpg", quality=92)

import cv2

def yama(im, kutular):
    arr = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    m = np.zeros(arr.shape[:2], np.uint8)
    for k in kutular:
        cv2.rectangle(m, k[:2], k[2:], 255, -1)
    arr = cv2.inpaint(arr, m, 6, cv2.INPAINT_TELEA)
    return Image.fromarray(cv2.cvtColor(arr, cv2.COLOR_BGR2RGB))

def kanit(src, box, out, gama=None, w=1080, kutular=None):
    im = Image.open(D / src).convert("RGB")
    if kutular:
        im = yama(im, kutular)
    im = im.crop(box)
    if gama:
        im = im.point([round(255 * (v / 255) ** gama) for v in range(256)] * 3)
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im.save(D / out, quality=93)
    print(out, im.size)

# Kanıt 1 (nerede): Arap Baba mescidi ve türbesi, dış (Dosseman 1010). Kubbenin önündeki yıldırımsavar direği rötuşla
# silinir; sağ üstteki modern korkuluk kırpım dışında.
kanit("kanit_dis.jpg", (0, 0, 1790, 1162), "kanit_1.jpg",
      kutular=[(734, 0, 762, 590), (700, 370, 770, 408), (712, 535, 752, 585)])
# Kanıt 2 (son kare): türbenin içi, yeşil örtülü sanduka ve tuğla tonoz (Dosseman 1017). İçinde ceset görünmez.
# (Tur 1: "THE LEGEND OF ARAP BABA" levhası telefonda okunmadı, görsel hakem MUST; levha kullanılmıyor.)
kanit("kanit_ic.jpg", (0, 150, 1920, 1275), "kanit_2.jpg", gama=0.85)
