# cemberlitas-palladion karakterleri
# isci_*: hipodrom-nika-532/chars/isyanci_{sakin,sok}.png'den. Görsel hakem tur 1 SHOULD: siyah takke MS 330'a uymuyor ->
# takkenin dolgusu kahverengi keçe külaha (pileus) boyanır, 6 px siyah kontur kalır; kontur dışındaki ince beyaz hale silinir.
from PIL import Image
import numpy as np
from scipy import ndimage as ndi
from pathlib import Path
D = Path(__file__).parent
KAYNAK = D.parent.parent / "hipodrom-nika-532" / "chars"

def isle(src, out):
    im = np.array(Image.open(src).convert("RGBA"))
    a = im[..., 3]; rgb = im[..., :3].astype(int)
    dark = (a > 128) & (rgb.max(-1) < 60)
    lab, n = ndi.label(dark)
    sizes = ndi.sum(dark, lab, range(1, n + 1))
    cap = lab == (int(np.argmax(sizes)) + 1)
    ic = ndi.binary_erosion(cap, iterations=6)
    ic = ndi.binary_dilation(ic, iterations=1) & cap      # yuvarlat
    lab2, n2 = ndi.label(ic)
    s2 = ndi.sum(ic, lab2, range(1, n2 + 1))
    ic = lab2 == (int(np.argmax(s2)) + 1)                 # yalnız takke dolgusu (çizgiler erozyonda yok olur)
    ys, xs = np.where(ic)
    # keçe tonu: üstten alta hafif koyulaşan kahverengi
    t = (ys - ys.min()) / max(1, ys.max() - ys.min())
    base = np.array([128, 86, 52]); alt = np.array([104, 68, 40])
    col = (base[None, :] * (1 - t[:, None]) + alt[None, :] * t[:, None]).astype(np.uint8)
    im[ys, xs, :3] = col
    # takkedeki gri parlama çizgisi -> açık keçe tonu (siyah takkede griydi, kahverengide koyu bant gibi duruyordu)
    kut = ndi.binary_fill_holes(ic)                         # parlama çizgisi takke dolgusunun içindeki deliktir
    gri = kut & (a > 128) & (rgb.max(-1) >= 60) & (rgb.max(-1) < 200) & (np.abs(rgb[..., 0] - rgb[..., 2]) < 25)
    im[gri, :3] = (172, 128, 86)
    # hale: konturun dışında kalan açık renkli yarı/tam opak pikseller (kenardan erişilen)
    acik = (rgb.min(-1) > 170) & (a > 0)
    gecit = (a < 20) | acik
    lab3, _ = ndi.label(gecit)
    kenar = set(np.unique(np.concatenate([lab3[0], lab3[-1], lab3[:, 0], lab3[:, -1]]))) - {0}
    dis = np.isin(lab3, list(kenar)) & acik
    im[dis, 3] = 0
    Image.fromarray(im).save(out)
    print(out.name, "takke px", len(xs), "hale px", int(dis.sum()))

isle(KAYNAK / "isyanci_sakin.png", D / "isci_sakin.png")
isle(KAYNAK / "isyanci_sok.png", D / "isci_sok.png")
