# Görsel hazırlığı: gevher-nesibe-sifahane (kaynaklar img/*_aday*.jpg, kanit_*.jpg; Commons, CC BY-SA 4.0)
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
from pathlib import Path
D = Path(__file__).parent / "img"

# Arka plan: şifahane avlusu, ana eyvan (R Prazeres DSCF1215). Modern öğeler (kamera, ahşap havuz çevresi,
# eyvandaki masa/pano) kırpımla dışarıda kalır.
a = Image.open(D / "arka_aday1.jpg").convert("RGB")
bg = a.crop((565, 165, 1305, 905)).resize((1080, 1080), Image.LANCZOS)
# Eyvan tavanındaki modern lamba ve kutu: yanındaki taş dokusundan kopya yama; askı teli cv2.inpaint (klasik rötuş).
bg.paste(bg.crop((372, 768, 487, 875)), (490, 768))
bg.paste(bg.crop((436, 278, 522, 328)), (522, 278))
import cv2
import numpy as np
arr = cv2.cvtColor(np.array(bg), cv2.COLOR_RGB2BGR)
mask = np.zeros(arr.shape[:2], np.uint8)
cv2.rectangle(mask, (546, 318), (564, 772), 255, -1)
arr = cv2.inpaint(arr, mask, 5, cv2.INPAINT_TELEA)
bg = Image.fromarray(cv2.cvtColor(arr, cv2.COLOR_BGR2RGB))
# Gölgeyi aç (eyvan içi çok koyuydu), rengi hafif ısıt; mor kayma olmasın diye doygunluk artışı küçük.
lut = [round(255 * (v / 255) ** 0.6) for v in range(256)]
bg = bg.point(lut * 3)
r_, g_, b_ = bg.split()
bg = Image.merge("RGB", (r_.point(lambda v: min(255, v * 1.04)), g_, b_.point(lambda v: v * 0.95)))
bg = ImageEnhance.Color(bg).enhance(1.4)
# Gölgedeki mavi-mor kaymayı gidermek için koyu bölgede rengi griye yaklaştır (L<110 kademeli).
_a = np.asarray(bg).astype(float)
_l = _a.mean(-1, keepdims=True)
_k = np.clip((_l - 60) / 70, 0.25, 1.0)
bg = Image.fromarray(np.clip(_l + (_a - _l) * _k, 0, 255).astype(np.uint8))
# Aydınlık taşa hafif sıcak ton (öğleden sonra ışığı), koyu bölge nötr kalır.
_a = np.asarray(bg).astype(float)
_w = np.clip((_a.mean(-1, keepdims=True) - 90) / 80, 0, 1)
_a = _a * (1 + _w * np.array([0.07, 0.02, -0.08]))
bg = Image.fromarray(np.clip(_a, 0, 255).astype(np.uint8))
bg = ImageEnhance.Brightness(bg).enhance(0.93)
bg.save(D / "arka.jpg", quality=92)

def kanit(src, box, out, gama=None):
    im = Image.open(D / src).convert("RGB").crop(box)
    if gama:
        im = im.point([round(255 * (v / 255) ** gama) for v in range(256)] * 3)
    w = 1080
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im.save(D / out, quality=93)
    print(out, im.size)

# Kanıt 1: duvardaki kitabe levhası (Dosseman 2426), yalnız yazılı alan
kanit("kanit_kitabe.jpg", (515, 235, 1565, 760), "kanit_1.jpg")
# Kanıt 2 (son kare): şifahanenin taç kapısı bugün (R Prazeres DSCF0761); önceki bölümün son karesi yazıttı, tür değişir
kanit("kanit_kapi.jpg", (255, 275, 1095, 897), "kanit_2.jpg", gama=0.72)
