"""en-valkyrie-briefcase karakterleri:  python episodes/en-valkyrie-briefcase/chars/uret.py

A (sol, kurmay subayi rolu, kurgu): HF clayshoaf/Wojaks 5_Oomer/14566 (1417x1400, kenar kepi) -> a_sakin.png:
kep uzerindeki kartal amblemi kep rengiyle kapatilir; sirtik agiz silinir, duz sakin agiz cizilir.
B (sag, yardimci rolu, kurgu): en-elser-1939/chars/b_sakin.png + b_sok.png (ters kose yuzu hazir), ayni dosyalar.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
SS = 3
im = Image.open(HERE / "src" / "a_raw.png").convert("RGBA")
a = np.array(im)
cap = a[150:160, 700:710, :3].reshape(-1, 3).mean(0).astype(int)
print("kep rengi", cap)
from scipy import ndimage as ndi
x0, y0, x1, y1 = 860, 30, 1125, 215
sub = a[y0:y1, x0:x1].copy()
rgb = sub[..., :3].astype(int)
mean = rgb.mean(-1)
spread = rgb.max(-1) - rgb.min(-1)
eagle = (sub[..., 3] > 0) & (spread < 18) & (mean > 120) & (mean < 215)
dark = (sub[..., 3] > 0) & (rgb.sum(-1) < 150)
lab, n = ndi.label(dark)
near = ndi.binary_dilation(eagle, iterations=9)
kill = eagle.copy()
killcomp = np.zeros_like(eagle)
for i in range(1, n + 1):
    m = lab == i
    if m.sum() < 9000 and (m & near).any():
        kill |= m
        killcomp |= m
kill = ndi.binary_dilation(kill, iterations=2) & (sub[..., 3] > 0)
sub[kill, :3] = cap
yy, xx = np.mgrid[y0:y1, x0:x1]
band = np.abs(yy - (115 + (xx - 665) * 0.312)) < 26
orig = a[y0:y1, x0:x1]
o_rgb = orig[..., :3].astype(int)
keep = band & ~eagle & ((o_rgb.sum(-1) < 160) | (o_rgb.sum(-1) > 690)) & (orig[..., 3] > 0)
sub[keep] = orig[keep]
a[y0:y1, x0:x1] = sub
for (sx0, sy0, sx1, sy1) in [(934, 170, 956, 185), (1006, 192, 1028, 212), (940, 183, 956, 187)]:
    a[sy0:sy1, sx0:sx1, :3] = np.where((a[sy0:sy1, sx0:sx1, :3].sum(-1, keepdims=True) < 200) & (a[sy0:sy1, sx0:sx1, 3:4] > 0), cap, a[sy0:sy1, sx0:sx1, :3])
SKIN = np.array([255, 255, 255], np.uint8)
for (bx0, by0, bx1, by1) in [(695, 855, 960, 962), (1030, 860, 1100, 962), (960, 895, 1030, 962)]:
    blk = a[by0:by1, bx0:bx1]
    m = (blk[..., :3].astype(int).sum(-1) < 755) & (blk[..., 3] > 0)
    m = ndi.binary_dilation(m, iterations=1) & (blk[..., 3] > 0) & (blk[..., :3].astype(int).sum(-1) < 760)
    blk[m, :3] = SKIN
    a[by0:by1, bx0:bx1] = blk
darkall = (a[..., :3].astype(int).sum(-1) < 200) & (a[..., 3] > 0)
labA, nA = ndi.label(darkall)
zone = np.zeros(darkall.shape, bool)
zone[962:995, 695:1100] = True
nose = np.zeros(darkall.shape, bool)
nose[700:896, 955:1060] = True
for i in range(1, nA + 1):
    m = labA == i
    if m.sum() < 4000 and (m & zone).any() and not (m & nose).any():
        mm = ndi.binary_dilation(m, iterations=3) & (a[..., 3] > 0)
        a[mm, :3] = 255
im = Image.fromarray(a)
W, H = im.size
L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
d = ImageDraw.Draw(L)
pts = [(755, 922), (850, 934), (950, 936), (1040, 926)]
d.line([(x * SS, y * SS) for x, y in pts], fill=(0, 0, 0, 255), width=9 * SS, joint="curve")
for x, y in (pts[0], pts[-1]):
    r = 4.5 * SS
    d.ellipse([x * SS - r, y * SS - r, x * SS + r, y * SS + r], fill=(0, 0, 0, 255))
L = L.resize((W, H), Image.LANCZOS)
im.alpha_composite(L)
im.save(HERE / "a_sakin.png")
print("ok", im.size)
