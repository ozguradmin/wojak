"""en-vasa-1628 karakterleri:  python episodes/en-vasa-1628/chars/uret.py
A (sol, amiral rolu, kurgu): wojakland 'Captain Morgan Wojak' (984x1016; dosya saga bakar). Konturu 2 px incelttildi (hakem: B'ye gore kalin).
B (sag, kaptan rolu, kurgu): en-cromwell-posthumous'taki b_sakin.png / b_sok.png (wojakland 'Spanish Nobleman Wojak'; sok = ters kose) olduğu gibi kopyalandi.
"""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent


def ince(im, it=1):
    a = np.array(im.convert("RGBA"))
    dark = (a[..., :3].astype(int).sum(-1) < 200) & (a[..., 3] > 0)
    er = ndi.binary_erosion(dark, iterations=it)
    gone = dark & ~er
    _, (iy, ix) = ndi.distance_transform_edt(dark, return_indices=True)
    a[gone] = a[iy[gone], ix[gone]]
    return Image.fromarray(a)


if __name__ == "__main__":
    a = ince(Image.open(HERE / "src/captain_morgan_wojak.png").convert("RGBA"), 2)
    a.save(HERE / "a_sakin.png")
