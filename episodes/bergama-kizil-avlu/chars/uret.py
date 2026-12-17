"""Kızıl Avlu rahibi: wojakland Theocrat2 (sakin) + Shocked Priest Wojak (aynı çizim, şok yüzü).
Hristiyan ögeleri (haç, siyah yaka) silinir, kuşak sarı-altın yapılır: Mısır tanrıları rahibi (beyaz keten, tıraşlı baş).
Şok PNG'si sakin PNG'nin tuvaline hizalanır (ölçek 1,12, dy 88; kuşak maskesiyle IoU 0,98)."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
D = '/workspace/wojak/episodes/bergama-kizil-avlu/chars/'
K = D + 'kaynak/'
KUSAK = (196, 158, 74)

def hizala(S, W, H, s=1.12, dx=0, dy=88):
    Ss = S.resize((int(S.width * s), int(S.height * s)), Image.LANCZOS)
    c = Image.new('RGBA', (W, H), (0, 0, 0, 0)); c.alpha_composite(Ss.crop((0, 0, min(Ss.width, W - dx), min(Ss.height, H - dy))), (dx, dy))
    return c

def kostum(im, yaka_y):
    a = np.asarray(im).astype(np.int32).copy()
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    op = al > 128
    mor = op & (r > 110) & (g < 60) & (b > 50) & (r - g > 70)
    haci = op & (r > 190) & (g > 110) & (g < 200) & (b < 110)
    kusak = mor | (ndi.binary_dilation(haci, iterations=3) & ndi.binary_dilation(mor, iterations=10))
    kusak = ndi.binary_fill_holes(kusak) & op & ~(ndi.binary_dilation(mor, iterations=12) & (r < 70) & (g < 70) & (b < 70) & ~ndi.binary_dilation(haci, iterations=3))
    a[kusak, 0], a[kusak, 1], a[kusak, 2] = KUSAK
    kenar = ndi.binary_dilation(kusak, iterations=3) & ~kusak & op & (r - g > 30) & (b - g > 10)
    a[kenar, 0], a[kenar, 1], a[kenar, 2] = KUSAK
    # siyah papaz yakası -> beyaz keten; 7 px kenar çizgi olarak kalır
    siyah = op & (r < 70) & (g < 70) & (b < 70)
    kalin = ndi.binary_opening(siyah, iterations=6)
    lab, n = ndi.label(kalin)
    yy = np.arange(a.shape[0])[:, None] * np.ones(a.shape[1])[None, :]
    best, bs = 0, 0
    for i in range(1, n + 1):
        m = lab == i
        if yy[m].mean() > yaka_y and m.sum() > bs: best, bs = i, m.sum()
    # omuzlardaki siyah cüppe üçgenleri de beyaz kumaş olur (görsel hakem tur 1 SHOULD)
    for i in range(1, n + 1):
        m = lab == i
        if i != best and yy[m].mean() > yaka_y and m.sum() > 300:
            o = ndi.binary_dilation(m, iterations=6) & siyah
            oi = ndi.binary_erosion(ndi.binary_fill_holes(o), iterations=6)
            a[oi, 0], a[oi, 1], a[oi, 2] = 255, 255, 255
    yaka = ndi.binary_dilation(lab == best, iterations=6) & siyah
    yaka = ndi.binary_fill_holes(yaka)
    ic = ndi.binary_erosion(yaka, iterations=7)
    a[ic, 0], a[ic, 1], a[ic, 2] = 255, 255, 255
    # yakadaki beyaz papaz şeridinin (tab) çerçevesi: yakanın üst çizgisine dokunmadan sil
    kutu = np.zeros_like(op); kutu[549:604, 396:556] = True; kutu[546:549, 396:422] = True; kutu[546:549, 518:556] = True
    kara = kutu & op & (a[..., :3].min(axis=2) < 252)
    a[kara, 0], a[kara, 1], a[kara, 2] = 255, 255, 255
    koyu = op & (a[..., :3].min(axis=2) < 200)
    lab, n = ndi.label(koyu)
    for i in np.unique(lab[530:552, 396:556]):
        if i and (lab == i).sum() < 400:
            a[lab == i, :3] = 255
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def damla(d, x, y, s):
    # gözyaşı değil ter damlası: sivri ucu yukarıda
    d.polygon([(x, y - 2.2 * s), (x - s, y), (x + s, y)], fill=(110, 175, 235), outline=(40, 90, 160))
    d.ellipse([x - s, y - s, x + s, y + s], fill=(110, 175, 235), outline=(40, 90, 160), width=3)

def sok_yuz(im):
    a = np.asarray(im).copy()
    # sol göz bebeğini sil, daha küçük ve sağa bakan bebek çiz (öbür göz zaten sağda)
    kara = (a[..., 3] > 128) & (a[..., :3].max(axis=2) < 90)
    lab, n = ndi.label(kara)
    i = lab[293, 415]
    if i and (lab == i).sum() < 1500:
        a[lab == i, :3] = 255
    im = Image.fromarray(a)
    SS = 3
    big = im.resize((im.width * SS, im.height * SS), Image.LANCZOS)
    d = ImageDraw.Draw(big)
    d.ellipse([(428 - 11) * SS, (295 - 11) * SS, (428 + 11) * SS, (295 + 11) * SS], fill=(0, 0, 0, 255))
    mavi = (70, 140, 220, 255)
    for k, (x, y0, y1) in enumerate([(392, 150, 176), (418, 142, 172), (446, 140, 170), (474, 144, 173), (500, 152, 178)]):
        dx = (-3, 2, -2, 3, -1)[k]
        d.line([(x * SS, y0 * SS), ((x + dx) * SS, ((y0 + y1) / 2) * SS), ((x - dx) * SS, y1 * SS)], fill=mavi, width=4 * SS, joint='curve')
    for (x, y, s_) in [(618, 236, 10), (632, 282, 12), (620, 330, 10)]:
        damla(d, x * SS, y * SS, s_ * SS)
    return big.resize(im.size, Image.LANCZOS)

T = Image.open(K + 'kizil_theocrat.png').convert('RGBA')
_t = np.asarray(T).copy(); _t[:600, 845:, 3] = 0; T = Image.fromarray(_t)  # kaynakta sağ kenarda 1 px beyaz sütun
S = hizala(Image.open(K + 'kizil_shocked.png').convert('RGBA'), T.width, T.height)
sakin = kostum(T, 420)
sok = kostum(S, 420)
sakin = sakin.crop((0, 0, sakin.width, 650)); sakin.save(D + 'rahip_sakin.png')  # göğüsten kesildi: yüz büyür
sok = sok_yuz(sok)
sok = sok.crop((0, 0, sok.width, 650)); sok.save(D + 'rahip_sok.png')
print('ok')

# hacı: hierapolis-cehennem-kapisi bölümündeki gezgin (wojakland 'Roman Crying Wojak' türevi), göğüsten kesildi
H = Image.open('/workspace/wojak/episodes/hierapolis-cehennem-kapisi/chars/gezgin_sakin.png').convert('RGBA')
H.crop((0, 0, H.width, 1010)).save(D + 'haci_sakin.png')
