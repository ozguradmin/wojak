"""en-berlin-wall-schabowski-1989 gorselleri:  python episodes/en-berlin-wall-schabowski-1989/gorsel.py
img/arka.jpg  <- arka_duvar_chute02.jpg (kare kirpim, renk x0.65, parlaklik x0.92)
img/ev_1.jpg  <- Bundesarchiv Bild 183-1989-1109-030 (1080x693)
img/ev_2.jpg  <- Berlin 1989 Chute du mur 08 (1080x716)
"""
from pathlib import Path
from PIL import Image, ImageEnhance

H = Path(__file__).resolve().parent / "img"

bg = Image.open(H / "arka_duvar_chute02.jpg").convert("RGB")
bg = bg.crop((0, 0, 1277, 1277)).resize((1080, 1080), Image.LANCZOS)
bg = ImageEnhance.Color(bg).enhance(1.0)
bg = ImageEnhance.Brightness(bg).enhance(1.08)
bg.save(H / "arka.jpg", quality=93)

e1 = Image.open(H / "kanit_1_schabowski_basin_toplantisi.jpg").convert("RGB")
e1 = e1.resize((1080, round(e1.height * 1080 / e1.width)), Image.LANCZOS)
e1.save(H / "ev_1.jpg", quality=94)

e2 = Image.open(H / "alternatif_kanit_duvar_chute08.jpg").convert("RGB")
# 1920x1272 -> genislik 1080: 716 px yukseklik
e2 = e2.resize((1080, round(e2.height * 1080 / e2.width)), Image.LANCZOS)
e2.save(H / "ev_2.jpg", quality=94)
print(e1.size, e2.size)
