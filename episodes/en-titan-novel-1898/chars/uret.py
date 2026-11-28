"""en-titan-novel-1898 karakterleri:  python episodes/en-titan-novel-1898/chars/uret.py

A (sol, 1898 romancisi rolu, kurgu): wl:suit_wojak (820x768; biyikli, papyon) -> a_sakin.png (yanlara pay).
B (sag, 1912 arkadas rolu, kurgu): wl:suit_wojak_1 (557x595; fedoralı gri takim) -> 2x LANCZOS + unsharp -> b_sakin.png;
b_sok.png (ters kose, ayni kutu): goz/agiz silinir; iri yuvarlak goz + kucuk goz bebegi, ic ucu kalkik kalin kas,
"O" agiz, alinda mavi cizgiler, basin disinda ter damlalari. Siluet ve kiyafet ayni.
"""
from __future__ import annotations
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import kit_varyant  # noqa: E402

SS = 3
Z = 2  # b_src -> 2x
BLUE = (60, 120, 200, 255)
BLK = (0, 0, 0, 255)
WHT = (255, 255, 255, 255)
PAD = 60


def b_taban() -> Image.Image:
    s = Image.open(HERE / "src/b_src.png").convert("RGBA")
    s = s.resize((s.width * Z, s.height * Z), Image.LANCZOS)
    rgb = s.convert("RGB").filter(ImageFilter.UnsharpMask(2, 60, 2))
    s = Image.merge("RGBA", (*rgb.split(), s.split()[3]))
    out = Image.new("RGBA", (s.width + 2 * PAD, s.height), (0, 0, 0, 0))
    out.alpha_composite(s, (PAD, 0))
    return out


def sok(a: Image.Image) -> Image.Image:
    im = a.copy()
    W, H = im.size
    L = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    k = lambda x, y: ((PAD + x * Z) * SS, (y * Z) * SS)   # b_src koordinati
    # eski goz, kas cizgileri, agiz: beyazla
    d.rectangle([k(248, 164), k(392, 224)], fill=WHT)
    d.rectangle([k(286, 272), k(366, 296)], fill=WHT)
    # iri goz + kucuk goz bebegi (dosya saga bakar)
    for cx, cy, r in [(283, 207, 20), (362, 209, 20)]:
        d.ellipse([k(cx - r, cy - r), k(cx + r, cy + r)], fill=WHT, outline=BLK, width=5 * SS)
        d.ellipse([k(cx + 5, cy - 3), k(cx + 14, cy + 6)], fill=BLK)
    # kalkik kalin kaslar (ic uclari burna dogru yukari)
    d.line([k(254, 186), k(278, 178), k(308, 168)], fill=BLK, width=7 * SS, joint="curve")
    d.line([k(338, 170), k(364, 178), k(388, 188)], fill=BLK, width=7 * SS, joint="curve")
    # O agiz
    d.ellipse([k(306, 276), k(338, 308)], fill=(70, 25, 25, 255), outline=BLK, width=5 * SS)
    # nokta: mavi alin cizgileri (sapkanin hemen altinda)
    for x in (270, 294, 322, 352):
        d.line([k(x, 159), k(x + 1, 168)], fill=BLUE, width=4 * SS)
    kit_varyant.SS = SS
    for xn, yn, r in [(420, 215, 9), (428, 255, 8), (412, 292, 7), (132, 240, 8), (136, 290, 7)]:
        kit_varyant._drop(d, PAD + xn * Z, yn * Z, r * Z * 1.4)
    L = L.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, L)


if __name__ == "__main__":
    a = Image.open(HERE / "src/a_src.png").convert("RGBA")
    out = Image.new("RGBA", (a.width + 2 * PAD, a.height), (0, 0, 0, 0))
    out.alpha_composite(a, (PAD, 0))
    out.save(HERE / "a_sakin.png")
    b = b_taban()
    b.save(HERE / "b_sakin.png")
    sok(b).save(HERE / "b_sok.png")
